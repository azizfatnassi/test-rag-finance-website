import json
import logging
import asyncio
import traceback
import pandas as pd
from typing import List, Dict, Any, AsyncGenerator, Optional
from openai import AsyncOpenAI
from backend.config import settings
from backend.rag.retriever import retriever
from backend.rag.prompt_builder import build_system_prompt, build_rag_prompt
from backend.services.predictor import predictor_service
from backend.services.data_service import data_service

logger = logging.getLogger(__name__)

class RAGPipeline:
    """
    Pipeline RAG Asynchrone Haute-Disponibilité.
    Gère les prévisions ML, la recherche vectorielle et la génération LLM.
    """
    def __init__(self):
        self.retriever = retriever
        self.predictor = predictor_service
        self.data_service = data_service
        
        if settings.GROQ_API_KEY and settings.GROQ_API_KEY != "your_groq_api_key_here":
            logger.info("Initializing RAGPipeline with Groq API Client")
            self.client = AsyncOpenAI(
                base_url="https://api.groq.com/openai/v1",
                api_key=settings.GROQ_API_KEY
            )
        else:
            logger.info("Initializing RAGPipeline with Local Ollama Client")
            self.client = AsyncOpenAI(
                base_url=f"{settings.OLLAMA_BASE_URL}/v1",
                api_key="ollama"
            )

    async def get_predictions(self, df: pd.DataFrame, horizon: int) -> Dict[str, Any]:
        """Exécute la prévision ML dans un thread séparé."""
        return await asyncio.to_thread(self.predictor.predict, df, horizon)

    async def stream_answer(self, situation: Dict[str, Any], simulation_data: Optional[Dict[str, Any]] = None) -> AsyncGenerator[str, None]:
        """
        Génère une réponse stratégique en streaming sans bloquer le serveur.
        """
        try:
            # 1 & 2. Lancement Parallèle (Recherche + Prédiction) pour gain de temps
            yield "🔎📊 Étape 1/2 : Analyse documentaire et calcul des prévisions ML en simultané...\n\n"
            
            # On prépare les tâches mais on ne les attend pas encore
            # Fix #3 : requête dynamique selon le profil, le montant et l'horizon
            profile = situation.get('profile', 'importateur')
            amount = situation.get('amount_eur', 0)
            deadline = situation.get('deadline_days', 30)
            query = (
                f"{profile} stratégie couverture risque de change TND EUR "
                f"montant {amount} EUR échéance {deadline} jours forward BCT circulaire"
            )
            
            if simulation_data:
                # Si simulation fournie, on ne fait que la recherche
                chunks = await self.retriever.search(query, top_k=4)
                prediction_data = simulation_data
            else:
                # On lance les deux en parallèle !
                data_df = await asyncio.to_thread(lambda: self.data_service.df)
                
                # asyncio.gather lance les deux tâches en même temps
                chunks_task = self.retriever.search(query, top_k=4)
                prediction_task = self.get_predictions(data_df, horizon=4)
                
                chunks, prediction_data = await asyncio.gather(chunks_task, prediction_task)
            
            if not chunks:
                yield "⚠️ Note : Aucune documentation spécifique trouvée. Analyse basée sur les données ML uniquement.\n\n"
            
            # 3. Synthèse Stratégique
            yield "🤖 Étape 2/2 : Synthèse de votre recommandation personnalisée...\n\n"
            system_prompt = build_system_prompt()
            rag_prompt = build_rag_prompt(situation, chunks, prediction_data)
            
            # DEBUG: niveau WARNING pour visibilite dans les logs
            logger.warning(f"=== VALEURS ENVOYEES AU LLM ===")
            logger.warning(f"current_rate={prediction_data.get('current_rate')} | trend={prediction_data.get('trend')} | confidence={prediction_data.get('confidence_score')} | amount={situation.get('amount_eur')} | deadline={situation.get('deadline_days')}")
            
            # DEBUG LOG : Pour voir ce que l'IA reçoit vraiment
            logger.info(f"--- RAG PROMPT SENT TO LLM ---\n{rag_prompt}\n--- END PROMPT ---")
            
            # 4. Appel LLM Streaming
            response = await self.client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": rag_prompt}
                ],
                stream=True,
                temperature=0.2
            )
            
            async for chunk in response:
                token = chunk.choices[0].delta.content
                if token:
                    yield token
                    
            # 5. Finalisation
            sources = list(set([c['metadata'].get('source', 'BCT') for c in chunks if 'metadata' in c]))
            if sources:
                yield "\n\n--- SOURCES ---\n"
                for i, s in enumerate(sources):
                    yield f"[{i+1}] {s}\n"
            
            yield json.dumps({"type": "done"})

        except Exception as e:
            logger.error(f"RAG Pipeline Error: {e}")
            logger.error(traceback.format_exc())
            yield f"\n❌ Une erreur est survenue pendant l'analyse : {str(e)}"
            yield json.dumps({"type": "done"})

# Singleton
rag_pipeline = RAGPipeline()
