---
name: execution
description: Réaliser un lot d'un plan approuvé en conservant les fichiers existants, avec tests et preuves, puis signaler les écarts.
---

# Exécution contrôlée

Appliquer `MODE-GUIDE.md` : situer l’étape, expliquer les mots nouveaux, guider une petite action à la fois et montrer la preuve avant de continuer.

Vérifier que le lot et les décisions nécessaires sont approuvés dans `projet/PLAN.md` ou dans la conversation actuelle. Inspecter l'état réel du projet et garder un chemin de retour. Réaliser une tâche à la fois ; cocher une tâche seulement après le critère « Fait quand » et sa preuve. Tester le comportement normal, l'erreur et les cas limites pertinents ; vérifier visuellement si l'interface change. En cas d'écart qui touche périmètre, données, sécurité, coût ou comportement, arrêter la partie dépendante et proposer un arbitrage. Ne pas déployer en production, acheter, transférer ou envoyer au client sans accord explicite propre à cette action. Mettre à jour le plan et `projet/STATUT.md`, puis proposer `validation` en mode « après exécution ».

## Corriger un défaut

Quand la demande est « ça ne marche pas » ou « le résultat est faux », suivre cet ordre :

1. **Reproduire** : lancer le programme et noter le résultat obtenu et le résultat attendu.
2. **Trouver la cause racine** : dire en une phrase pourquoi le résultat est faux. Si une règle métier manque, la demander avant de corriger.
3. **Tester d'abord** : écrire dans le projet un test avec des données fictives, le lancer et montrer qu'il échoue à cause du défaut.
4. **Corriger** avec le plus petit changement possible, puis relancer le test qui reproduit le défaut, les tests impactés et un cas voisin pertinent (non-régression). Montrer qu'ils passent. Garder le test.
   - Une preuve encore valable, parce que ce qu'elle vérifie n'a pas changé, peut être réutilisée. Noter alors sa date, le commit vérifié et ce qu'elle couvre.
   - La suite complète est réservée aux changements transverses, aux changements touchant la sécurité ou les données, et aux risques de régression avérés.

Cet ordre est obligatoire pour la connexion, les droits, les données (dont tout calcul sur des quantités), les notes et les paiements. Si un test automatique est impossible, écrire une vérification manuelle répétable et noter « non automatisé ».
