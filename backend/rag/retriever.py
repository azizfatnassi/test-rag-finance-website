import os
import chromadb
import ollama
import logging
import asyncio
from typing import List, Dict, Any, Optional
from backend.config import settings

logger = logging.getLogger(__name__)

class RAGRetriever:
    """
    Retriever asynchrone et Thread-Safe pour ChromaDB.
    Optimisé pour éviter les blocages de l'Event Loop dans FastAPI.
    """
    def __init__(self):
        self.client = None
        self.collection = None
        self.model = settings.EMBEDDING_MODEL
        # Initialisation immédiate pour éviter les NoneType
        try:
            self._ensure_connection()
        except:
            logger.warning("Initial connection failed, will retry on demand.")

    def _ensure_connection(self):
        """Initialisation feignante du client ChromaDB."""
        if self.collection is not None:
            return
        try:
            self.client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)
            self.collection = self.client.get_or_create_collection(name="tnd_eur_kb")
            logger.info("ChromaDB Connection established.")
        except Exception as e:
            logger.error(f"Failed to connect to ChromaDB: {e}")
            self.collection = None
            raise

    def embed_sync(self, text: str) -> List[float]:
        """Génération d'embedding via Ollama (synchrone).
        
        IMPORTANT: Ollama doit être actif localement pour les embeddings.
        Les embeddings sont séparés du LLM de génération (qui peut être Groq/cloud).
        """
        try:
            response = ollama.embeddings(model=self.model, prompt=text)
            return response['embedding']
        except ConnectionRefusedError:
            logger.error(
                "❌ Ollama n'est pas démarré ! Pour lancer Ollama : 'ollama serve'. "
                "Les embeddings nécessitent Ollama même si Groq est utilisé pour la génération."
            )
            return []
        except Exception as e:
            logger.error(f"Ollama Embedding Error ({type(e).__name__}): {e}")
            return []

    def retrieve_sync(self, query: str, n_results: int = 4) -> List[Dict[str, Any]]:
        """Recherche vectorielle (synchrone)."""
        self._ensure_connection()
        query_embedding = self.embed_sync(query)
        if not query_embedding:
            return []
        
        try:
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                include=["documents", "metadatas", "distances"]
            )
            
            formatted = []
            if results['documents'] and len(results['documents'][0]) > 0:
                for i in range(len(results['documents'][0])):
                    formatted.append({
                        "id": i,
                        "text": results['documents'][0][i],
                        "metadata": results['metadatas'][0][i],
                        "distance": results['distances'][0][i]
                    })
            return formatted
        except Exception as e:
            logger.error(f"ChromaDB Query Error: {e}")
            return []

    async def search(self, query: str, top_k: int = 4) -> List[Dict[str, Any]]:
        """
        Recherche asynchrone déléguée à un pool de threads pour ne pas bloquer FastAPI.
        """
        # On délègue le travail synchrone à un thread pour garder FastAPI réactif
        return await asyncio.to_thread(self.retrieve_sync, query, top_k)

# Instance unique (Singleton)
retriever = RAGRetriever()
