# Compatibilité des assistants

**État des preuves :** la structure des fichiers, les symlinks et la copie dans un nouveau projet sont vérifiés localement par le script du dépôt. La découverte effective des Skills, les permissions et l'exécution des commandes dans chaque version de Claude Code, Codex, OpenCode et OpenChamber restent à vérifier sur un projet fictif avec les outils installés. Le tableau ci-dessous décrit l'adaptation prévue, pas une certification multi-assistant.

Le workflow de `METHODE.md` est le contrat portable. Les commandes et chemins sont des adaptateurs. Ne pas confondre compatibilité des fichiers avec équivalence des permissions ou des résultats.

`start` est un Skill propre à ce framework : `.claude/skills/start/` pour Claude Code, `.agents/skills/start/` pour Codex et OpenCode, plus le raccourci `.opencode/commands/start.md`. Selon l'outil, invoquer `/start`, `$start`, le sélecteur de Skills ou une demande en langage naturel. Vérifier sa découverte dans la version installée avant de compter sur le raccourci.

| Outil | Instructions | Skills | Contrôle à effectuer |
|---|---|---|---|
| Claude Code | `CLAUDE.md` importe `AGENTS.md` | `.claude/skills/` | Vérifier `/context`, `/skills`, `/plan`, `/clear`, permissions et hooks |
| Codex | `AGENTS.md` | `.agents/skills/` | Vérifier la découverte des Skills et les permissions disponibles |
| OpenCode | `AGENTS.md` | `.agents/skills/` et raccourcis `.opencode/commands/` | Vérifier noms, agents, plugins et règles de permission dans la version installée |
| OpenChamber | S'appuie sur son environnement OpenCode ; confirmer la configuration réelle | Skills gérés aussi dans l'interface | Vérifier que le projet, le Skill et le MCP sont effectivement visibles |

Dans ce dossier maître, `.claude/skills/` contient des liens vers `.agents/skills/`. Le script de nouveau projet et l'archive livrée transforment ces liens en copies pour fonctionner aussi sur les systèmes qui ne suivent pas les liens symboliques. Lorsqu'un Skill change dans un projet copié, synchroniser les deux chemins ou choisir un seul outil comme source ; éviter deux versions contradictoires. OpenCode peut montrer les deux chemins : vérifier les éventuels doublons avant usage.

`/init`, `/plan` et `/clear` sont natifs dans Claude Code. Sur un projet existant sans `CLAUDE.md`, `/init` crée un premier fichier à partir du code ; si le fichier existe, la commande suggère des améliorations. Relire et compléter le but du produit, les usages et les consignes récurrentes, puis vérifier le chargement avec `/context all`. Dans une copie neuve du framework, `CLAUDE.md` et `AGENTS.md` existent déjà : `/init` est facultatif. OpenCode reçoit ici des raccourcis `/init` et `/plan` ; `/init` applique le Skill portable `.agents/skills/init/` sans écraser les instructions existantes. Le Skill `validation` prépare une revue du plan ; `execution` travaille uniquement sur un plan approuvé. `/clear` dépend du mécanisme natif de nouvelle conversation de chaque outil : aucun simple prompt ne peut garantir l'effacement du contexte. Dans un outil sans alias `/...`, formuler la demande en langage naturel. Un changement d'assistant commence toujours par `prime` et la lecture des décisions, jamais par une supposition sur l'état de la conversation précédente.

**Test de compatibilité** : sur un projet fictif, vérifier chargement des règles, découverte d'un Skill, refus d'une action non approuvée, reprise de contexte et résultat d'un test. Noter outil, version, date et résultat dans `projet/DECISIONS.md`.

## Autres modèles et fournisseurs

La méthode par fichiers (`AGENTS.md`, profil, plan, décisions, statut, recette) ne dépend pas d’un fournisseur. Sur OpenAI, Anthropic, Gemini, DeepSeek, Grok, Qwen, Mistral ou un autre modèle, commencer par vérifier la lecture des fichiers et les outils réellement disponibles. Les commandes `/...`, Skills, MCP et sous-agents peuvent être absents ou différents : appliquer alors les instructions en langage naturel. Ne pas annoncer une compatibilité complète sans essai dans la version concernée.
