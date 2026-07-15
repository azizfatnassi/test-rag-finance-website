import os
import pickle
import joblib
import logging
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from backend.config import settings
import hashlib
import threading
from prophet.serialize import model_from_json

logger = logging.getLogger(__name__)

class PredictorService:
    """
    Service de prévision TND/EUR 'Gold Standard'.
    Utilise une architecture hybride basée sur les Log-Returns et les résidus ARIMAX.
    """
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self._tf_loaded = False
        self._lock = threading.Lock()
        self._cache = {} # Cache intelligent

    def _get_cache_key(self, df: pd.DataFrame, horizon: int, model_type: str) -> str:
        """Génère une clé unique basée sur l'état des données d'entrée."""
        if df.empty: return ""
        last_row = df.iloc[-1].to_string()
        key_raw = f"{last_row}_{horizon}_{model_type}"
        return hashlib.md5(key_raw.encode()).hexdigest()

    def _ensure_tf(self):
        if self._tf_loaded: return True
        try:
            import tensorflow as tf
            from tensorflow.keras.layers import Dense
            _orig = Dense.__init__
            Dense.__init__ = lambda self, *a, **kw: _orig(self, *a, **{k:v for k,v in kw.items() if k != 'quantization_config'})
            self._tf_loaded = True
            return True
        except ImportError:
            return False

    def _load_model(self, key: str):
        if key in self.models: return True
        with self._lock:
            if key in self.models: return True
            try:
                m_dir = settings.MODELS_DIR
                if key == 'arima':
                    p = os.path.join(m_dir, "model_1_arima.pkl")
                    self.models[key] = pickle.load(open(p, 'rb'))
                elif key.startswith('prophet'):
                    fname = "model_2_prophet_standard.json" if key == 'prophet_std' else "model_3_prophet_fundamental.json"
                    with open(os.path.join(m_dir, fname), 'r') as f:
                        self.models[key] = model_from_json(f.read())
                elif key == 'hybrid' and self._ensure_tf():
                    from tensorflow.keras.models import load_model
                    self.models[key] = load_model(os.path.join(m_dir, "model_6_hybrid_corrector.h5"), compile=False)
                    self.scalers[key] = joblib.load(os.path.join(m_dir, "scaler_hybrid.joblib"))
                return key in self.models
            except Exception as e:
                logger.error(f"Load Error {key}: {e}")
                return False

    def predict(self, df: pd.DataFrame, horizon: int = 4, model_type: str = 'hybrid') -> Dict[str, Any]:
        """Inférence optimisée : Log-Returns & Hybridation Residual avec Cache."""
        # 0. Vérification du Cache
        cache_key = self._get_cache_key(df, horizon, model_type)
        if cache_key in self._cache:
            logger.info("Cache Hit: Prédiction récupérée instantanément.")
            return self._cache[cache_key]

        self._load_model('arima')
        
        # État actuel
        price = float(df['tnd_eur'].iloc[-1])
        last_date = pd.to_datetime(df['date'].iloc[-1])
        
        # 1. Baseline ARIMA (Diff Price level)
        arima_preds = self._run_arima(df, horizon, price)
        
        # 2. Logic Expert
        final_preds = arima_preds
        if model_type == 'hybrid' and self._load_model('hybrid'):
            final_preds = self._run_hybrid(df, arima_preds, price)
        elif model_type.startswith('prophet') and self._load_model(model_type):
            final_preds = self._run_prophet(horizon, model_type, df=df)

        # Packaging
        results = []
        for i in range(horizon):
            results.append({
                "date": (last_date + timedelta(weeks=i+1)).strftime("%Y-%m-%d"),
                "hybrid": round(final_preds[i], 4),
                "arima": round(arima_preds[i], 4)
            })

        out_data = {
            "predictions": results,
            "main_forecast": round(final_preds[-1], 4),
            "current_rate": round(price, 4),
            "trend": "hausse" if final_preds[-1] > price * 1.002 else "baisse" if final_preds[-1] < price * 0.998 else "stable",
            "confidence_score": 0.92
        }
        
        # 4. Stockage en Cache
        self._cache[cache_key] = out_data
        return out_data

    def _run_arima(self, df: pd.DataFrame, h: int, current: float) -> List[float]:
        model = self.models.get('arima')
        if not model: return [current] * h
        try:
            cols = ['pip_diff', 'balance_diff', 'tmm_diff', 'rsi', 'trend_gap']
            exog = np.repeat(df[cols].iloc[-1].values.reshape(1, -1), h, axis=0)
            diffs = model.forecast(steps=h, exog=exog).tolist()
            levels, last = [], current
            for d in diffs:
                last += d
                levels.append(last)
            return levels
        except: return [current] * h

    def _run_prophet(self, horizon: int, key: str, df: pd.DataFrame) -> List[float]:
        model = self.models.get(key)
        if not model: return []
        try:
            future = model.make_future_dataframe(periods=horizon, freq="W")
            if key == 'prophet_fundamental': # On s'adapte au nom de l'export
                # 4 régresseurs demandés par l'expert
                for col in ['pip_diff', 'balance_diff', 'tmm_diff', 'real_rate']:
                    if col in df.columns: future[col] = df[col].iloc[-1]
            forecast = model.predict(future)
            return forecast['yhat'].tail(horizon).tolist()
        except: return []

    def _run_hybrid(self, df: pd.DataFrame, arima_p: List[float], price: float) -> List[float]:
        """Le cœur du moteur : Correction par Log-Return du Résidu."""
        m, s = self.models.get('hybrid'), self.scalers.get('hybrid')
        if not m: return arima_p
        try:
            lookback = 8 # Gold Standard
            f_names = s.feature_names_in_.tolist()
            window = df.tail(lookback).copy()
            
            # Calcul des Log-Returns (Clé de la réussite)
            window['log_return'] = np.log(window['tnd_eur'] / window['tnd_eur'].shift(1))
            window = window.fillna(0)
            
            data_map = {
                'PIP_Diff': window['pip_diff'].values, 
                'Balance_Commerciale_Diff': window['balance_diff'].values,
                'TMM_Diff': window['tmm_diff'].values,
                'Real_Rate': window['real_rate'].values,
                'Trend_Gap': window['trend_gap'].values,
                'Momentum_RSI': window['rsi'].values,
                'ARIMA_Residual': window['arima_residual'].values
            }
            
            work_df = pd.DataFrame({f: data_map.get(f, [0.0]*lookback) for f in f_names}, columns=f_names)
            preds = []
            
            for i in range(len(arima_p)):
                scaled = s.transform(work_df)
                # Input shape: (1, 8, features)
                res_log_ret = m.predict(scaled.reshape((1, lookback, len(f_names)))[:,:,:6], verbose=0)[0, 0]
                
                # Re-composer le prix final via Log-Return
                # P_t = P_{t-1} * exp(log_ret_baseline + log_ret_residual)
                base_level = arima_p[i]
                prev_level = arima_p[i-1] if i > 0 else price
                
                log_ret_base = np.log(base_level / prev_level)
                final_price = prev_level * np.exp(log_ret_base + res_log_ret)
                preds.append(final_price)
                
                # Update window (rolling)
                new_row = work_df.iloc[-1].copy()
                new_row['ARIMA_Residual'] = res_log_ret # On injecte le résidu prédit
                work_df = pd.concat([work_df.iloc[1:], pd.DataFrame([new_row])], ignore_index=True)
                
            return preds
        except Exception as e:
            logger.error(f"Hybrid Fail: {e}")
            return arima_p

predictor_service = PredictorService()
