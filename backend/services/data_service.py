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
    Fournit l'historique et les indicateurs macro-économiques propres au dataset Tunisie.
    """
    def __init__(self):
        self.df = None
        # Utilisation du chemin local relatif si le Settings n'est pas configuré
        self.data_path = os.path.join(os.getcwd(), "backend", "data", "final_processed_data_TND_EUR.csv")
        self.load_data()

    def load_data(self):
        """Charge et normalise le dataset de recherche."""
        try:
            if not os.path.exists(self.data_path):
                logger.error(f"Dataset non trouvé : {self.data_path}")
                self.df = pd.DataFrame()
                return
            
            # Lecture brute
            self.df = pd.read_csv(self.data_path)
            
            # Mapping logique et propre (Sans confusion PIB)
            mapping = {
                "PIP_Diff": "pip_diff",
                "Balance_Commerciale_Diff": "balance_diff",
                "TMM_Diff": "tmm_diff",
                "Real_Rate": "real_rate",
                "Trend_Gap": "trend_gap",
                "Momentum_RSI": "rsi",
                "ARIMA_Residual": "arima_residual",
                "TND_EUR_Price": "Price",
                "Date": "date"
            }
            self.df = self.df.rename(columns=mapping)
            
            # Nettoyage temporel
            if 'date' in self.df.columns:
                self.df['date'] = pd.to_datetime(self.df['date'])
                self.df = self.df.sort_values('date').ffill()
                logger.info(f"Base de données prête : {len(self.df)} entrées.")
            
        except Exception as e:
            logger.error(f"Erreur chargement : {e}")
            self.df = pd.DataFrame()

    def get_history(self) -> Dict[str, Any]:
        """Historique simplifié pour le dashboard."""
        if self.df is None or self.df.empty: return {"history": []}
        return {
            "history": self.df[['date', 'Price']].tail(52).to_dict(orient='records')
        }

    def get_indicators(self) -> List[Dict[str, Any]]:
        """Dernières valeurs des indicateurs macro."""
        if self.df is None or self.df.empty: return []
        
        cols = ['pip_diff', 'balance_diff', 'tmm_diff', 'real_rate', 'rsi']
        results = []
        for col in cols:
            if col in self.df.columns:
                results.append({
                    "name": col,
                    "value": round(float(self.df[col].iloc[-1]), 4),
                    "variation": round(float(self.df[col].iloc[-1] - self.df[col].iloc[-2]), 4) if len(self.df) > 1 else 0
                })
        return results

# Instance unique (Singleton)
data_service = DataService()
