from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Literal
from backend.services.decision_engine import decision_engine
from backend.services.predictor import predictor_service
from backend.services.data_service import data_service

router = APIRouter()

# --- Models ---
class DecisionRequest(BaseModel):
    profile: Literal["importateur", "exportateur"]
    amount_eur: float = Field(..., gt=0)
    deadline_days: int = Field(..., ge=1, le=365)
    flexibility_days: int = Field(0, ge=0, le=30)

class DecisionResponse(BaseModel):
    recommended_strategies: List[Dict[str, Any]]
    best_strategy: Dict[str, Any]
    timing_advice: str
    risk_summary: str
    prediction_used: Dict[str, Any]
    calculated_at: str

# --- Routes ---

@router.post("/advise", response_model=DecisionResponse)
def get_trading_advice(request: DecisionRequest):
    """
    Combine les prévisions ML et les règles métier pour conseiller une stratégie de couverture.
    """
    if data_service.df is None or data_service.df.empty:
        raise HTTPException(status_code=503, detail="Données historiques non disponibles.")

    try:
        # 1. Obtenir les prévisions sur l'horizon de la facture
        # On calcule le nombre de semaines (max 12 pour nos modèles)
        horizon = max(1, min(request.deadline_days // 7, 12))
        
        prediction = predictor_service.predict(data_service.df, horizon=horizon)
        
        # 2. Analyser via le moteur de décision
        advice = decision_engine.analyze(
            profile=request.profile,
            amount_eur=request.amount_eur,
            deadline_days=request.deadline_days,
            flexibility_days=request.flexibility_days,
            prediction_data=prediction
        )
        
        # 3. Ajouter les métadonnées de prédiction pour transparence
        advice["prediction_used"] = {
            "horizon_weeks": horizon,
            "trend": prediction["trend"],
            "target_rate": prediction["predictions"][-1]["hybrid"],
            "confidence": prediction["confidence_score"]
        }
        
        return advice
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/strategies")
async def list_strategies():
    """
    Retourne la liste et la documentation de toutes les stratégies de couverture supportées.
    """
    return decision_engine.strategies_kb
