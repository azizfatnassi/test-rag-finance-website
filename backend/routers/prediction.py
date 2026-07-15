from fastapi import APIRouter, Query, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional
from backend.services.predictor import predictor_service
from backend.services.data_service import data_service
import pandas as pd

router = APIRouter()

class PredictionItem(BaseModel):
    date: str
    hybrid: Optional[float] = None
    arima: Optional[float] = None
    lstm: Optional[float] = None
    gru: Optional[float] = None
    prophet_std: Optional[float] = None
    prophet_macro: Optional[float] = None

class PredictionResponse(BaseModel):
    predictions: List[PredictionItem]
    current_rate: float
    trend: str
    confidence_score: float = 0.95
    model_used: Optional[str] = "hybrid"

class StatusResponse(BaseModel):
    models_loaded: List[str]
    version: str

class SimulationRequest(BaseModel):
    horizon: int = 4
    overrides: Dict[str, float]

@router.get("/predict", response_model=PredictionResponse)
async def predict(horizon: int = Query(4, ge=1, le=12), model: str = "hybrid"):
    """Lance les prédictions TND/EUR. Option model: hybrid, arima, prophet_std, all."""
    if data_service.df is None or data_service.df.empty:
        raise HTTPException(status_code=503, detail="Données non disponibles.")
    
    try:
        result = predictor_service.predict(data_service.df, horizon=horizon, model_type=model)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/simulate", response_model=PredictionResponse)
async def simulate(request: SimulationRequest, model: str = "hybrid"):
    """Lance une simulation avec overrides. Option model: hybrid, arima, etc."""
    if data_service.df is None or data_service.df.empty:
        raise HTTPException(status_code=503, detail="Données non disponibles.")
        
    try:
        result = predictor_service.predict(
            data_service.df, 
            horizon=request.horizon, 
            model_type=model,
            overrides=request.overrides
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status", response_model=StatusResponse)
async def get_status():
    """Vérifie l'état des modèles chargés."""
    return {
        "models_loaded": list(predictor_service.models.keys()),
        "version": "2.0.0-gold-standard"
    }
