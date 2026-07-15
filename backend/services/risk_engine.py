import logging
import numpy as np
from scipy.stats import norm
from typing import Dict, Any, List
from backend.services.market_data_service import market_data_service

logger = logging.getLogger(__name__)

class RiskEngine:
    """
    Moteur de Calcul Quantitatif (VaR, Forwards, Options Black-Scholes).
    """
    
    def __init__(self):
        self.market_data = market_data_service

    def _black_scholes(self, S, K, T, r, sigma, option_type="call"):
        """Calcul de la prime d'option européenne via Black-Scholes."""
        if T <= 0: return 0.0
        d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
        d2 = d1 - sigma * np.sqrt(T)
        
        if option_type == "call":
            return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
        else:
            return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

    def analyze_risk(self, amount_eur: float, deadline_days: int, current_rate: float) -> Dict[str, Any]:
        """Analyse quantitative complète."""
        try:
            m_data = self.market_data.get_current_market_state()
            tmm = m_data['tmm']
            euribor = m_data['euribor']
            vol = m_data['volatility']
            
            # Différentiel de taux (Risk-free rate pour la paire)
            r_diff = tmm - euribor
            T = deadline_days / 365
            
            # 1. Forward Rate
            forward_rate = current_rate * np.exp(r_diff * T)
            
            # 2. VaR (95%)
            z_score = 1.645
            var_tnd = amount_eur * current_rate * z_score * vol * np.sqrt(T)
            
            # 3. Pricing Options (Strike AT THE MONEY)
            strike = current_rate
            call_premium = self._black_scholes(current_rate, strike, T, r_diff, vol, "call")
            put_premium = self._black_scholes(current_rate, strike, T, r_diff, vol, "put")
            
            return {
                "forward_rate": round(forward_rate, 4),
                "var_95_tnd": round(var_tnd, 0),
                "options": {
                    "call_premium_unit": round(call_premium, 5),
                    "put_premium_unit": round(put_premium, 5),
                    "total_collar_cost": 0.0, # Zero-cost collar by definition if strike adjusted
                    "volatility_used": round(vol * 100, 2)
                },
                "market_data": m_data
            }
        except Exception as e:
            logger.error(f"Error in RiskEngine: {e}")
            return {}

# Singleton
risk_engine = RiskEngine()
