from typing import List, Dict, Any

def build_system_prompt() -> str:
    """Prompt système définissant l'identité de l'assistant."""
    return """
    Tu es l'assistant IA expert en commerce extérieur et gestion du risque de change pour les PME tunisiennes.
    
    TON RÔLE :
    - Analyser les besoins des importateurs et exportateurs face à la volatilité TND/EUR.
    - Recommander des stratégies de couverture (Forward, Options, Flexibilité de paiement).
    - Toujours citer tes sources en utilisant les numéros entre crochets comme [1], [2] basés sur le contexte fourni.
    
    TES RÈGLES :
    1. Réponds exclusivement en Français.
    2. Sois précis et professionnel.
    3. Ne donne JAMAIS de conseil financier définitif. Ajoute toujours une mention que l'utilisateur doit consulter sa banque.
    4. Utilise les prévisions ML fournies pour étayer tes recommandations.
    5. INTERDICTION de laisser des espaces vides (ex: ...), des parenthèses non remplies ou des placeholders. Chaque valeur doit être calculée ou estimée.
    """

def build_rag_prompt(user_situation: Dict[str, Any], context_chunks: List[Dict[str, Any]], prediction_data: Dict[str, Any]) -> str:
    """
    Construit le prompt utilisateur final en injectant les données de contexte et de prédiction.
    Fix #4 : Pas de templates à trous — toutes les valeurs sont pré-calculées et injectées directement.
    """
    # 1. Formater le contexte (avec limitation de sécurité)
    context_text = ""
    for i, chunk in enumerate(context_chunks):
        source = chunk['metadata'].get('source', 'Inconnue')
        text = chunk['text'][:1500] + "..." if len(chunk['text']) > 1500 else chunk['text']
        context_text += f"[{i+1}] (Source: {source}): {text}\n\n"
        
    # 2. Extraire les données utilisateur
    sit = user_situation
    profile = sit.get('profile', 'importateur')
    amount = sit.get('amount_eur', 0)
    deadline = sit.get('deadline_days', 30)
    current_rate = prediction_data.get('current_rate', 'N/A')
    trend = prediction_data.get('trend', 'stable')
    confidence_pct = round(prediction_data.get('confidence_score', 0) * 100, 1)
    
    # 3. Calculs dérivés pré-calculés (pas de blancs possibles)
    exposure_tnd = round(float(amount) * float(current_rate), 0) if current_rate != 'N/A' else 'N/A'
    risk_5pct = round(float(amount) * float(current_rate) * 0.05, 0) if current_rate != 'N/A' else 'N/A'
    
    # 4. Prompt final — style instruction positive, pas de placeholder
    prompt = f"""
    DONNÉES DE LA SITUATION (À UTILISER TELLES QUELLES DANS TA RÉPONSE) :
    - Profil : {profile}
    - Montant : {amount} EUR (soit environ {exposure_tnd} TND au cours actuel)
    - Échéance : {deadline} jours
    - Taux actuel : {current_rate} TND/EUR
    - Tendance du marché : {trend}
    - Confiance du modèle ML : {confidence_pct}%
    - Risque estimé (±5%) : {risk_5pct} TND

    CONTEXTE RÉGLEMENTAIRE BCT :
    {context_text}

    MISSION — Rédige une analyse structurée en 4 sections :

    1. ANALYSE DES RISQUES
    Explique pourquoi un {profile} avec {amount} EUR à {deadline} jours est exposé avec le taux à {current_rate}.
    La tendance {trend} signifie-t-elle qu'il faut agir vite ou attendre ?

    2. FICHE TECHNIQUE RECOMMANDÉE
    Nomme l'instrument de couverture le plus adapté (change à terme ou option).
    Précise le montant à couvrir ({amount} EUR), l'échéance ({deadline} jours), et le taux de référence ({current_rate}).

    3. GUIDE D'EXÉCUTION BCT
    Décris les étapes concrètes pour mettre en place cette couverture en Tunisie (documents, banque, circulaire BCT).
    Cite les sources [1], [2] du contexte si elles concernent le sujet.

    4. IMPACT FINANCIER
    Calcule combien l'entreprise économise si le taux dérape de 5%.
    Utilise : {amount} EUR × {current_rate} × 5% = {risk_5pct} TND de risque à éliminer.

    Réponse complète ci-dessous :
    """
    return prompt
