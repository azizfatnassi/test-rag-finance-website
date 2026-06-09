from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.config import settings
from backend.routers import prediction, rag, indicators, decision

import asyncio
from backend.services.predictor import predictor_service

app = FastAPI(title="TND/EUR Prediction & RAG API")

# Background task to warm up models without blocking the startup
async def warm_up_models():
    await asyncio.sleep(5)
    print("--- Background Warming Started ---")
    predictor_service._lazy_init()
    print("--- Models are Warm and Ready ---")

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(warm_up_models())

# Configure CORS
@app.get("/")
async def root():
    return {"message": "Welcome to the TND/EUR Prediction & RAG API"}

# Include routers
app.include_router(indicators.router, prefix="/api", tags=["Economics"])
app.include_router(prediction.router, prefix="/api/prediction", tags=["Prediction"])
app.include_router(rag.router, prefix="/api/rag", tags=["RAG"])
app.include_router(decision.router, prefix="/api/decision", tags=["Decision"])
