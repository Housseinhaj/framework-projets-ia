# Reprendre un projet existant

Le point de départ peut être un dépôt GitHub, un dossier local, un export de POC/MVP, une URL, des captures ou de la documentation. **Cloner un dépôt** récupère le code accessible ; **étudier une URL** révèle seulement ce que l’interface expose. Demander qui possède l’application et quels éléments peuvent être réutilisés. Garder le framework et le projet source dans deux dossiers séparés pendant l’inventaire ; préparer ensuite un plan d’intégration sans écraser les fichiers du projet.

1. Ouvrir dans l’assistant les deux dossiers séparés : le dossier du framework (pour ses règles et Skills) et le dossier du projet existant (pour l’inspection). Si l’assistant ne peut ouvrir qu’un dossier, ajouter le dossier du framework comme contexte ou joindre `AGENTS.md`, `.agents/skills/start/SKILL.md` et ce guide. Ne jamais déplacer le projet existant dans le framework.
2. Demander à l’assistant de confirmer les chemins des deux dossiers et de citer les fichiers qu’il voit. S’il ne voit pas le framework, ne pas lancer l’inventaire : ouvrir le bon dossier ou utiliser la phrase de secours de `COMMENCER-ICI.md`.
3. Identifier propriétaire du code, des comptes, des données et des sauvegardes ; confirmer les droits d'accès. Faire ensuite un état des lieux en lecture seule : structure, versions, dépendances, déploiement, tests, coûts, incidents et tâches ouvertes. Ne modifier aucun fichier durant cet inventaire.
   Si le projet ne contient pas de `CLAUDE.md`, utiliser `/init` **dans Claude Code** à la racine après cet inventaire. La commande native crée une première description technique du projet. Relire le fichier, compléter le but du produit, le public, les usages et les consignes récurrentes ; vérifier les commandes de test avant de les y inscrire. Dans Codex ou OpenCode, appliquer le Skill `init` pour préparer `AGENTS.md` et, si Claude Code sera utilisé, un adaptateur `CLAUDE.md`. Si les fichiers existent déjà, les améliorer sans les écraser.
4. Reproduire un parcours principal dans un environnement de test ; distinguer fonctionnement observé et supposé.
5. Cartographier données, intégrations et risques de migration. Préparer sauvegarde et retour arrière avant toute modification.
6. Reconstituer `projet/PROFIL.md` et `projet/DECISIONS.md` avec les inconnues explicitement marquées.
7. Prioriser correction urgente, stabilisation et évolution. Faire confirmer le périmètre et le coût avant un changement.

Ne pas remplacer une application entière simplement parce qu'elle est ancienne. Comparer réparation, mise à jour progressive et refonte selon preuve, risque et coût.
