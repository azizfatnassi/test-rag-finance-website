import logging
import pandas as pd
from typing import Dict, Any
from backend.services.data_service import data_service

logger = logging.getLogger(__name__)

class MarketDataService:
    """
    Service responsable de l'extraction des taux et de la volatilité.
    Sert de pont entre le dataset historique et les calculs temps réel.
    """
    
    def __init__(self):
        # Taux par défaut (Valeurs de secours)
        self._default_tmm = 0.0797 # 7.97%
        self._default_euribor = 0.0372 # 3.72% (Euribor 3M)
        self._default_vol = 0.05
        
    def get_current_market_state(self) -> Dict[str, Any]:
        """
        Extrait l'état actuel du marché (Taux et Volatilité).
        """
        try:
            # 1. Calcul de la volatilité dynamique via DataService
            stats = data_service.get_summary_stats()
            vol = stats.get("volatility_annualized", self._default_vol)
            
            # 2. Extraction du TMM (Basé sur le dernier TMM_Diff ou Taux Réel)
            # Dans ce projet, le TMM est supposé stable autour de 7.97% - 8%
            tmm = self._default_tmm
            
            # 3. EURIBOR
            # NOTE: Comme l'Euribor n'est pas dans le CSV, nous utilisons la valeur de marché actuelle
            euribor = self._default_euribor
            
            return {
                "tmm": tmm,
                "euribor": euribor,
                "volatility": vol,
                "timestamp": data_service.df['date'].iloc[-1].strftime('%Y-%m-%d') if not data_service.df.empty else "N/A"
            }
        except Exception as e:
            logger.error(f"Error in MarketDataService: {e}")
            return {
                "tmm": self._default_tmm,
                "euribor": self._default_euribor,
                "volatility": self._default_vol,
                "timestamp": "Default"
            }

market_data_service = MarketDataService()
