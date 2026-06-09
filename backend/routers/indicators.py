from fastapi import APIRouter, Query, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from backend.services.data_service import data_service

router = APIRouter()

# --- Models ---
class HistoryItem(BaseModel):
    date: str
    tnd_eur: float

class HistoryResponse(BaseModel):
    history: List[HistoryItem]
    variation_pct: float

class IndicatorItem(BaseModel):
    name: str
    current_value: float
    previous_value: float
    variation_pct: float
    unit: str
    last_updated: str

class SummaryStats(BaseModel):
    min: float
    max: float
    mean: float
    median: float
    std: float
    volatility_annualized: float
    skewness: float
    kurtosis: float
    count: int

# --- Routes ---

@router.get("/history", response_model=HistoryResponse)
async def get_history(start_date: Optional[str] = None, end_date: Optional[str] = None):
    """Retourne l'historique du taux de change TND/EUR."""
    return data_service.get_history(start_date, end_date)

@router.get("/correlation", response_model=List[Dict[str, Any]])
async def get_correlation():
    """Retourne la matrice de corrélation entre les principaux indicateurs."""
    return data_service.get_correlation_matrix()

@router.get("/volatility", response_model=List[Dict[str, Any]])
async def get_volatility(window: int = Query(12, ge=2, le=52)):
    """Retourne l'historique de la volatilité glissante."""
    return data_service.get_volatility_history(window)

@router.get("/indicators", response_model=List[IndicatorItem])
async def get_all_indicators():
    """Retourne l'état actuel de tous les indicateurs économiques."""
    return data_service.get_indicators()

@router.get("/indicators/{indicator_name}", response_model=IndicatorItem)
async def get_one_indicator(indicator_name: str):
    """Retourne les détails d'un indicateur spécifique."""
    indicators = data_service.get_indicators(indicator_name)
    if not indicators:
        raise HTTPException(status_code=404, detail="Indicateur non trouvé.")
    return indicators[0]

@router.get("/indicators/{indicator_name}/history", response_model=List[Dict[str, Any]])
async def get_indicator_history(indicator_name: str, weeks: int = Query(52, ge=1, le=260)):
    """Retourne la série temporelle d'un indicateur."""
    history = data_service.get_indicator_history(indicator_name, weeks)
    if not history:
        raise HTTPException(status_code=404, detail="Données non trouvées pour cet indicateur.")
    return history

@router.get("/summary", response_model=SummaryStats)
async def get_summary():
    """Retourne un résumé statistique du TND/EUR sur un an."""
    stats = data_service.get_summary_stats()
    if not stats:
        raise HTTPException(status_code=500, detail="Erreur lors du calcul des statistiques.")
    return stats
