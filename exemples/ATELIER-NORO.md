# Fil rouge vérifiable : Atelier Noro

> **Exemple fictif uniquement.** N’y saisis aucune donnée réelle. Ce guide ne certifie ni sécurité, ni conformité, ni prix d’un fournisseur. Une prévisualisation externe reste à décider et à tester.

À chaque étape, l’assistant montre le dossier ou fichier, l’action, le résultat attendu, le contrôle et le recours en cas d’échec. Il attend l’accord avant de passer à la phase suivante.

## A. Page vitrine seule

- **Où :** `index.html` du projet.
- **Action :** créer une page responsive de présentation de l’atelier, avec horaires fictifs et bouton de contact, sans formulaire.
- **Attendu :** prévisualisation locale visible, adaptée aux tailles mobile, tablette et ordinateur; bouton utilisable au clavier.
- **Contrôle :** Playwright Chromium, Firefox et WebKit; noter versions, tailles et résultats, vérifier liens et erreurs console.
- **Recours :** corriger le premier défaut puis rejouer. Ne pas ajouter une base de données pour réparer une page statique.

## B. Formulaire, serveur et base fictive

- **Où :** formulaire dans la page, validation côté serveur, base SQLite locale ignorée par Git.
- **Action :** ajouter un formulaire de rendez-vous avec les seules données fictives nécessaires.
- **Attendu :** envoi valide enregistré et confirmé; entrée invalide refusée par le serveur même si la validation du navigateur est contournée.
- **Contrôle :** envoyer un cas valide et invalide, vérifier réponses HTTP et base; une visite publique ne peut pas lister les rendez-vous. La lecture opérateur exige une session et un rôle vérifiés côté serveur; sans session, réponse refusée.
- **Sécurité :** secrets uniquement côté serveur, jamais dans le JavaScript public. Ajouter limites de taille et de fréquence; éviter les données personnelles dans les journaux.
- **Recours :** désactiver l’écriture et revenir à une démonstration sans stockage; ne jamais contourner le refus serveur.

## C. Persistance, copie et restauration

- **Où :** base de test et répertoire distinct de restauration.
- **Action :** redémarrer le serveur et vérifier que l’enregistrement fictif persiste. Copier base et pièces jointes nécessaires; noter date, taille et empreinte.
- **Attendu :** restaurer la copie dans un nouvel emplacement sans toucher à la base source.
- **Contrôle :** comparer le contenu attendu et rejouer le parcours principal sur la copie restaurée. Consigner résultat, version de schéma et date.
- **Recours :** garder la source intacte, isoler la restauration ratée et diagnostiquer. Une sauvegarde n’est pas déclarée fiable avant un test de restauration réussi.

## D. Prévisualisation et publication éventuelles

Avant de connecter un hébergeur, documenter dans `projet/COUTS.md` le propriétaire, les prix officiels datés, quotas, dépassements, renouvellement de domaine, conditions d’usage professionnel, sauvegardes, région et données transmises. Si ces éléments ne sont pas vérifiés ou si le coût n’est pas accepté, ne pas acheter ni activer le service.

Après décision et autorisation, faire une prévisualisation avec données fictives sur l’adresse fournie par l’hébergeur. La vérifier dans une session visiteur : accès public prévu, route opérateur refusée, données invalides refusées, cas valide accepté, persistance après redéploiement. Préparer sauvegarde, migrations et retour à la version antérieure avant d’essayer. Une prévisualisation privée n’est pas un site public.

Le domaine est facultatif. Avant toute modification DNS, relever les enregistrements existants et préserver MX, SPF, DKIM et DMARC du courrier. Vérifier résolution DNS publique et certificat HTTPS public; un test local ne le prouve pas. HTTP utilise généralement le port 80 et HTTPS le 443. Si l’hébergeur gère le proxy inverse, ne pas en installer un autre. Dans un montage contrôlé, le flux est navigateur → proxy inverse → serveur → base; seuls les ports nécessaires sont publics, les ports internes restent privés, et le chiffrement entre proxy et origine dépend du montage.

Cloudflare peut fournir DNS/proxy et certains hébergements; Vercel héberge des frontends et fonctions; Supabase fournit PostgreSQL et services associés; OVHcloud peut fournir domaine, DNS ou hébergement. Ces rôles ne sont pas interchangeables. Ce ne sont pas des recommandations de prix : consulter et dater leurs pages officielles avant de choisir. Aucun achat ni déploiement n’est effectué par cet exemple.

## Fiche de preuves à remplir

Pile et versions : ____ ; source et date des prix : ____ ; données fictives utilisées : ____ ; validation invalide côté serveur : ____ ; accès opérateur sans session refusé : ____ ; persistance après redémarrage/redéploiement : ____ ; sauvegarde indépendante : ____ ; restauration séparée et contrôle d’intégrité : ____ ; URL de prévisualisation et contrôle visiteur : ____ ; retour arrière : ____ ; DNS/HTTPS public vérifié ou non applicable : ____ ; accord humain requis : ____.
