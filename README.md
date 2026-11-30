# Framework Projets IA

Un guide en français pour créer ou reprendre un site, une application privée ou professionnelle, un tableau de bord ou une automatisation avec un assistant IA. Il fournit une méthode et des Skills ; il ne crée pas une application à lui seul.

Créé par **Moussa EL HAGE** — concepteur de solutions numériques avec l’IA.

## Commencer

Tu n'as pas besoin de savoir programmer. **Un ordinateur est recommandé** pour créer ton projet.

### 1. Crée ta copie

[**Créer ma copie du framework sur GitHub**](https://github.com/Housseinhaj/framework-projets-ia/generate)

Connecte-toi à GitHub, choisis un nom pour ton dépôt, puis clique **Create repository**. C'est ta copie personnelle ; tu ne modifies pas le modèle original. Pas encore de compte ? [Crée un compte GitHub gratuit](https://github.com/signup), puis reviens au lien ci-dessus.

### 2. Ouvre « Commencer ici » dans ta copie

Après la création, GitHub ouvre ton nouveau dépôt. Clique sur **COMMENCER-ICI.md** dans la liste des fichiers : le guide t'indique comment ouvrir ta copie dans un outil de création avec IA.

Un **outil de création avec IA** est une application qui peut lire les fichiers du projet et t'aider à les créer ou modifier. Exemples : **Claude Code, Codex, OpenCode et OpenChamber**. Utilise celui auquel tu as accès.

### 3. Lance le démarrage guidé

Quand ta copie est ouverte dans cet outil, tape `/start`. Si cette commande n'existe pas, demande : **« Lis `AGENTS.md`, `COMMENCER-ICI.md` et `.agents/skills/start/SKILL.md`. Je débute : guide-moi une étape à la fois. »** L'outil t'aide à choisir entre une idée neuve, un projet existant ou « je ne sais pas ».

**Sans compte GitHub :** demande à ton outil de création avec IA : « Aide-moi à récupérer les fichiers du framework et à les ouvrir ici, étape par étape. » Cette solution dépend des fonctions de l'outil utilisé.

Pour un projet local avancé, tu peux aussi télécharger ce modèle puis créer une copie avec `python3 scripts/nouveau_projet.py /chemin/vers/nouveau-projet`. Cette méthode nécessite un ordinateur et un terminal ; elle n'est pas nécessaire pour le démarrage conseillé ci-dessus.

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
