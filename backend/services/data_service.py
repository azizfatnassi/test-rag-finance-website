import pandas as pd
import numpy as np
import os
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from backend.config import settings

logger = logging.getLogger(__name__)

class DataService:
    """
    Service de gestion des données financières TND/EUR.
    Garantit la conformité entre le dataset CSV et les modèles Pydantic de l'API.
    """
    def __init__(self):
        self.df = None
        # Chemin absolu sécurisé
        self.data_path = os.path.join(os.getcwd(), "backend", "data", "final_processed_data_TND_EUR.csv")
        self.load_data()

    def load_data(self):
        """Charge, nettoie et mappe les colonnes du dataset."""
        try:
            if not os.path.exists(self.data_path):
                logger.error(f"Dataset non trouvé : {self.data_path}")
                self.df = pd.DataFrame()
                return
            
            # Lecture brute
            self.df = pd.read_csv(self.data_path)
            
            # Normalisation des colonnes pour correspondre à l'API
            mapping = {
                "PIP_Diff": "pip_diff",
                "Balance_Commerciale_Diff": "balance_diff",
                "TMM_Diff": "tmm_diff",
                "Real_Rate": "real_rate",
                "Trend_Gap": "trend_gap",
                "Momentum_RSI": "rsi",
                "ARIMA_Residual": "arima_residual",
                "ARIMA_Level": "arima_level",
                "TND_EUR_Price": "tnd_eur",
                "Date": "date"
            }
            self.df = self.df.rename(columns=mapping)
            
            # Nettoyage temporel
            if 'date' in self.df.columns:
                self.df['date'] = pd.to_datetime(self.df['date'])
                self.df = self.df.sort_values('date').ffill()
                logger.info(f"✅ DataService: {len(self.df)} lignes chargées.")
            
        except Exception as e:
            logger.error(f"❌ Erreur chargement DataService: {e}")
            self.df = pd.DataFrame()

    def get_history(self, start_date=None, end_date=None) -> Dict[str, Any]:
        """Retourne l'historique formatté pour HistoryResponse."""
        if self.df is None or self.df.empty: 
            return {"history": [], "variation_pct": 0.0}
        
        # Filtre les 52 dernières semaines par défaut
        data = self.df.tail(52).copy()
        
        # Calcul de la variation globale sur la période
        v_start = data['tnd_eur'].iloc[0]
        v_end = data['tnd_eur'].iloc[-1]
        variation = ((v_end - v_start) / v_start) if v_start != 0 else 0
        
        history_list = []
        for _, row in data.iterrows():
            history_list.append({
                "date": row['date'].strftime('%Y-%m-%d'),
                "tnd_eur": float(row['tnd_eur'])
            })
            
        return {
            "history": history_list,
            "variation_pct": float(variation)
        }

    def get_indicators(self, name: str = None) -> List[Dict[str, Any]]:
        """Retourne la liste des indicateurs formattés pour IndicatorItem."""
        if self.df is None or self.df.empty: return []
        
        # Définition des indicateurs macro gérés
        macro_config = {
            "pip_diff": {"label": "Inflation (Diff)", "unit": "%"},
            "balance_diff": {"label": "Balance Comm.", "unit": "MDT"},
            "tmm_diff": {"label": "Variation TMM", "unit": "pts"},
            "real_rate": {"label": "Taux Réel", "unit": "%"},
            "rsi": {"label": "Momentum (RSI)", "unit": "pts"}
        }
        
        results = []
        last_row = self.df.iloc[-1]
        prev_row = self.df.iloc[-2] if len(self.df) > 1 else last_row
        
        for col, config in macro_config.items():
            if col in self.df.columns:
                val = float(last_row[col])
                old_val = float(prev_row[col])
                var = ((val - old_val) / abs(old_val)) if old_val != 0 else 0
                
                results.append({
                    "name": config["label"],
                    "current_value": round(val, 4),
                    "previous_value": round(old_val, 4),
                    "variation_pct": round(var, 4),
                    "unit": config["unit"],
                    "last_updated": last_row['date'].strftime('%Y-%m-%d')
                })
        
        if name:
            return [r for r in results if r["name"].lower() == name.lower()]
        return results

    def get_summary_stats(self) -> Dict[str, Any]:
        """Calcule les statistiques pour SummaryStats."""
        if self.df is None or self.df.empty: return {}
        
        series = self.df['tnd_eur'].tail(52)
        
        # Calcul de la volatilité annualisée (standard pour la finance)
        returns = series.pct_change().dropna()
        volatility = returns.std() * np.sqrt(52) # Données hebdo
        
        return {
            "min": float(series.min()),
            "max": float(series.max()),
            "mean": float(series.mean()),
            "median": float(series.median()),
            "std": float(series.std()),
            "volatility_annualized": float(volatility) if not np.isnan(volatility) else 0.0,
            "skewness": float(series.skew()) if not np.isnan(series.skew()) else 0.0,
            "kurtosis": float(series.kurtosis()) if not np.isnan(series.kurtosis()) else 0.0,
            "count": int(len(series))
        }

# Instance unique
data_service = DataService()
