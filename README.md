# Framework Projets IA

Un guide en français pour créer ou reprendre un site, une application privée ou professionnelle, un tableau de bord ou une automatisation avec un assistant IA. Il fournit une méthode et des Skills ; il ne crée pas une application à lui seul.

## Commencer

1. Sur cette page GitHub, clique **Use this template** puis **Create a new repository**. Le nouveau dépôt est à toi : ton travail ne modifie pas ce modèle.
2. Ouvre ton nouveau dépôt dans ton assistant IA. Si tu ne sais pas comment le récupérer sur ton ordinateur, donne son lien à l'assistant et demande-lui de t'aider à l'ouvrir.
3. Tape `/start`. Si la commande n'est pas reconnue, écris : **« Lis `AGENTS.md`, `COMMENCER-ICI.md` et `.agents/skills/start/SKILL.md`. Guide-moi une étape à la fois. »**
4. La première question distingue **idée neuve**, **code existant**, **application à étudier avec les droits nécessaires** et **« je ne sais pas »**. L'assistant propose ensuite un mode express ou accompagné, explique pourquoi et te laisse confirmer.

Pour un projet local sans nouveau dépôt GitHub, tu peux cloner ce modèle puis demander à l'assistant de créer une copie avec `python3 scripts/nouveau_projet.py /chemin/vers/nouveau-projet`. Le script refuse un dossier existant et ne copie ni `.git`, ni mémoire personnelle, ni vrai `.env`.

## Comment il t'accompagne

Le chemin commun est : **comprendre le besoin → choisir les composants utiles → planifier un petit lot → réaliser → vérifier → clore ou livrer selon le projet**. À chaque étape, l'assistant indique la prochaine action, explique les mots nécessaires et montre une preuve légère. Il peut proposer Skills, agents, MCP ou plugins au moment utile. La personne arbitre les choix de coût, données, sécurité ou comportement ; elle garde la saisie des secrets et les autorisations humaines.

Le [mode express ou accompagné](MODES.md) adapte la longueur des explications et documents, tout en gardant les contrôles essentiels. [COMMENCER-ICI.md](COMMENCER-ICI.md) détaille la première séance ; [PARCOURS-UNIVERSEL.md](PARCOURS-UNIVERSEL.md) décrit la suite et [TESTER-UN-PROJET.md](TESTER-UN-PROJET.md) explique les vérifications.

| Besoin | À ouvrir au moment utile |
|---|---|
| Interface, design, responsive, boutons et couleurs | `parcours/LANDING-PAGE.md`, Skill `design`, `QUALITE.md` |
| Front-end, back-end, base, hébergement, domaine et DNS | `parcours/SOCLE-TECHNIQUE.md` |
| Sécurité, données et régression | `SECURITE.md`, `TESTER-UN-PROJET.md` |
| Automatisation, MCP, plugins et sous-agents | `integrations/ACTIVATION-PROGRESSIVE.md`, `agents/ROLES.md` |
| Projet existant ou POC/MVP | `parcours/REPRISE-EXISTANT.md`, Skill `init` |

## État des preuves

La structure et la copie d'un projet ont été vérifiées automatiquement. Un scénario technique de bout en bout est documenté dans [TEST-ACCEPTATION.md](TEST-ACCEPTATION.md). La découverte des Skills et l'expérience réelle d'un débutant dépendent encore de l'assistant utilisé : l'essai personnel du mainteneur reste nécessaire avant de déclarer le parcours pleinement validé. Les tests Playwright multi-navigateurs précédemment tentés dans l'environnement de développement restent non vérifiés.

## Sources et licence

Les références publiques sont dans [SOURCES.md](SOURCES.md). Le [kit public de Brice](https://github.com/BriGadja/noesia-claude-code-kit) a inspiré certaines idées de parcours ; aucun support privé de formation n'est redistribué. Licence [MIT](LICENSE).
