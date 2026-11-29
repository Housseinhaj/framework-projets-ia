# Framework Projets IA

Un guide en français pour créer ou reprendre un site, une application privée ou professionnelle, un tableau de bord ou une automatisation avec un assistant IA. Il fournit une méthode et des Skills ; il ne crée pas une application à lui seul.

Créé par **Moussa EL HAGE** — concepteur de solutions numériques avec l’IA.

## Commencer

Tu n'as pas besoin de savoir programmer pour découvrir le framework. Pour créer une application, **un ordinateur est recommandé** : un téléphone ou une tablette permettent de lire et préparer l'idée, mais certaines manipulations et installations y sont difficiles.

**Le chemin conseillé : avoir un compte GitHub, puis créer ta copie du framework.** GitHub est un site qui héberge des dossiers de projet. Un compte gratuit suffit pour créer ton dépôt personnel. Si tu n'en as pas, [crée ton compte GitHub](https://github.com/signup) ; suis les étapes affichées par GitHub et confirme ton adresse e-mail. Ensuite, sur cette page, clique **Use this template** (« Utiliser ce modèle »), puis **Create a new repository** (« Créer un dépôt »). Cela crée ta copie indépendante : tes changements ne modifient pas le framework d'origine.

Tu peux aussi commencer **sans compte GitHub** : demande à ton assistant de t'aider à télécharger le framework ou à utiliser les fichiers disponibles dans ton environnement. Cette voie dépend des capacités de l'assistant ; pour travailler sur les fichiers et créer une application, il faudra les ouvrir dans un environnement compatible. Si tu ne sais pas comment faire, dis-le à l'assistant : il te guidera au moment utile.

Une fois ta copie ouverte dans l'assistant, tape `/start`. Si la commande n'est pas reconnue, écris : **« Lis `AGENTS.md`, `COMMENCER-ICI.md` et `.agents/skills/start/SKILL.md`. Guide-moi une étape à la fois. »**

Le démarrage distingue **idée neuve**, **projet existant**, **application à étudier avec les droits nécessaires** et **« je ne sais pas »**. L'assistant propose ensuite un mode express ou accompagné et te laisse confirmer.

Pour un projet local **sans nouveau dépôt GitHub**, tu peux télécharger ce modèle, puis demander à l'assistant de créer une copie avec `python3 scripts/nouveau_projet.py /chemin/vers/nouveau-projet`. « Cloner » signifie récupérer les fichiers et leur historique Git. Utilise une seule voie pour commencer ; ne lance pas le script de copie dans un dépôt créé avec **Use this template**. Le script refuse un dossier existant et ne copie ni `.git`, ni mémoire personnelle, ni vrai `.env`.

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
