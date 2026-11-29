# Framework Projets IA

Un guide en français pour créer ou reprendre un site, une application privée ou professionnelle, un tableau de bord ou une automatisation avec un assistant IA. Il fournit une méthode et des Skills ; il ne crée pas une application à lui seul.

Créé par **Moussa EL HAGE** — concepteur de solutions numériques avec l’IA.

## Commencer

1. Sur cette page GitHub, clique **Use this template** (« Utiliser ce modèle »), puis **Create a new repository** (« Créer un dépôt »). Le nouveau dépôt est à toi : ton travail ne modifie pas ce modèle. C'est le chemin conseillé si tu veux ton propre dépôt GitHub.
2. Ouvre ton nouveau dépôt dans ton assistant IA depuis l'environnement que tu utilises. Le framework ne te demande pas de choisir un appareil ou un système ; il s'adapte aux capacités accessibles.
3. Tape `/start`. Si la commande n'est pas reconnue, écris : **« Lis `AGENTS.md`, `COMMENCER-ICI.md` et `.agents/skills/start/SKILL.md`. Guide-moi une étape à la fois. »**
4. La première question distingue **idée neuve**, **code existant**, **application à étudier avec les droits nécessaires** et **« je ne sais pas »**. L'assistant propose ensuite un mode express ou accompagné, explique pourquoi et te laisse confirmer.

Pour un projet local **sans nouveau dépôt GitHub**, tu peux cloner ou télécharger ce modèle, puis demander à l'assistant de créer une copie avec `python3 scripts/nouveau_projet.py /chemin/vers/nouveau-projet`. Utilise l'une de ces deux voies pour commencer ; ne lance pas le script de copie dans un dépôt créé avec **Use this template**. Le script refuse un dossier existant et ne copie ni `.git`, ni mémoire personnelle, ni vrai `.env`.

## Faire un retour

Après un essai, [consulte le guide d'essai](ESSAI-DEBUTANT.md), puis [ouvre un retour d'expérience](https://github.com/Housseinhaj/framework-projets-ia/issues/new?template=retour-experience.yml). Les retours aident à repérer ce qui est clair et ce qui doit être amélioré. N'inclus aucun mot de passe, clé, donnée privée ou renseignement personnel.

## Comment il t'accompagne

Le chemin commun est : **comprendre le besoin → choisir les composants utiles → planifier un petit lot → réaliser → vérifier → clore ou livrer selon le projet**. À chaque étape, l'assistant indique la prochaine action, explique les mots nécessaires et montre une preuve légère. Il peut proposer Skills, agents, MCP ou plugins au moment utile. La personne arbitre les choix de coût, données, sécurité ou comportement ; elle garde la saisie des secrets et les autorisations humaines.

Pour chaque projet neuf, le profil demande le niveau d'accompagnement et rend le budget explicite, y compris « inconnu ». Le registre `projet/COUTS.md` sert à vérifier tarifs, quotas, dépassements et données transmises. Tant que le prix n'est pas vérifié et le choix humain confirmé, l'assistant peut concevoir une option mais ne doit pas activer un service payant.

Le [mode express ou accompagné](MODES.md) adapte la longueur des explications et documents, tout en gardant les contrôles essentiels. [COMMENCER-ICI.md](COMMENCER-ICI.md) détaille la première séance ; [PARCOURS-UNIVERSEL.md](PARCOURS-UNIVERSEL.md) décrit la suite et [TESTER-UN-PROJET.md](TESTER-UN-PROJET.md) explique les vérifications.

| Besoin | À ouvrir au moment utile |
|---|---|
| Interface, design, responsive, boutons et couleurs | `parcours/LANDING-PAGE.md`, Skill `design`, `QUALITE.md` |
| Front-end, back-end, base, hébergement, domaine et DNS | `parcours/SOCLE-TECHNIQUE.md` |
| Sécurité, données et régression | `SECURITE.md`, `TESTER-UN-PROJET.md` |
| Automatisation, MCP, plugins et sous-agents | `integrations/ACTIVATION-PROGRESSIVE.md`, `agents/ROLES.md` |
| Projet existant ou POC/MVP | `parcours/REPRISE-EXISTANT.md`, Skill `init` |

## État des preuves

La structure, les copies de Skills, la création d'un projet et l'analyse Gitleaks de l'historique sont contrôlées automatiquement. Le [test d'acceptation](TEST-ACCEPTATION.md) décrit les preuves locales et les runs CI. Les six contrôles Playwright déjà réussis sur l'exemple fictif utilisaient Chromium, Firefox et WebKit en formats ordinateur et mobile ; leur [run GitHub Actions](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46175826165) est consultable. Un premier blocage de navigateur s'est produit dans un environnement de test local Mac ; les scénarios ont ensuite réussi sur un runner Linux. Cela ne constitue pas un essai physique de tous les appareils. La découverte des Skills et l'expérience réelle d'un débutant dépendent encore de l'assistant utilisé : [l'essai personnel du démarrage](ESSAI-DEBUTANT.md) reste nécessaire avant de déclarer le parcours pleinement validé.

Le parcours ne dépend d'aucun appareil précis. La vérification a réussi sur Linux, Windows et macOS dans [GitHub Actions](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46277097986). L'usage depuis un téléphone ou une tablette dépend des accès que l'assistant fournit dans son application ; les appareils physiques ne sont pas tous certifiés. Le [guide de compatibilité des environnements](COMPATIBILITE-ENVIRONNEMENTS.md) explique comment avancer sans choisir un système et sans présenter comme exécuté un test qui ne l'a pas été.

## Sources et licence

Les références publiques sont dans [SOURCES.md](SOURCES.md). Le [kit public de Brice](https://github.com/BriGadja/noesia-claude-code-kit) a inspiré certaines idées de parcours ; aucun support privé de formation n'est redistribué. Licence [MIT](LICENSE).
