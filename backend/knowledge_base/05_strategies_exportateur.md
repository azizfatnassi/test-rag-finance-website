---
title: "Stratégies spécifiques à l'exportateur tunisien"
description: "Position de l'exportateur, ne pas convertir immédiatement, conversion échelonnée, compensation naturelle, vente à terme, tableau de décision exportateur, signaux d'alerte."
source: "Base de connaissances RAG — Assistant TND/EUR"
version: "1.0 — Mai 2025"
---

# Stratégies spécifiques à l'exportateur tunisien

CHAPITRE 5 — STRATÉGIES SPÉCIFIQUES À L'EXPORTATEUR TUNISIEN
================================================================================

L'exportateur est dans une position inverse à celle de l'importateur. Il reçoit des EUR
et doit les convertir en TND. Son objectif est de maximiser le taux de conversion.

5.1 Position de l'exportateur
----------------------------------------------------------------------
Mouvement du taux TND/EUR :
- TND/EUR monte → Favorable : chaque EUR rapporte plus de TND → attendre ou garder en EUR
- TND/EUR baisse → Défavorable : chaque EUR rapporte moins de TND → convertir immédiatement
- TND/EUR stable → Neutre → convertir selon les besoins de trésorerie

5.2 Stratégie 1 — Ne pas convertir immédiatement
----------------------------------------------------------------------
SI LA PRÉVISION INDIQUE QUE LE TND/EUR VA ENCORE MONTER :
Conserver les recettes EUR sur le compte devises et attendre le pic prévu.

Exemple détaillé :
- Réception de 60 000 EUR — taux actuel : 3,41 TND/EUR
- Prévision J+15 : 3,47 TND/EUR (+1,76%)
- Prévision J+30 : 3,49 TND/EUR (+2,35%)
- Prévision J+45 : retournement prévu (taux rebaisse vers 3,44)

Analyse des moments de conversion :
- Convertir aujourd'hui : 60 000 × 3,41 = 204 600 TND
- Convertir à J+15 : 60 000 × 3,47 = 208 200 TND (+3 600 TND)
- Convertir à J+30 (pic) : 60 000 × 3,49 = 209 400 TND (+4 800 TND)
- Convertir à J+45 : 60 000 × 3,44 = 206 400 TND (+1 800 TND)

Recommandation : convertir au J+30 pour maximiser le gain de 4 800 TND.

Condition : disposer d'un compte en devises BCT.
Sans ce compte, la banque convertit automatiquement à réception.

5.3 Stratégie 2 — Conversion échelonnée
----------------------------------------------------------------------
CONVERTIR LES RECETTES EN PLUSIEURS TRANCHES sur une période donnée pour moyenner
le taux. Protège contre le risque de tout convertir au pire moment.

Exemple :
- Recettes de 120 000 EUR à convertir sur 3 mois
- Convertir 40 000 EUR le mois 1 (taux 3,42)
- Convertir 40 000 EUR le mois 2 (taux 3,46)
- Convertir 40 000 EUR le mois 3 (taux 3,38)
- Taux moyen effectif : (3,42 + 3,46 + 3,38) / 3 = 3,42

Si l'exportateur avait tout converti au mois 3 : 120 000 × 3,38 = 405 600 TND
Avec échelonnement : (40 000×3,42) + (40 000×3,46) + (40 000×3,38) = 408 800 TND
Gain grâce à l'échelonnement : 3 200 TND

5.4 Stratégie 3 — Compensation naturelle
----------------------------------------------------------------------
Si l'entreprise exporte ET importe, utiliser les recettes EUR directement pour payer
les fournisseurs EUR sans aucune conversion.

Exemple complet :
- Exportateur qui reçoit 100 000 EUR/mois
- Importe pour 70 000 EUR/mois de matières premières et d'équipements
- Natural hedge : utiliser 70 000 EUR des recettes pour payer directement les fournisseurs
- Convertir uniquement les 30 000 EUR restants en TND
- Risque de change réduit de 70%
- Économie de spreads : environ 70 000 × 0,006 = 420 TND/mois

5.5 Stratégie 4 — Change à terme sur recettes futures (vente à terme)
----------------------------------------------------------------------
L'exportateur peut fixer à l'avance le taux auquel il convertira ses futures recettes.
Utilisé quand la prévision indique une baisse du TND/EUR (défavorable à l'exportateur).

Exemple :
- Exportateur attend 80 000 EUR dans 30 jours
- Taux spot actuel : 3,44
- Prévision J+30 : TND/EUR en baisse à 3,38 (appréciation du dinar)
- Taux à terme de vente proposé par la banque : 3,41

Analyse :
- Sans couverture : 80 000 × 3,38 = 270 400 TND (si prévision se réalise)
- Avec vente à terme : 80 000 × 3,41 = 272 800 TND
- Protection : + 2 400 TND grâce à la couverture

5.6 Tableau de décision exportateur
----------------------------------------------------------------------
Prévision TND/EUR       | Action recommandée
------------------------|--------------------------------------------------
Hausse prévue CT < 30j  | Garder en EUR, convertir au pic prévu
Hausse prévue > 30j     | Compte devises + conversion échelonnée
Baisse prévue           | Convertir immédiatement à réception
Baisse forte et rapide  | URGENT — convertir TOUT immédiatement
Incertaine (> 30j)      | Échelonner la conversion sur plusieurs semaines
Stable (variation < 0,5%)| Convertir selon les besoins de trésorerie

5.7 Signal d'alerte exportateur
----------------------------------------------------------------------
Si la prévision indique une baisse forte et rapide du TND/EUR (le TND se renforce
brusquement), l'exportateur doit convertir ses recettes sans délai.

Chaque jour d'attente dans ce scénario représente un manque à gagner direct et
irréversible en TND.

Seuil d'alerte recommandé : si la prévision indique une baisse du TND/EUR supérieure
à 1% dans les 7 prochains jours → CONVERTIR IMMÉDIATEMENT.
