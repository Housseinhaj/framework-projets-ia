# Sécurité et confidentialité

## Classer le risque

**Simple** : contenu public sans compte ni donnée sensible. **Renforcé** : formulaire, accès client, automatisation externe ou données métier. **Sensible** : données privées, rôles multiples, paiements, décisions importantes ou exposition publique étendue. Cette classification guide la profondeur des contrôles ; la personne responsable du projet confirme les choix qui changent l'exposition ou le coût.

## Contrôles de base

1. Inventorier les données, leurs propriétaires, les accès et les services externes.
2. Accorder aux agents, plugins et MCP le minimum de permissions nécessaires. Examiner leur provenance, licence, version et actions avant activation.
3. Garder les secrets dans un coffre ou des variables d'environnement non versionnées ; ne pas les coller dans des prompts ou rapports. Suivre `ENVIRONNEMENT.md` pour `.env` et `.env.example`.
4. Utiliser des données de test fictives pour les essais et captures.
5. Vérifier les entrées, les droits d'accès, les erreurs et les journaux selon l'architecture choisie.
6. Préparer sauvegarde, restauration, surveillance et révocation des accès lorsque le service les requiert.
7. Bloquer toute publication ou transmission tant que `QUALITE.md` n'est pas rempli et approuvé.

Un fichier d'instructions n'est pas une barrière de sécurité. Les permissions de l'outil, les règles du dépôt, les protections de la plateforme et, si utile, les hooks doivent faire appliquer les interdictions techniques. Ne pas activer un hook qui envoie des données à un tiers sans examen et accord.
