# Commencer ici

**Le framework est un guide de travail pour ton assistant IA, quel que soit son fournisseur.** Il t'aide à décider quoi faire, à construire par petits lots et à vérifier le résultat. Il n'installe aucun service à ton insu.

## 1. Récupère le framework

Ouvre le [dépôt GitHub du framework](https://github.com/Housseinhaj/framework-projets-ia). Le chemin conseillé est **Use this template** (« Utiliser ce modèle ») → **Create a new repository** (« Créer un dépôt ») : cela crée ton propre dépôt, séparé du modèle. Depuis l'assistant, le navigateur ou l'environnement auquel tu as accès, demande : « Aide-moi à ouvrir mon nouveau dépôt et lis `COMMENCER-ICI.md`. Explique-moi chaque action avant de la faire. » Il n'y a pas de système à choisir : l'assistant adapte la façon d'ouvrir et de travailler au contexte disponible. Ne copie jamais un projet personnel ou un secret dans le dépôt modèle.

Si tu ne veux pas créer de dépôt GitHub, tu peux cloner ou télécharger une archive du modèle. Garde l'original intact, puis crée une copie locale avec le script de l'étape 3. **Choisis une seule voie : dépôt créé avec le bouton GitHub ou copie locale par script.**

## 2. Choisis ton point de départ

| Ta situation | Première action | Premier résultat attendu |
|---|---|---|
| **Nouvelle idée** | Crée une copie du modèle, puis ouvre-la dans ton assistant. | Une fiche `projet/PROFIL.md` commencée. |
| **Code existant : POC, MVP ou application** | Ouvre d'abord le projet existant. Dans Claude Code, utilise `/init` si `CLAUDE.md` manque. | Un inventaire de l'existant, sans écraser le code. |
| **Seulement une URL, des captures ou des documents** | Donne les sources disponibles et tes droits ; l’assistant distingue ce qui est visible de ce qu’il faut reconstruire. | Inventaire sans supposer avoir le code. |
| **Je ne sais pas** | Dis ce que tu as déjà : idée, lien, dossier, captures ou rien. L’assistant pose deux ou trois questions courtes pour te guider. | Un point de départ proposé, à confirmer. |
| **Retour après une pause** | Ouvre le projet et demande `prime`. | Un résumé vérifié et une seule prochaine action. |

Si tu ne sais pas dans quelle ligne te placer, ouvre le dossier du projet et dis à l'assistant : « Lis les instructions du dossier, dis-moi ce qui existe et aide-moi à choisir la première action. »

Tu peux suivre ce même parcours sur ordinateur, téléphone ou tablette. Si l'assistant courant peut lire les fichiers ou le dépôt, il avance avec les outils disponibles. S'il ne peut pas lancer les commandes depuis cet appareil, il t'aide quand même à clarifier, décider et préparer le plan ; il ne prétend pas avoir réalisé les tests et garde une prochaine action claire. Il n'exige pas un abonnement ou une installation payante pour continuer.

La première question de `start` inclut aussi « je ne sais pas » : **« Pars-tu de zéro, d’un projet dont tu as le code, d’une application à étudier avec les droits nécessaires, ou tu ne sais pas encore ? »** L’assistant demande ensuite une seule information manquante à la fois. Si tu ne comprends pas sa question, dis « Explique-moi avec un exemple ».

## 3. Seulement si tu as choisi la voie locale, prépare la copie

Si tu as utilisé **Use this template**, passe directement à l'étape 4 dans ton nouveau dépôt. Sinon, garde ce dossier maître intact. Dans un terminal ouvert ici, demande à l'assistant d'expliquer puis de lancer :

```sh
python3 scripts/nouveau_projet.py "/chemin/vers/mon-projet"
```

La destination doit être un dossier qui n'existe pas encore. `--dry-run` montre l'action sans créer de fichier. Le script ne recopie ni mémoire personnelle ni `.env` réel. Ouvre ensuite **la copie** dans Claude Code, Codex, OpenCode ou OpenChamber.

## 4. Lance le guide

Dans Claude Code ou OpenCode, essaie `/start`. Dans Codex, sélectionne le Skill `start` ou dis « applique le Skill start ». Si le raccourci n'apparaît pas, démarre une nouvelle conversation après avoir ouvert le dossier. Si cela ne suffit pas, copie ce message :

> Lis `AGENTS.md`, `projet/STATUT.md` et `.agents/skills/start/SKILL.md`. Explique-moi où nous en sommes et aide-moi à faire une seule prochaine action. Je débute : définis les mots techniques au moment où ils deviennent utiles. Ne construis rien avant que nous ayons un plan approuvé.

`start` propose ensuite le mode express ou accompagné selon le risque et le besoin ; tu le confirmes. Si tu réponds « je ne sais pas », l'assistant commence en mode accompagné et te redemande ton choix après cette première étape. Puis il demande le but, le public et les données du projet, et recommande le parcours utile. Voir `MODES.md`. Le front-end, le back-end, la base de données, l'hébergement et le DNS sont expliqués dans `parcours/SOCLE-TECHNIQUE.md` **au moment du choix**. Un outil ou une étape peut être marqué « non nécessaire ».

## 5. Suis le même fil à chaque lot

**Décrire** dans `projet/BRIEF.md` → **planifier** un petit lot dans `projet/PLAN.md` → **relire le plan** avec `validation` → **approuver les décisions nécessaires** → **réaliser** avec `execution` → **vérifier le résultat** avec `validation` → **clore** avec `close` et retrouver la suite avec `prime`.

Un projet client ajoute la recette, la remise et éventuellement la facturation si elles sont pertinentes. Un projet personnel, interne ou client suit le même cycle ; ses branches techniques et commerciales diffèrent. Une simple landing page peut se passer de base, de dashboard et de n8n. Aucune commande seule n'autorise une dépense, une publication en production ou un envoi au client.

**Pour voir un exemple renseigné**, ouvre `exemples/LANDING-ARTISAN.md`. Les autres situations sont dans `exemples/INDEX.md`. Le détail de la méthode et les différences entre assistants restent disponibles dans `GUIDE-UTILISATEUR.md` et `COMPATIBILITE.md`.

**Pour tout autre type de projet**, suivre [PARCOURS-UNIVERSEL.md](PARCOURS-UNIVERSEL.md) ; pour la compatibilité des environnements, lire [COMPATIBILITE-ENVIRONNEMENTS.md](COMPATIBILITE-ENVIRONNEMENTS.md) ; pour la preuve des tests, suivre [TESTER-UN-PROJET.md](TESTER-UN-PROJET.md).
