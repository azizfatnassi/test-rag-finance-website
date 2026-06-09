---
title: "Tableaux de décision rapide"
description: "Matrices de décision importateur et exportateur selon prévision, délai, montant. Seuils d'activation des stratégies. Matrice risque/accessibilité."
source: "Base de connaissances RAG — Assistant TND/EUR"
version: "1.0 — Mai 2025"
---

# Tableaux de décision rapide

CHAPITRE 7 — TABLEAUX DE DÉCISION RAPIDE
================================================================================

Ces tableaux synthétisent les recommandations selon les cas les plus fréquents.

7.1 Décision importateur — selon prévision et délai
----------------------------------------------------------------------
Prévision    | Délai  | Flexibilité délai | Stratégie recommandée
-------------|--------|-------------------|------------------------------------------------------
Hausse > 2%  | < 30j  | Non               | Payer immédiatement (leading)
Hausse > 2%  | < 30j  | Oui               | Payer immédiatement
Hausse > 2%  | > 30j  | Non               | Change à terme auprès de la banque
Hausse > 2%  | > 30j  | Oui               | Change à terme OU échelonnement
Hausse 1-2%  | < 30j  | Oui               | Calcul coût financement vs gain change
Hausse 1-2%  | > 30j  | Non               | Change à terme recommandé
Baisse > 1%  | < 30j  | Oui               | Attendre (lagging) jusqu'à l'échéance
Baisse > 1%  | > 30j  | Oui               | Échelonner les paiements
Baisse       | > 30j  | Non               | Payer selon échéance — risque limité
Stable < 0,5%| Tout   | —                 | Gérer selon trésorerie disponible

7.2 Décision exportateur — selon prévision
----------------------------------------------------------------------
Prévision               | Horizon         | Action
------------------------|-----------------|------------------------------------------
Hausse > 1,5%           | Court (< 30j)   | Garder en EUR, convertir au pic
Hausse > 1,5%           | Incertain > 30j | Compte devises + conversion échelonnée
Hausse modérée (0,5-1,5%)| Court          | Attendre 7 à 15 jours, surveiller
Baisse prévue           | Tout horizon    | Convertir immédiatement à réception
Stable                  | Tout horizon    | Convertir selon besoins de trésorerie
Baisse forte et rapide  | Urgence         | Convertir TOUT immédiatement
Incertaine              | > 30j           | Conversion échelonnée sur 3-4 semaines

7.3 Choix de la stratégie selon le montant
----------------------------------------------------------------------
Montant de la facture  | Stratégie adaptée
-----------------------|---------------------------------------------------
< 5 000 EUR            | Paiement anticipé ou différé selon prévision
5 000 — 20 000 EUR     | Paiement anticipé/différé ou échelonnement
20 000 — 50 000 EUR    | Échelonnement OU change à terme envisageable
50 000 — 200 000 EUR   | Change à terme fortement recommandé
> 200 000 EUR          | Change à terme obligatoire + consultation banque
Recettes export > 50k  | Compte devises BCT + stratégie de conversion active

7.4 Matrice risque / accessibilité
----------------------------------------------------------------------
Stratégie            | Risque résiduel | Complexité | Accessibilité    | Délai mise en oeuvre
---------------------|-----------------|------------|------------------|---------------------
Paiement anticipé    | Très faible     | Très simple| Toutes PME       | Immédiat
Paiement différé     | Faible          | Simple     | Toutes PME       | Immédiat
Échelonnement        | Faible          | Simple     | Toutes PME       | Immédiat
Compensation naturelle| Nul            | Modéré     | Import + Export  | Compte devises requis
Change à terme       | Nul             | Modéré     | Relation bancaire| 48-72h
Vente à terme (export)| Nul            | Modéré     | Relation bancaire| 48-72h
Compte en devises    | Variable        | Modéré     | Exportateurs     | 1-3 semaines

7.5 Seuils d'activation selon la variation prévue
----------------------------------------------------------------------
Variation prévue TND/EUR | Action pour l'importateur        | Action pour l'exportateur
-------------------------|----------------------------------|---------------------------
< 0,5% (stable)          | Aucune action spéciale           | Aucune action spéciale
0,5% à 1%                | Surveiller, envisager leading     | Surveiller
1% à 2%                  | Leading ou change à terme        | Attendre si hausse
2% à 3%                  | Change à terme fortement conseillé| Conserver en EUR
> 3%                     | Change à terme URGENT            | Conserver + convertir au pic
