---
title: "Comprendre le taux de change TND/EUR"
description: "Définition, mécanismes, impacts selon le profil, volatilité historique, spreads bancaires, horizons de confiance, modèles de prévision."
source: "Base de connaissances RAG — Assistant TND/EUR"
version: "1.0 — Mai 2025"
---

# Comprendre le taux de change TND/EUR

CHAPITRE 1 — COMPRENDRE LE TAUX DE CHANGE TND/EUR
================================================================================

1.1 Définition du taux TND/EUR
----------------------------------------------------------------------
Le taux TND/EUR exprime combien de dinars tunisiens (TND) sont nécessaires pour acheter
1 euro (EUR). Par exemple, un taux de 3,42 signifie que 1 euro coûte 3,42 dinars tunisiens.

Ce taux est dit "coté à l'incertain" du point de vue tunisien : on exprime le prix d'une
unité de devise étrangère (EUR) en monnaie nationale (TND).

Exemples de lecture :
- Taux 3,30 : 1 EUR = 3,30 TND — le dinar est relativement fort
- Taux 3,45 : 1 EUR = 3,45 TND — le dinar s'est affaibli
- Taux 3,60 : 1 EUR = 3,60 TND — le dinar est très faible face à l'euro

Le taux TND/EUR est différent du taux EUR/TND qui est son inverse :
EUR/TND = 1 / (TND/EUR)
Exemple : si TND/EUR = 3,42 alors EUR/TND = 0,2924 (c'est le prix d'un dinar en euros)

1.2 Qui fixe le taux TND/EUR ?
----------------------------------------------------------------------
En Tunisie, le dinar n'est pas librement convertible sur les marchés internationaux.
Le taux de change est administré par la Banque Centrale de Tunisie (BCT) dans le cadre
d'un régime de flottement dirigé (managed float ou dirty float).

Concrètement :
- La BCT intervient régulièrement pour stabiliser le taux
- Elle publie chaque jour ouvrable un cours officiel de référence
- Les banques commerciales appliquent des marges autour de ce cours de référence
- Il n'existe pas de marché au comptant libre comme pour l'EUR/USD

Ce régime a des conséquences importantes :
1. Le taux n'évolue pas brusquement sauf décision politique ou crise
2. Les banques commerciales ont peu de marge pour négocier le taux spot
3. La couverture via instruments dérivés complexes est limitée
4. Le change à terme reste l'instrument principal accessible aux entreprises

1.3 Hausse vs baisse — impact selon le profil
----------------------------------------------------------------------
QUAND LE TAUX TND/EUR MONTE (ex : 3,38 → 3,45) :
- Le dinar tunisien s'affaiblit face à l'euro (dépréciation du TND)
- Pour un importateur : chaque euro coûte plus de dinars — situation DÉFAVORABLE
  → Une facture de 50 000 EUR coûte 3 500 TND de plus qu'avant
- Pour un exportateur : chaque euro rapporte plus de dinars — situation FAVORABLE
  → Des recettes de 50 000 EUR valent 3 500 TND de plus qu'avant
- Pour un emprunteur en EUR : sa dette en TND augmente — situation DÉFAVORABLE
- Pour un épargnant en EUR : son épargne en TND augmente — situation FAVORABLE

QUAND LE TAUX TND/EUR BAISSE (ex : 3,45 → 3,38) :
- Le dinar tunisien se renforce face à l'euro (appréciation du TND)
- Pour un importateur : la facture EUR coûte moins en TND — situation FAVORABLE
  → Une facture de 50 000 EUR coûte 3 500 TND de moins qu'avant
- Pour un exportateur : les recettes EUR valent moins en TND — situation DÉFAVORABLE
  → Des recettes de 50 000 EUR valent 3 500 TND de moins qu'avant

Mémo rapide :
  TAUX MONTE → importateur perdant, exportateur gagnant
  TAUX BAISSE → importateur gagnant, exportateur perdant

1.4 Volatilité historique du TND/EUR
----------------------------------------------------------------------
Sur la période 2015-2025, le TND/EUR a affiché les caractéristiques suivantes :
- Tendance structurelle : dépréciation progressive du TND
- Volatilité annuelle moyenne : environ 3% à 6%
- Variation mensuelle typique : 0,5% à 1,5%
- Épisodes de forte volatilité : liés aux chocs externes (COVID-19 en 2020,
  crise alimentaire 2022, tensions sur les réserves BCT)

Ce que cela signifie en pratique :
Sur une facture de 100 000 EUR avec un délai de paiement de 90 jours :
- Variation attendue (1,5%/mois × 3 mois) : ~4,5%
- Impact financier : 100 000 × 3,40 × 4,5% = 15 300 TND de risque potentiel

Sur 60 jours :
- Variation attendue : ~3%
- Impact financier : 100 000 × 3,40 × 3% = 10 200 TND de risque potentiel

Ces chiffres justifient pleinement une stratégie de couverture pour toute facture
importante avec un délai supérieur à 30 jours.

1.5 Les spreads bancaires sur le change
----------------------------------------------------------------------
Lorsqu'une entreprise achète ou vend des euros auprès de sa banque, elle ne traite pas
au taux officiel BCT mais à un taux incluant un spread (marge bancaire).

Structure des cours :
- Cours acheteur (bid) : taux auquel la banque achète les EUR à l'entreprise
  → Inférieur au cours de référence BCT
  → Utilisé par l'exportateur qui vend ses EUR à la banque
