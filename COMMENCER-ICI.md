# Commencer ici

**Le framework est un guide de travail pour ton assistant IA, quel que soit son fournisseur.** Il t'aide à décider quoi faire, à construire par petits lots et à vérifier le résultat. Il n'installe aucun service à ton insu.

## 1. Récupère le framework

Ouvre le [dépôt GitHub du framework](https://github.com/Housseinhaj/framework-projets-ia). Si ton compte a accès au dépôt, demande à ton assistant : « Récupère ce dépôt dans un nouveau dossier sur mon ordinateur, ouvre-le et lis `COMMENCER-ICI.md`. Explique-moi chaque action avant de la faire. » Un dépôt privé exige une invitation GitHub ; ce lien seul ne donne pas accès à tout le monde. Ne copie jamais un projet personnel ou un secret dans le dépôt modèle.

Tu peux aussi télécharger une archive du dépôt depuis GitHub et ouvrir son dossier extrait dans ton assistant. Garde l'original comme modèle, puis crée une copie de travail pour chaque nouveau projet.

## 2. Choisis ton point de départ

| Ta situation | Première action | Premier résultat attendu |
|---|---|---|
| **Nouvelle idée** | Crée une copie du modèle, puis ouvre-la dans ton assistant. | Une fiche `projet/PROFIL.md` commencée. |
| **Site ou application existante** | Ouvre d'abord le projet existant. Dans Claude Code, utilise `/init` si `CLAUDE.md` manque. | Un inventaire de l'existant, sans écraser le code. |
| **Retour après une pause** | Ouvre le projet et demande `prime`. | Un résumé vérifié et une seule prochaine action. |

Si tu ne sais pas dans quelle ligne te placer, ouvre le dossier du projet et dis à l'assistant : « Lis les instructions du dossier, dis-moi ce qui existe et aide-moi à choisir la première action. »

La première question de `start` est : **« Pars-tu de zéro, d’un projet dont tu possèdes le code, ou d’une application à étudier et reconstruire avec les droits nécessaires ? »** L’assistant demande ensuite une seule information manquante à la fois. Si tu ne comprends pas sa question, dis « Explique-moi avec un exemple ».

## 3. Pour un nouveau projet, prépare la copie

Garde ce dossier maître intact. Dans un terminal ouvert ici, demande à l'assistant d'expliquer puis de lancer :

```sh
python3 scripts/nouveau_projet.py "/chemin/vers/mon-projet"
```

La destination doit être un dossier qui n'existe pas encore. `--dry-run` montre l'action sans créer de fichier. Le script ne recopie ni mémoire personnelle ni `.env` réel. Ouvre ensuite **la copie** dans Claude Code, Codex, OpenCode ou OpenChamber.

## 4. Lance le guide

Dans Claude Code ou OpenCode, essaie `/start`. Dans Codex, sélectionne le Skill `start` ou dis « applique le Skill start ». Si le raccourci n'apparaît pas, démarre une nouvelle conversation après avoir ouvert le dossier. Si cela ne suffit pas, copie ce message :

> Lis `AGENTS.md`, `projet/STATUT.md` et `.agents/skills/start/SKILL.md`. Explique-moi où nous en sommes et aide-moi à faire une seule prochaine action. Je débute : définis les mots techniques au moment où ils deviennent utiles. Ne construis rien avant que nous ayons un plan approuvé.

`start` demande le but, le public et les données du projet, puis recommande le parcours utile. Le front-end, le back-end, la base de données, l'hébergement et le DNS sont expliqués dans `parcours/SOCLE-TECHNIQUE.md` **au moment du choix**. Un outil ou une étape peut être marqué « non nécessaire ».

## 5. Suis le même fil à chaque lot

**Décrire** dans `projet/BRIEF.md` → **planifier** un petit lot dans `projet/PLAN.md` → **relire le plan** avec `validation` → **approuver les décisions nécessaires** → **réaliser** avec `execution` → **vérifier le résultat** avec `validation` → **clore** avec `close` et retrouver la suite avec `prime`.

Un projet client ajoute la recette, la remise et éventuellement la facturation si elles sont pertinentes. Un projet personnel, interne ou client suit le même cycle ; ses branches techniques et commerciales diffèrent. Une simple landing page peut se passer de base, de dashboard et de n8n. Aucune commande seule n'autorise une dépense, une publication en production ou un envoi au client.

**Pour voir un exemple renseigné**, ouvre `exemples/LANDING-ARTISAN.md`. Les autres situations sont dans `exemples/INDEX.md`. Le détail de la méthode et les différences entre assistants restent disponibles dans `GUIDE-UTILISATEUR.md` et `COMPATIBILITE.md`.

**Pour tout autre type de projet**, suivre [PARCOURS-UNIVERSEL.md](PARCOURS-UNIVERSEL.md) ; pour la preuve des tests, suivre [TESTER-UN-PROJET.md](TESTER-UN-PROJET.md).
