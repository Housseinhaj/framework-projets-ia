# Framework Projets IA

Un guide en français pour créer ou reprendre un site, une application privée ou professionnelle, un tableau de bord ou une automatisation avec un assistant IA. Il fournit une méthode et des Skills ; il ne crée pas une application à lui seul.

Créé par **Moussa El Hage** - concepteur de solutions numériques avec l’IA.

## Commencer

Tu n’as pas besoin de savoir programmer. **Un ordinateur est recommandé** pour ouvrir les fichiers et créer une application.

### Commence en 3 étapes

Tu n’as pas besoin de compte GitHub ni de terminal pour essayer le framework. Il te faut une application d’assistant IA qui peut ouvrir un dossier sur ton appareil.

1. **Récupère les fichiers.** Sans compte GitHub, [télécharge le ZIP](https://github.com/Housseinhaj/framework-projets-ia/archive/refs/heads/main.zip). Avec un compte, tu peux [créer ta copie GitHub](https://github.com/Housseinhaj/framework-projets-ia/generate) - connecte-toi, donne un nom au dépôt et clique **Create repository**. La copie en ligne ne s’ouvre pas automatiquement dans l’assistant.
2. **Ouvre le dossier dans l’assistant IA.** Après téléchargement, ouvre le ZIP pour obtenir le dossier. Dans l’application IA, choisis **Ouvrir un dossier / Ouvrir un projet** et sélectionne ce dossier. Si tu as créé une copie GitHub, tu peux aussi demander à un assistant qui a accès à ton ordinateur de récupérer le dépôt public et de créer le dossier pour toi, ou connecter GitHub dans un assistant qui propose cette option et sélectionner ta copie. Le guide [Commencer ici](COMMENCER-ICI.md) donne les phrases à utiliser.
3. **Dans la conversation de l’assistant**, colle :

   > Lis `AGENTS.md` et `.agents/skills/start/SKILL.md`. Dis-moi si tu vois ces fichiers. Puis guide-moi une étape à la fois. Je débute. Propose un petit plan avant toute modification.

Si l’assistant ne voit pas le dossier, demande-lui de t’aider à l’ouvrir depuis l’application. Il ne peut lire ni modifier un dossier qui ne lui est pas ouvert ou auquel tu ne lui as pas donné accès. Le framework est gratuit ; vérifie le prix de l’assistant avant de poursuivre.

**Premier mini-plan attendu - Atelier Lune :** comprendre le besoin, proposer une petite page d’accueil, vérifier le plan avec toi. Pour cet essai, aucun achat, aucune connexion de compte et aucune publication.

La copie de départ contient déjà les consignes et le Skill `start` : tu n’as pas à installer de Skill séparément. Les raccourcis changent selon l’application ; la phrase ci-dessus fonctionne comme demande en langage courant. Pour le [mode express](MODES.md), indique-le à l’assistant après le démarrage. Pour reprendre un projet déjà outillé, suis le cadre court plus bas dans [Commencer ici](COMMENCER-ICI.md). Le script `scripts/nouveau_projet.py` est une option avancée qui nécessite un terminal.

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
