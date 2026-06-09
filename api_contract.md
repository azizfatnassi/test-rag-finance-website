# 🛰️ Manuel de Communication (API Contract)
## Backend (FastAPI) ⟷ Frontend (Vite/React)

Ce document définit les règles de communication pour assurer une intégration sans erreur entre ton moteur financier et ton interface utilisateur.

---

### 1. Configuration de base
*   **Base URL** : `http://127.0.0.1:8000`
*   **Format** : `application/json`
*   **CORS** : Autorisé pour le développement local.

---

### 2. Le Moteur de Prédiction (ML)
**Endpoint :** `GET /api/prediction/predict`
*   **Paramètres :** (Query Params optionnels)
    *   `horizon`: int (Défaut: 4)
*   **Format de Réponse (Success 200) :**
```json
{
  "predictions": [
    {"date": "2026-06-15", "arima": 3.38, "gru": 3.39, "hybrid": 3.40},
    ...
  ],
  "current_rate": 3.375,
  "trend": "hausse",
  "confidence_score": 0.85,
  "model_used": "hybrid_expert"
}
```
> [!IMPORTANT]
> Les dates sont au format `YYYY-MM-DD`. Le Front-end doit utiliser une librairie comme `date-fns` ou `dayjs` pour les afficher proprement.

---

### 3. L'Assistant IA (RAG) - MODE STREAMING
C'est la partie la plus critique. L'IA n'envoie pas tout d'un coup, mais par "morceaux" (tokens).

**Endpoint :** `POST /api/rag/ask` (SSE - Server Sent Events)
*   **Body (JSON) :**
```json
{
  "profile": "importateur",
  "amount_eur": 120000.0,
  "deadline_days": 30,
  "flexibility_days": 0,
  "additional_context": "Ma question libre..."
}
```
*   **Protocole Front-end :**
    *   Ne pas utiliser `axios` pour cet appel. Utiliser `fetch` ou `EventSource`.
    *   L'API renvoie des chunks préfixés par `data: `.
    *   Le chunk final contient `data: [DONE]`.

---

### 4. Validation des Données (Pydantic)
Si le Front-end envoie des données invalides (ex: texte au lieu de chiffre), le backend répondra par une **Erreur 422**.
*   **Profile** : Doit être l'un des trois : `["importateur", "exportateur", "investisseur"]`.
*   **Montant** : Doit être un nombre > 0.
*   **Deadline** : Doit être entre 1 et 365 jours.

---

### 5. Guide de Gestion des Erreurs
*   **422 Unprocessable Entity** : Le Front-end doit afficher quel champ est incorrect.
*   **500 Internal Server Error** : Souvent lié à Ollama (LLM non démarré) ou ChromaDB. Afficher un message : "L'expert est momentanément indisponible".

---

### 🚀 Conseil Intégration
Pour le graphique du simulateur, utilisez les données du champ `predictions` du backend. Ne faites aucun calcul de moyenne ou de tendance côté Front-end : **Le Backend est la seule source de vérité financière.** 📉⚖️
