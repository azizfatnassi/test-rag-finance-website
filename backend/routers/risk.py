from fastapi import APIRouter
from backend.services.market_data_service import market_data_service
from backend.services.risk_engine import risk_engine

router = APIRouter()

@router.get("/market-data")
async def get_market_data():
    """Retourne les taux et la volatilité actuels."""
    return market_data_service.get_current_market_state()

@router.get("/analyze")
async def analyze_custom_risk(amount: float, deadline: int, rate: float):
    """Calcule le risque et le pricing pour une simulation spécifique."""
    return risk_engine.analyze_risk(amount, deadline, rate)
