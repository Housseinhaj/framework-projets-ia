# Essai technique du parcours — 28 novembre 2026

**Cas fictif :** Atelier Lune, petite page personnelle de réparation de vélos. Aucun compte, donnée collectée, achat, publication ou client réel.

| Étape | Action réalisée | Résultat observé |
|---|---|---|
| Copie neuve | `python3 scripts/nouveau_projet.py <dossier-neuf>` | Copie créée ; mémoire, secrets et historique Git du modèle non copiés. |
| Accueil | Lecture du Skill `start` et simulation de la réponse « idée neuve » | Le Skill oriente vers profil, mode et une prochaine action ; **détection réelle de `/start` dans un assistant non testée ici**. |
| Mode | Choix fictif « express », sans données privées | Profil court ; contrôles essentiels conservés. **Confirmation par un véritable utilisateur non testée ici**. |
| Besoin et plan | Profil, brief, lot et critères « Fait quand » remplis dans la copie | Une page statique suffit ; base, back-end, n8n et facturation classés non nécessaires. |
| Réalisation | Page HTML/CSS créée dans la copie | Exemple conservé dans [exemples/atelier-lune/index.html](exemples/atelier-lune/index.html). |
| Contrôle | Analyse HTML, trois services, balise viewport, lien fictif ; serveur HTTP local | Contrôles de contenu passés ; HTTP 200 et titre observés. Ce n'est pas un test visuel, clavier, lecteur d'écran ou Playwright. |
| Clôture | Recette et statut de la copie mis à jour | Prochaine action indiquée : revue visuelle et utilisateur si le projet devient réel. |

**Friction relevée :** le README précédent présentait plusieurs points d'entrée, des mentions obsolètes et aucune branche « je ne sais pas ». Ils ont été corrigés. Le test des liens locaux a d'abord détecté l'absence du présent rapport, puis a été relancé après sa création.

**Critère encore ouvert :** l'essai personnel de Moussa et la découverte effective de `/start` dans son assistant. Le parcours ne sera déclaré pleinement validé qu'après son retour. Les essais Playwright multi-navigateurs antérieurs ont été bloqués au lancement de ces navigateurs dans l'environnement de test ; ils ne sont pas comptés comme passés.

## Vérifications supplémentaires — 28 novembre 2026

Les contradictions entre les guides et le Skill `start` ont été corrigées : la question initiale figure maintenant dans le Skill, qui propose les deux modes de `MODES.md` et attend une confirmation avant de noter le choix comme décidé. La copie Claude des Skills est contrôlée contre la source `.agents/skills` ; l'exception `init` correspond à la commande native de Claude Code.

`python3 -m unittest discover -s tests -v` a réussi sur trois cas : simulation sans écriture, destination existante laissée intacte, copie neuve avec fiches et exclusions. `python3 scripts/verifier_framework.py`, `python3 scripts/verifier_liens.py` et `python3 scripts/synchroniser_skills.py` ont également réussi localement. Ces résultats vérifient les fichiers et le script, **pas** le comportement d'un assistant IA.

Cinq copies temporaires isolées ont ensuite été créées pour vérifier la présence des ressources de démarrage d'une page simple, d'une application privée, d'une automatisation, d'une livraison client et d'une reprise d'existant. Les cinq copies ont réussi et ne contenaient ni `.git` ni `.env`. Il s'agit d'un contrôle de **distribution des parcours**, sans application fonctionnelle, service externe ni client réel. Les contrôles d'accès, les événements n8n, la remise client et la compatibilité réelle des commandes restent **non vérifiés**.

La grille [ESSAI-DEBUTANT.md](ESSAI-DEBUTANT.md) prépare l'essai personnel de Moussa. Son résultat doit être ajouté ici après l'essai, sans remplacer un « non vérifié » par une réussite supposée.
