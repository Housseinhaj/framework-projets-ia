# Commencer ici

Ce guide t’accompagne depuis la copie du framework jusqu’à la première étape de ton projet. Tu n’as pas besoin de savoir programmer.

## 1. Récupère les fichiers

**Sans compte GitHub :** [télécharge le ZIP](https://github.com/Housseinhaj/framework-projets-ia/archive/refs/heads/main.zip). Sur ton ordinateur, ouvre le fichier téléchargé pour obtenir le dossier du framework.

**Avec un compte GitHub :** ouvre **[Créer ma copie](https://github.com/Housseinhaj/framework-projets-ia/generate)**, connecte-toi si GitHub le demande, donne un nom à ta copie et clique **Create repository**. Tu peux choisir de la garder privée. Cette étape crée une copie sur GitHub ; elle ne l’ouvre pas encore dans l’assistant IA.

Un **dépôt** est simplement un dossier de projet conservé sur GitHub. Le framework est gratuit. Certains assistants ou services peuvent demander un compte, un abonnement ou une API payante : vérifie avant d’activer quoi que ce soit. Tu peux lire et copier les fichiers sans payer le framework.

## 2. Fais ouvrir le dossier dans l’assistant IA

Un **assistant IA** est l’application dans laquelle tu échanges avec un modèle et où tu peux lui donner accès aux fichiers d’un projet. Ce n’est pas simplement la page Web de GitHub ni une extension de navigateur.

Choisis une seule façon de lui donner les fichiers :

- **Tu as téléchargé le ZIP :** dans l’application d’assistant, choisis **Ouvrir un dossier / Ouvrir un projet**, puis sélectionne le dossier décompressé.
- **Tu as créé une copie sur GitHub :** soit tu télécharges le ZIP depuis cette copie et ouvres le dossier comme ci-dessus, soit tu connectes GitHub dans l’assistant si celui-ci propose cette fonction, puis tu sélectionnes le dépôt. Pour une copie publique, une application locale autorisée à gérer des fichiers peut recevoir le lien et créer un nouveau dossier à ta demande. Pour une copie privée, passe par ta session GitHub ou la connexion officielle de l’application. Demande ensuite à l’assistant de confirmer qu’il voit les fichiers.

Ne donne jamais ton mot de passe GitHub à l’assistant. Si la copie est privée, le lien seul ne suffit pas : ouvre-la depuis une session GitHub autorisée ou utilise la connexion officielle proposée par l’application.

## 3. Lance `start` dans le champ de message de l’assistant

N’écris pas `/start` dans GitHub. Écris-le dans la conversation de l’assistant, une fois le dépôt ou le dossier ouvert. Le raccourci dépend de l’outil :

| Outil | Pour lancer le guide |
|---|---|
| **Codex** | Ouvre le dossier comme projet. Dans l’application, choisis le Skill `start` dans la liste des Skills. Dans Codex CLI ou l’extension, écris `$start` ou ouvre `/skills` et choisis `start`. |
| **Claude Code** | Écris `/start` dans la conversation du projet. |
| **OpenCode** | Écris `/start` pour la commande du projet, ou `@start` pour demander le Skill. |
| **OpenChamber** | Écris `$` puis choisis le Skill `start` dans la liste. Le menu `/` sert aux commandes. |

Si le raccourci n’apparaît pas ou n’est pas reconnu, et que le dossier n’est pas encore ouvert, copie ce message dans une application capable d’accéder aux fichiers de ton ordinateur :

> Le dépôt public du framework est https://github.com/Housseinhaj/framework-projets-ia. Aide-moi à récupérer ses fichiers dans un nouveau dossier sur mon ordinateur. Demande-moi où le créer. Ouvre ensuite ce dossier, confirme que tu vois `AGENTS.md` et `.agents/skills/start/SKILL.md`, puis guide-moi une étape à la fois. Je débute. Propose un plan avant toute modification.

Si le dossier est déjà ouvert mais que l’assistant ne voit pas les fichiers, demande-lui de vérifier l’accès et d’indiquer le dossier visible. Ne lui demande pas de télécharger une deuxième copie. Il ne doit jamais prétendre avoir lu un fichier inaccessible.

## 4. Réponds à la première question

Le guide te demande si tu pars d’une idée neuve, d’un projet existant, d’une application à étudier avec les droits nécessaires, ou si tu ne sais pas encore. Réponds simplement. Il choisira avec toi la prochaine étape et expliquera les termes utiles au moment où ils deviennent nécessaires.

L’assistant doit proposer un plan avant de modifier le projet. Tu gardes la décision pour les coûts, les données, la sécurité et les actions qui demandent ton autorisation. Les services payants ne sont jamais activés sans ton accord.

**Tu reprends un projet existant ?** Ouvre dans l’assistant le dossier du framework **et** celui du projet à reprendre. Demande-lui de confirmer les deux chemins et de lire `.agents/skills/start/SKILL.md` et `parcours/REPRISE-EXISTANT.md` dans le framework. Puis demande : « Fais seulement un inventaire en lecture seule du projet existant. Ne modifie aucun fichier. » Si l’application n’accepte qu’un dossier, ajoute le framework comme contexte ou joins ces deux fichiers. Le guide de [reprise d’un projet existant](parcours/REPRISE-EXISTANT.md) explique les étapes et le Skill `init`.

Les fiches de ce projet sont écrites dans **son** dossier (`projet/`), jamais dans celui du framework. Deux projets ont donc deux dossiers de fiches.

**Projet déjà outillé ?** Demande un premier contrôle en lecture seule des consignes (`AGENTS.md` / `CLAUDE.md`), du README, des tests et de l’état Git. Attends un résumé des fichiers examinés, des contrôles réellement lancés, des résultats et des inconnues. Ne demande aucune modification avant le plan.

**Tu veux aller plus vite ?** Après le démarrage, dis : « Je préfère le mode express ; garde les contrôles essentiels et explique les décisions qui ont un impact. »

**Tu veux comprendre la suite ?** Le [parcours universel](PARCOURS-UNIVERSEL.md) décrit les étapes d’un projet. L’assistant te dirige vers les autres guides seulement quand ils sont utiles.
