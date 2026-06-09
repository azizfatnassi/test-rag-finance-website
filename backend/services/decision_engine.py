import logging
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List, Dict, Any, Optional
import numpy as np

logger = logging.getLogger(__name__)

@dataclass
class Strategy:
    name: str
    type: str # "Leading", "Lagging", "Averaging", "Hedge"
    priority: int
    applicable: bool
    savings_tnd: float
    risk_level: str # "faible", "moyen", "élevé"
    description: str
    conditions: List[str]

class DecisionEngine:
    """
    Expert system for currency risk management.
    Uses ML forecasts to calculate concrete financial impact.
    """
    def __init__(self):
        # Base knowledge of strategies
        self.strategies_kb = {
            "leading": {
                "name": "Paiement Anticipé (Leading)",
                "description": "Consiste à régler votre facture immédiatement pour figer le coût en TND.",
                "conditions": ["Trésorerie disponible", "Tendance à la hausse du cours"],
                "risk_level": "faible"
            },
            "lagging": {
                "name": "Paiement Différé (Lagging)",
                "description": "Consiste à attendre le dernier moment pour payer si le TND se renforce.",
                "conditions": ["Accord du fournisseur", "Tendance à la baisse du cours"],
                "risk_level": "élevé"
            },
            "averaging": {
                "name": "Échelonnement (Cost Averaging)",
                "description": "Diviser le montant en plusieurs paiements pour lisser le taux de change.",
                "conditions": ["Facture de montant important", "Volatilité du marché"],
                "risk_level": "faible"
            },
            "natural_hedge": {
                "name": "Compensation Naturelle (Natural Hedge)",
                "description": "Utiliser vos revenus en EUR pour payer vos factures en EUR.",
                "conditions": ["Disposer de recettes en devises", "Compte pro en devises"],
                "risk_level": "faible"
            }
        }

    def analyze(self, profile: str, amount_eur: float, deadline_days: int, 
                flexibility_days: int, prediction_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Applies business rules to calculate the best hedging strategy.
        """
        trend = prediction_data.get('trend', 'stable')
        current_rate = prediction_data.get('current_rate', 0.0)
        # Find price at specific deadline
        weeks_idx = min(max(0, (deadline_days // 7) - 1), len(prediction_data.get('predictions', [])) - 1)
        future_rate = prediction_data.get('predictions', [])[weeks_idx]['hybrid'] if weeks_idx >= 0 else current_rate
        
        confidence = prediction_data.get('confidence_score', 0.95)
        
        recommended = []
        
        # 1. Logic for Importers
        if profile == "importateur":
            # Leading Strategy
            savings_leading = (future_rate - current_rate) * amount_eur * confidence
            recommended.append(Strategy(
                **self.strategies_kb["leading"],
                type="Leading",
                priority=1 if trend == "hausse" else 3,
                applicable=True if trend == "hausse" else False,
                savings_tnd=max(0, round(savings_leading, 2))
            ))
            
            # Lagging Strategy
            savings_lagging = (current_rate - future_rate) * amount_eur * confidence
            recommended.append(Strategy(
                **self.strategies_kb["lagging"],
                type="Lagging",
                priority=1 if trend == "baisse" else 3,
                applicable=True if trend == "baisse" else False,
                savings_tnd=max(0, round(savings_lagging, 2))
            ))

        # 2. Logic for Exporters
        else:
            # Reverse logic: Export favor high rates
            # Leading (Sell EUR now)
            savings_leading = (current_rate - future_rate) * amount_eur * confidence
            recommended.append(Strategy(
                **self.strategies_kb["leading"],
                type="Leading",
                name="Vente Anticipée (Leading)",
                priority=1 if trend == "baisse" else 3,
                applicable=True if trend == "baisse" else False,
                savings_tnd=max(0, round(savings_leading, 2))
            ))
            
            # Lagging (Wait to sell EUR)
            savings_lagging = (future_rate - current_rate) * amount_eur * confidence
            recommended.append(Strategy(
                **self.strategies_kb["lagging"],
                type="Lagging",
                name="Vente Différée (Lagging)",
                priority=1 if trend == "hausse" else 3,
                applicable=True if trend == "hausse" else False,
                savings_tnd=max(0, round(savings_lagging, 2))
            ))

        # 3. Universal Strategies
        # Averaging (Volatility protection)
        # Simulated reduction: 30% of max potential change based on volume
        savings_averaging = abs(future_rate - current_rate) * amount_eur * 0.3 * confidence
        recommended.append(Strategy(
            **self.strategies_kb["averaging"],
            type="Averaging",
            priority=2,
            applicable=True,
            savings_tnd=round(savings_averaging, 2)
        ))
        
        # Natural Hedge
        recommended.append(Strategy(
            **self.strategies_kb["natural_hedge"],
            type="Hedge",
            priority=1 if amount_eur > 50000 else 4,
            applicable=True,
            savings_tnd=round(amount_eur * 0.005, 2) # Est. avoidance of conversion fees
        ))

        # Filter applicable and Sort by savings
        final_list = [s for s in recommended if s.applicable or s.type in ["Averaging", "Hedge"]]
        final_list.sort(key=lambda x: x.savings_tnd, reverse=True)
        
        best = final_list[0]
        
        return {
            "recommended_strategies": [asdict(s) for s in final_list],
            "best_strategy": asdict(best),
            "timing_advice": self.get_timing_advice(profile, trend, flexibility_days, best.savings_tnd),
            "risk_summary": self._get_risk_summary(trend, best.risk_level),
            "calculated_at": datetime.now().isoformat()
        }

    def get_timing_advice(self, profile: str, trend: str, flexibility: int, potential_gain: float) -> str:
        if trend == "hausse":
            if profile == "importateur":
                return f"Urgent : Payez sous {min(5, flexibility+1)} jours. Chaque semaine d'attente réduit votre pouvoir d'achat de {round(potential_gain/4, 2)} TND."
            else:
                return f"Patience : Le cours est favorable. Attendez le plus possible avant de convertir vos devises."
        elif trend == "baisse":
            if profile == "importateur":
                return f"Optimisation : Attendez la fin de votre délai ({flexibility} jours de flexibilité). Le TND se renforce."
            else:
                return f"Urgent : Convertissez vos devises maintenant avant que le cours ne baisse davantage."
        return f"Standard : Le marché est stable. Gérez vos paiements selon votre flux de trésorerie disponible."

    def _get_risk_summary(self, trend: str, risk_level: str) -> str:
        if trend == "stable":
            return "Risque de volatilité faible. Focus sur la gestion des frais bancaires."
        return f"Niveau de risque {risk_level} pour la stratégie recommandée. Surveillez les annonces de la BCT."

# Singleton instance
decision_engine = DecisionEngine()
