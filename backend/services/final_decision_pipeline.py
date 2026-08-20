import json
import logging
import asyncio
from typing import List, Dict, Any, AsyncGenerator, Optional
from openai import AsyncOpenAI
from backend.config import settings
from backend.rag.retriever import retriever
from backend.services.predictor import predictor_service
from backend.services.risk_engine import risk_engine
from backend.services.data_service import data_service

logger = logging.getLogger(__name__)

class FinalDecisionPipeline:
    """
    Pipeline RAG Spécialisé : "Virtual CFO / Final Decision".
    Combine ML, Calculs Quantitatifs et Analyse Réglementaire (BCT).
    """
    def __init__(self):
        if settings.GROQ_API_KEY and settings.GROQ_API_KEY != "your_groq_api_key_here":
            logger.info("Initializing FinalDecisionPipeline with Groq API Client")
            self.client = AsyncOpenAI(
                base_url="https://api.groq.com/openai/v1",
                api_key=settings.GROQ_API_KEY
            )
        else:
            logger.info("Initializing FinalDecisionPipeline with Local Ollama Client")
            self.client = AsyncOpenAI(
                base_url=f"{settings.OLLAMA_BASE_URL}/v1",
                api_key="ollama"
            )

    async def stream_decision(self, situation: Dict[str, Any]) -> AsyncGenerator[str, None]:
        """
        Génère une décision stratégique finale basée sur les chiffres et les textes.
        """
        try:
            yield "🔄 Orchestration des composants (Calculs Risks + Tendances ML + BCT Context)...\n\n"
            
            # 1. Collecte Parallèle des Données
            amount = float(situation.get('amount_eur', 100000))
            deadline = int(situation.get('deadline_days', 30))
            
            # Tasks
            data_df = await asyncio.to_thread(lambda: data_service.df)
            # Fix #6 : horizon ML dynamique basé sur l'échéance réelle de l'utilisateur
            # Conversion jours → semaines, clampé entre 1 et 12 (limite du modèle)
            horizon_weeks = max(1, min(deadline // 7, 12))
            prediction_task = asyncio.to_thread(predictor_service.predict, data_df, horizon=horizon_weeks)
            
            # Fix #3 : requête dynamique selon le profil et l'horizon
            profile = situation.get('profile', 'importateur')
            query = (
                f"{profile} couverture risque de change import export "
                f"forward {deadline} jours circulaire BCT stratégie TND EUR"
            )
            chunks_task = retriever.search(query, top_k=5)
            
            # On attend les premiers résultats
            prediction_data, chunks = await asyncio.gather(prediction_task, chunks_task)
            
            # 2. Calculs Risk Engine (Basés sur les résultats ML)
            current_rate = prediction_data.get('current_rate', 0.3)
            risk_data = risk_engine.analyze_risk(amount, deadline, current_rate)
            
            yield "📊 Analyse quantitative terminée. Génération du verdict stratégique...\n\n"
            
            # 3. Construction du Prompt "Analyste Senior" - VERSION INDUSTRIELLE (XML Tags)
            system_prompt = f"""
            Tu es un Analyste Risque Change expert.
            
            <CONTEXT_REAL_DATA>
            - Montant: {amount} EUR
            - Échéance: {deadline} jours
            - Taux Forward: {risk_data.get('forward_rate')} TND/EUR
            - VaR (Perte Max Probable): {risk_data.get('var_95_tnd')} TND
            - Tendance ML: {prediction_data.get('trend')}
            </CONTEXT_REAL_DATA>
            
            <CONSIGNES_CRITIQUES>
            1. Priorité absolue aux données dans <CONTEXT_REAL_DATA>.
            2. Ignore toute mention du 'Dollar' ou d'autres monnaies trouvées dans les documents BCT ci-dessous.
            3. Tu NE DOIS JAMAIS laisser de blancs. 
            4. Tu DOIS inclure chaque valeur de <CONTEXT_REAL_DATA> au moins une fois dans ton analyse.
            </CONSIGNES_CRITIQUES>
            
            FORMAT RÉPONSE :
            - RÉSUMÉ CHIFFRÉ (Tableau ou liste en gras)
            - ANALYSE DES RISQUES (Basée sur la VaR de {risk_data.get('var_95_tnd')} TND)
            - RECOMMANDATION RÉGLEMENTAIRE (Lien avec la BCT)
            """
            
            user_prompt = f"""
            <DOCUMENTS_BCT_REFERENCE>
            {self._format_chunks(chunks)}
            </DOCUMENTS_BCT_REFERENCE>
            
            MISSION : Produis le rapport de décision pour les {amount} EUR à {deadline} jours. 
            Utilise le taux forward de {risk_data.get('forward_rate')} pour tes conclusions.
            """
            
            # DEBUG LOG
            logger.warning(f"--- PROMPT INDUSTRIEL ENVOYÉ ---")
            logger.warning(system_prompt + "\n" + user_prompt)
            
            # 4. Appel LLM
            response = await self.client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                stream=True,
                temperature=0.1 # Très bas pour la précision
            )
            
            async for chunk in response:
                token = chunk.choices[0].delta.content
                if token:
                    yield token
            
            yield json.dumps({"type": "done"})

        except Exception as e:
            logger.error(f"Final Decision Error: {e}")
            yield f"\n❌ Erreur dans le verdict : {str(e)}"
            yield json.dumps({"type": "done"})

    def _format_chunks(self, chunks: List[Dict]) -> str:
        text = ""
        for i, c in enumerate(chunks):
            text += f"[{i+1}] {c['text'][:1000]}\n"
        return text

final_decision_pipeline = FinalDecisionPipeline()
