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
    """
    # 1. Formater le contexte (avec limitation de sécurité)
    context_text = ""
    for i, chunk in enumerate(context_chunks):
        source = chunk['metadata'].get('source', 'Inconnue')
        # Limiter chaque chunk à 1500 caractères pour éviter la saturation de contexte
        text = chunk['text'][:1500] + "..." if len(chunk['text']) > 1500 else chunk['text']
        context_text += f"[{i+1}] (Source: {source}): {text}\n\n"
        
    # 2. Formater la situation utilisateur
    sit = user_situation
    user_context = f"""
    SITUATION DE L'UTILISATEUR :
    - Profil : {sit.get('profile', 'Non spécifié')}
    - Montant : {sit.get('amount_eur', 0)} EUR
    - Échéance : {sit.get('deadline_days', 30)} jours
    - Paire : {sit.get('currency_pair', 'TND/EUR')}
    """
    
    # 3. Formater les prévisions ML
    ml_context = f"""
    PRÉVISIONS DU MODÈLE ML (Horizon {prediction_data.get('horizon', 4)} semaines) :
    - Taux actuel : {prediction_data.get('current_rate')} TND/EUR
    - Tendance : {prediction_data.get('trend')}
    - Confiance : {prediction_data.get('confidence_score', 0) * 100}%
    """
    
    # 4. Prompt final
    prompt = f"""
    Voici les informations pour ton analyse :
    
    {user_context}
    
    {ml_context}
    
    CONTEXTE DOCUMENTAIRE :
    {context_text}
    
    MISSION :
    1. ANALYSE QUANTITATIVE : Utilise le taux actuel ({prediction_data.get('current_rate')}) et la tendance ({prediction_data.get('trend')}) pour justifier l'urgence de la couverture.
    2. FICHE TECHNIQUE DE COUVERTURE : Tu dois fournir les détails suivants sans laisser de blancs :
       - INSTRUMENT : (ex: Change à terme classique / Option)
       - MONTANT À COUVRIR : (Utilise tes propres calculs sur les {sit.get('amount_eur')} EUR de l'utilisateur).
       - ÉCHÉANCE CIBLE : (Base-toi sur les {sit.get('deadline_days')} jours demandés).
       - TAUX DE RÉFÉRENCE : {prediction_data.get('current_rate')} TND/EUR.
    3. MISE EN ŒUVRE : Détaille les étapes administratives (remise du dossier, circulaire BCT).
    4. CALCUL D'IMPACT : Calcule l'économie réalisée si le taux dérape de 5% par rapport à l'absence de couverture.
    
    Réponse structurée (Analyse des Risques, Fiche Technique, Guide d'Exécution, Impact Financier) :
    """
    return prompt
