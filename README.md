# Framework Projets IA

**Première visite : ouvrir `COMMENCER-ICI.md`**, puis lancer le Skill `start` dans une copie du framework. Cette page est l'unique entrée pour un débutant ; le présent README sert de carte de référence. `MODE-GUIDE.md` règle l'accompagnement dans tous les parcours.

**Front-end, back-end, base de données, hébergeur et DNS :** ouvrir `parcours/SOCLE-TECHNIQUE.md` après le profil du projet. La fiche explique HTML/CSS/JavaScript et situe Supabase, Vercel, Cloudflare Pages et OVHcloud comme options à décider selon le besoin.

Framework ouvert pour concevoir, réaliser, évaluer, livrer et maintenir des projets numériques avec un assistant IA. Ses textes, modèles et critères sont originaux. Le [kit public de Brice](https://github.com/BriGadja/noesia-claude-code-kit) fait partie des références méthodologiques ; aucun support privé de formation n’est redistribué.

## Démarrer en 5 minutes

**Entrée guidée dans une copie du framework :** après avoir ouvert le dossier dans l'assistant, lancer le Skill `start` (`/start` dans Claude Code ou OpenCode, `$start` ou sélection du Skill dans Codex si disponible). Il détecte si cette copie est neuve ou déjà utilisée et propose la prochaine action. Dans un dépôt tiers où les Skills n'ont pas été ajoutés, commencer par `parcours/REPRISE-EXISTANT.md` ; Claude Code offre sa commande native `/init` même sans le framework. Le script ci-dessous reste le moyen de créer une copie neuve.

1. Dupliquer ce dossier pour un nouveau projet, sans écraser un projet existant.
2. Ouvrir `AGENTS.md` avec Claude Code, Codex, OpenCode ou OpenChamber. Dans Claude Code, `CLAUDE.md` importe les mêmes règles.
3. Remplir `projet/PROFIL.md` avec le besoin, le client, les données, le budget, les outils déjà disponibles et le niveau de risque. Une inconnue reste « à confirmer ».
4. Suivre `METHODE.md`. Pour une page de présentation, partir de `parcours/LANDING-PAGE.md` ; pour une application, de `parcours/WEBAPP.md` ; pour une automatisation, de `parcours/N8N.md`. Les parcours se combinent.
5. À chaque phase, conserver dans `projet/DECISIONS.md` la décision, sa raison et sa preuve. Utiliser `QUALITE.md` avant toute livraison.

Pour comprendre **le parcours complet avec un exemple concret**, lire d'abord `GUIDE-UTILISATEUR.md` ; `GUIDE-PAS-A-PAS.md` sert de rappel court. Les phases commerciales, la facturation, les sous-agents, MCP, plugins et services externes sont activés seulement lorsque le projet le justifie. `integrations/ACTIVATION-PROGRESSIVE.md` indique quand envisager chaque capacité et comment la vérifier.

Le framework ne choisit ni fournisseur, ni abonnement, ni architecture à ta place. Il prépare un arbitrage lorsque ce choix touche au coût, à la sécurité, aux données ou au comportement attendu.

## Carte du dossier

| Fichier ou dossier | Rôle |
|---|---|
| `AGENTS.md`, `CLAUDE.md` | Règles communes et adaptation Claude Code |
| `MODE-GUIDE.md` | Façon d'accompagner un débutant à chaque étape et dans chaque Skill |
| `METHODE.md`, `QUALITE.md`, `SECURITE.md` | Cycle de projet et critères de passage |
| `PROGRAMME.md`, `PROGRESSION.md`, `exercices/` | Apprentissage progressif en français |
| `SOURCES.md`, `ACTUALISATION.md` | Références, dates et contrôle des évolutions |
| `MEMORY.md` | Mémoire personnelle locale, exclue de Git |
| `.env.example`, `ENVIRONNEMENT.md` | Modèle de variables sans secret et mode d'emploi ; le vrai `.env` reste local |
| `projet/` | Profil, brief, plan, état de reprise et fiches facultatives ; contenu versionnable s'il ne contient pas de données confidentielles |
| `modele-projet/` | Copies vierges utilisées par le script de nouveau projet |
| `parcours/SOCLE-TECHNIQUE.md` | Front-end, back-end, données, hébergement et DNS expliqués au moment utile |
| `parcours/` | Variantes landing page, application, dashboard, n8n, livraison |
| `.agents/skills/` | Procédures réutilisables, découvertes par Codex et OpenCode |
| `.claude/skills/` | Liens vers ces mêmes Skills pour Claude Code |
| `agents/`, `integrations/` | Rôles déléguables, catalogue et procédures d'activation |
| `exemples/` | Cas remplis montrant les décisions, les preuves et les branches facultatives |

## Usage des commandes

Les Skills personnalisés comprennent `start`, `init`, `prime`, `brainstorm`, `architect`, `design`, `qualifier`, `chiffrer`, `evoluer`, `validation`, `execution`, `close`, `livrer`, `diagnostic-securite`, `dashboard` et `n8n`. Selon l'outil, invoquer le Skill par `/nom`, `$nom`, le sélecteur de Skills, ou demander « applique la procédure nom ». Dans Claude Code, `/init`, `/plan` et `/clear` sont natifs ; le Skill portable `init` n'y remplace pas `/init`. Voir `COMPATIBILITE.md` pour la reprise d'un projet existant sans `CLAUDE.md`. Une commande ne donne jamais, à elle seule, l'autorisation de déployer, de payer ou d'envoyer au client.

## Exemple de première mission

« Je veux une landing page pour un artisan. Aide-moi à remplir le profil, explique les mots nouveaux, propose le parcours le plus simple et arrête-toi avant tout coût ou publication. »

## Statut

Version initiale locale du 27 novembre 2026. Conserver ce dossier maître comme modèle ; créer une copie neuve avant d'y inscrire des données de projet. Le script utilise `modele-projet/` et ne recopie ni la mémoire personnelle, ni un projet déjà rempli, ni les données privées. Les adaptations doivent être vérifiées dans chaque outil installé. Aucune intégration n'est activée par défaut. Lire `SOURCES.md` pour les limites de l'inventaire Noésia et `COMPATIBILITE.md` pour les vérifications par outil.

## Chemin commun et preuves

[PARCOURS-UNIVERSEL.md](PARCOURS-UNIVERSEL.md) guide site, application privée, outil interne ou automatisation avec tout assistant compatible avec les fichiers du projet. [TESTER-UN-PROJET.md](TESTER-UN-PROJET.md) décrit les contrôles concrets et les preuves.