- Cours vendeur (ask) : taux auquel la banque vend des EUR à l'entreprise
  → Supérieur au cours de référence BCT
  → Utilisé par l'importateur qui achète des EUR à la banque

Exemple :
- Cours BCT de référence : 3,4200
- Cours acheteur banque : 3,4100 (10 millimes en dessous)
- Cours vendeur banque : 3,4300 (10 millimes au-dessus)
- Spread total : 20 millimes = 0,58% sur le cours de référence

Pour une transaction de 100 000 EUR, le spread représente 680 TND de coût implicite.
Ce coût doit être intégré dans l'analyse d'une stratégie de couverture.

1.6 Horizon de confiance des prévisions
----------------------------------------------------------------------
Les modèles de prévision (LSTM, ARIMA, Prophet) produisent des estimations dont la
fiabilité décroît avec le temps. Il est essentiel de distinguer trois zones :

ZONE FIABLE — 1 à 30 jours
- Niveau de confiance : élevé (intervalle de confiance étroit)
- Utilisation : base solide pour une décision tactique immédiate
- Précision typique : ±0,5% à ±1%
- Décision possible : payer maintenant ou attendre, choix du timing

ZONE INCERTAINE — 31 à 60 jours
- Niveau de confiance : modéré (tendance indicative, chiffre précis peu fiable)
- Utilisation : orientation de la stratégie, pas de chiffre précis exploitable
- Précision typique : ±2% à ±3%
- Décision recommandée : couverture formelle plutôt que spéculation

ZONE NON FIABLE — Au-delà de 60 jours
- Niveau de confiance : faible
- Utilisation : ne pas baser une décision financière sur cette valeur
- Précision typique : ±4% ou plus
- Décision obligatoire : change à terme ou autre couverture formelle

RÈGLE D'OR : pour tout engagement financier supérieur à 30 jours, combiner la
prévision avec une couverture formelle (change à terme) qui élimine l'incertitude.

1.7 Les trois modèles de prévision utilisés
----------------------------------------------------------------------
Le système combine trois modèles complémentaires pour maximiser la précision.

LSTM — Long Short-Term Memory (poids 50%)
- Type : réseau de neurones récurrent
- Caractéristiques : capture les tendances complexes et non-linéaires sur longues séries
- Forces : excellent pour détecter des patterns dans des séries temporelles longues,
  intègre des données macro-économiques comme variables exogènes
- Limites : nécessite beaucoup de données d'entraînement, boîte noire difficile à
  interpréter, peut surajuster sur des données historiques sans généraliser

ARIMA — AutoRegressive Integrated Moving Average (poids 25%)
- Type : modèle statistique classique
- Caractéristiques : performant sur les tendances régulières et les cycles courts
- Forces : transparent, interprétable, fiable sur des tendances stables et régulières
- Limites : suppose une stationnarité de la série, moins efficace face aux ruptures
  ou aux comportements non-linéaires

PROPHET — Développé par Meta (Facebook) (poids 25%)
- Type : modèle additif pour séries temporelles
- Caractéristiques : robuste face aux données saisonnières et aux ruptures de tendance
- Forces : gère bien les effets saisonniers (fin d'année, ramadan, Aïd), résistant
  aux valeurs aberrantes, facile à interpréter
- Limites : moins précis sur les variations à très court terme, suppose des patterns
  saisonniers stables

COMBINAISON DES MODÈLES :
La prévision finale est une moyenne pondérée des trois modèles.
En cas de désaccord fort entre les modèles, le système signale une incertitude élevée.
Un désaccord supérieur à 1% entre les modèles active un signal d'alerte.

1.8 Exemple de lecture chiffrée — importateur
----------------------------------------------------------------------
Situation : importateur avec une facture de 50 000 EUR à régler dans 20 jours.

Données :
- Taux actuel (spot) : 3,40 TND/EUR
- Prévision J+20 LSTM : 3,48 TND/EUR
- Prévision J+20 ARIMA : 3,46 TND/EUR
- Prévision J+20 Prophet : 3,46 TND/EUR
- Prévision combinée J+20 : (3,48×0,50) + (3,46×0,25) + (3,46×0,25) = 3,47 TND/EUR
- Hausse prévue : +2,1%

Calculs :
- Paiement aujourd'hui : 50 000 × 3,40 = 170 000 TND
- Paiement dans 20 jours (scénario central) : 50 000 × 3,47 = 173 500 TND
- Surcoût si on attend : 3 500 TND

Recommandation : payer le plus tôt possible pour éviter 3 500 TND de surcoût.
Si le paiement ne peut pas être anticipé, envisager un change à terme.

1.9 Exemple de lecture chiffrée — exportateur
----------------------------------------------------------------------
Situation : exportateur avec 80 000 EUR à recevoir et à convertir dans 15 jours.

Données :
- Taux actuel (spot) : 3,41 TND/EUR
- Prévision J+15 combinée : 3,47 TND/EUR (+1,8%)

Calculs :
- Conversion aujourd'hui : 80 000 × 3,41 = 272 800 TND
- Conversion dans 15 jours (scénario central) : 80 000 × 3,47 = 277 600 TND
- Gain potentiel en attendant : 4 800 TND

Recommandation : attendre 15 jours avant de convertir si l'entreprise dispose d'un
compte en devises BCT. Sans ce compte, la banque convertit automatiquement.
