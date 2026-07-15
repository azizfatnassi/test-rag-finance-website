from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.config import settings
from backend.routers import prediction, rag, indicators, decision, risk

import asyncio
from backend.services.predictor import predictor_service

app = FastAPI(title="TND/EUR Prediction & RAG API")

# ✅ CORS — Autoriser le Frontend (localhost:3000 et 5173)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Background task to warm up models without blocking the startup
async def warm_up_models():
    await asyncio.sleep(5)
    print("--- Background Warming Started ---")
    try:
        # Le warm-up est géré en interne par le predictor_service lors du premier appel
        print("--- Models are Ready for In-Demand Loading ---")
    except Exception as e:
        print(f"--- Warm-up info: {e} ---")

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(warm_up_models())

@app.get("/")
async def root():
    return {"message": "Welcome to the TND/EUR Prediction & RAG API"}

# Include routers
app.include_router(indicators.router, prefix="/api", tags=["Economics"])
app.include_router(prediction.router, prefix="/api/prediction", tags=["Prediction"])
app.include_router(rag.router, prefix="/api/rag", tags=["RAG"])
app.include_router(decision.router, prefix="/api/decision", tags=["Decision"])
app.include_router(risk.router, prefix="/api/risk", tags=["Risk"])
