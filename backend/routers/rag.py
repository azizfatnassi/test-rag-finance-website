import json
from fastapi import APIRouter, HTTPException, Body
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any, Literal
from backend.services.rag_pipeline import rag_pipeline
from backend.services.final_decision_pipeline import final_decision_pipeline
from backend.rag.retriever import retriever
from backend.config import settings

router = APIRouter()

# 1. Pydantic model SituationRequest
class SituationRequest(BaseModel):
    profile: Literal["importateur", "exportateur", "investisseur"]
    amount_eur: float = Field(..., gt=0)
    deadline_days: int = Field(..., ge=1, le=365)
    flexibility_days: int = Field(0, ge=0, le=30)
    additional_context: str = ""
    simulation_data: Optional[Dict[str, Any]] = None # Optionnel : résultat d'une simulation

# 2. Endpoint POST /api/ask (Streaming SSE)
@router.post("/ask")
async def ask_assistant_stream(request: SituationRequest):
    """
    Assistant financier en mode streaming (SSE).
    """
    async def event_generator():
        try:
            # Séparer situation et simulation_data
            situation = request.model_dump(exclude={"simulation_data"})
            simulation = request.simulation_data
            
            async for chunk in rag_pipeline.stream_answer(situation, simulation_data=simulation):
                # On distingue si c'est un token (str) ou une source/done (JSON/Special)
                try:
                    # Essayer de voir si c'est du JSON (sources ou done)
                    data = json.loads(chunk)
                    if data.get("type") == "done":
                        yield "data: [DONE]\n\n"
                    else:
                        yield f"data: {json.dumps(data)}\n\n"
                except:
                    # C'est un simple token texte
                    yield f"data: {chunk}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"
            yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )

# 3. Endpoint POST /api/ask/quick (Réponse complète JSON)
@router.post("/ask/quick")
async def ask_assistant_quick(request: SituationRequest):
    """
    Version synchrone (non-streamée) pour tests et debug.
    """
    full_answer = ""
    sources = []
    
    situation = request.model_dump(exclude={"simulation_data"})
    simulation = request.simulation_data

    async for chunk in rag_pipeline.stream_answer(situation, simulation_data=simulation):
        try:
            data = json.loads(chunk)
            if data.get("type") == "sources":
                sources = data.get("data", [])
        except:
            full_answer += chunk
            
    return {
        "answer": full_answer.strip(),
        "sources": sources
    }

# 5. Endpoint POST /api/rag/final-decision (Streaming SSE)
@router.post("/final-decision")
async def ask_final_decision_stream(request: SituationRequest):
    """
    Verdict final de l'expert CFO combinant ML, Risk et BCT (Streaming).
    """
    async def event_generator():
        try:
            situation = request.model_dump()
            async for chunk in final_decision_pipeline.stream_decision(situation):
                try:
                    data = json.loads(chunk)
                    if data.get("type") == "done":
                        yield "data: [DONE]\n\n"
                    else:
                        yield f"data: {json.dumps(data)}\n\n"
                except:
                    yield f"data: {chunk}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"
            yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )

# 4. Endpoint GET /api/rag/status
@router.get("/status")
async def get_rag_status():
    """
    Retourne l'état de la base de connaissances.
    """
    try:
        if retriever.collection is None:
            # Tentative de reconnexion de secours
            try:
                retriever._ensure_connection()
            except:
                return {"status": "error", "message": "ChromaDB unreachable"}
        
        count = retriever.collection.count()
        return {
            "document_count": count,
            "embedding_model": settings.EMBEDDING_MODEL,
            "persist_directory": settings.CHROMA_PERSIST_DIR,
            "status": "ready" if count > 0 else "empty"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
