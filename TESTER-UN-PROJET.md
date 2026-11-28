# Vérifier un projet en pratique

But : prouver que le résultat attendu fonctionne. L'assistant exécute les contrôles disponibles et consigne outil, version, date, scénario, résultat et preuve dans `projet/RECETTE.md`. Un lancement bloqué vaut **non vérifié**, jamais « réussi ».

## Choisir les tests utiles

1. Reprendre les critères « Fait quand » de `projet/PLAN.md` ; vérifier le chemin normal, l'erreur et la limite pertinente.
2. Si une interface existe, démarrer localement le projet, vérifier mobile et ordinateur, navigation clavier, liens, formulaires et affichage réel. Une capture ne remplace pas un clic fonctionnel.
3. Si Playwright est disponible, vérifier la version et installer les navigateurs correspondants selon sa [documentation officielle](https://playwright.dev/docs/browsers). Exécuter le même parcours sur Chromium, Firefox et WebKit. Ne pas conclure à une régression du site si le navigateur ne démarre pas : noter l'erreur d'environnement et tester manuellement en attendant.
4. Si le projet est un site, lancer [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview) sur mobile et ordinateur, conserver le JSON/HTML et lire les avertissements. Performance, accessibilité, bonnes pratiques et SEO sont des indices ; les seuils sont décidés pour le projet. Vérifier manuellement ce que l'automatisation ne couvre pas.
5. Si le projet a une API, une base, des comptes ou des données privées, tester les règles d'accès et les refus côté serveur. Si n8n est utilisé, tester événement valide, invalide et doublon. Si les données comptent, tester sauvegarde **et restauration**.
6. Corriger les défauts vérifiés, relancer seulement les contrôles touchés et produire un verdict avec risques résiduels.

Avant de publier ou transmettre, relire la recette, les secrets, les permissions, les coûts récurrents et le plan de retour arrière. Publication en production et envoi à un tiers nécessitent l'accord humain explicite.
