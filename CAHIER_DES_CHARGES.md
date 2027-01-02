# Cahier des charges Nidobyte

Règles communes à toutes les apps Nidobyte, nouvelles ou existantes, chacune dans son dépôt. Toutes sont faites pour être hébergées par leur utilisateur. Une app existante s'aligne à sa prochaine version ; les écarts connus sont dans [hassio-addons](https://github.com/nidobyte-fr/hassio-addons/blob/dev/.github/ecarts.txt). Tout autre écart est justifié dans la documentation de l'app. [nidoreplay](https://github.com/nidobyte-fr/nidoreplay) sert de modèle.

Les serveurs MCP suivent les règles de [mcp-bundles](https://github.com/nidobyte-fr/mcp-bundles/blob/main/GUIDELINES.md). MicroOcpp Simulator, projet tiers repris tel quel, n'est concerné que par les §1, 4 et 9.

## 1. Nommage

| Élément | Règle | Exemple |
|---|---|---|
| Nom affiché | choisi au cas par cas, validé par le mainteneur | NidoReplay |
| Identifiant | minuscules, sans accent ni espace, **définitif** | `nidoreplay` |
| Dépôt de l'app | identifiant | `nidobyte-fr/nidoreplay` |
| Dossier de la fiche | nom sans accent | `NidoReplay/` |
| Image | identifiant | `ghcr.io/nidobyte-fr/nidoreplay` |
| Variables | identifiant en majuscules + `_` | `NIDOREPLAY_PASSWORD` |
| Étiquette de version | `v<version>` | `v0.4.2` |

L'identifiant ne change jamais : Home Assistant y attache l'installation et ses données. Les apps antérieures à ces règles gardent leurs noms.

## 2. Dépôts

L'app d'abord, les emballages autour. La dépendance va dans un seul sens : l'app ne dépend d'aucun de ses emballages.

| Dépôt | Contenu | Construit à partir de |
|---|---|---|
| Un dépôt par app | code, tests, documentation, image Docker, versions | rien d'autre |
| `hassio-addons`, le seul catalogue d'add-ons | une fiche par app, sans code | l'image publiée |
| Un dépôt HACS par intégration ou carte (§6) | intégration ou carte seule | l'API ou les données MQTT de l'app |
| `.github` | ce document, règles de contribution et de sécurité, page de l'organisation | rien |

- Un emballage désigne toujours une version exacte de l'app, jamais une branche.
- Un emballage ne modifie jamais le code de l'app. Ce dont il a besoin est prévu dans l'app, et reste inactif ailleurs.
- Une app encore dans `hassio-addons` rejoint son dépôt, avec son historique, à l'une de ses prochaines versions.

Fichiers obligatoires :

- **Dépôt de l'app** : `README.md`, `DOCS.md`, `CHANGELOG.md`, `LICENSE`, `CLAUDE.md` (renvoi à ce document), `.env.example`, `Dockerfile`, `run.sh`, `docker-compose.yml`, `tests/`, les workflows d'essai et de publication, et `start.py` pour une app Python.
- **Fiche** : `config.yaml`, `README.md`, `DOCS.md`, `CHANGELOG.md`, `icon.png`, `logo.png`, `translations/fr.yaml` et `en.yaml`. Sa documentation décrit ce qui est propre à l'add-on et renvoie à celle de l'app ; son changelog est une copie.

## 3. Versions

- `MAJEUR.MINEUR.CORRECTIF`. Une nouvelle app démarre en `0.1.0`.
- **Le numéro dit l'état.** Une version est bêta si elle est sous `1.0.0` ou finit par `-beta.N` ; sinon, elle est stable. Sous `1.0.0`, pas de suffixe. Exemple : `0.9.4`, `1.0.0`, `1.1.0-beta.1`, `1.1.0-beta.2`, `1.1.0`.
- `1.0.0` demande un usage réel, aucun défaut grave connu et une semaine sans incident.
- Un numéro publié ne baisse jamais et ne ressert jamais, même si sa version a été supprimée.
- La version de référence est celle du code de l'app. Un test échoue si une copie du même dépôt diffère (changelog, cache PWA, Compose). La fiche reprend une version déjà publiée.
- Le numéro monte quand la version est prête à publier. Une version publiée n'est jamais modifiée : on en publie une nouvelle.
- Les changements sont regroupés : pas une version par demande. Le mainteneur décide quand publier ; d'ici là, ils s'accumulent sur la branche de travail, sans changer le numéro.
- Une correction, une retouche ou un petit ajout monte le `CORRECTIF`. Le `MINEUR` est réservé aux ajouts importants, qui changent l'usage de l'app, et, sous `1.0.0`, aux changements incompatibles. Le `MAJEUR` passe à `1.0.0`, puis marque un changement incompatible.
- Passer au `MINEUR` ou au `MAJEUR` suivant demande un accord du mainteneur sur le numéro lui-même, posé comme une question à part. Sans cet accord, la version monte le `CORRECTIF`.
- Les dépendances, images de base comprises, montent sur toutes les versions publiques, stable comme bêta, et sur `dev` :
  - **Faille de gravité élevée ou critique qui touche l'app livrée** : correctif publié tout de suite, partout.
  - **Tout le reste**, failles faibles ou moyennes comprises : une montée groupée par mois.
  - Chaque version concernée prend le numéro suivant : le `CORRECTIF`, ou le `-beta.N` d'une bêta en cours. Pas de numéro de construction.
  - Un outil de fabrication ou de test ne change pas le numéro.
- Chaque version a son entrée dans `CHANGELOG.md`, écrite pour l'utilisateur. Un changement incompatible est annoncé en premier, avec la marche à suivre.

## 4. Branches et publication

`main` rend publiques les versions stables et bêta. Une même app peut y avoir deux versions à la fois, une stable et une bêta plus récente. `dev` sert au développement et aux tests. Tous les dépôts ont ces deux branches, sauf `.github`, dont les changements vont directement sur `main`, par pull request. Dans `mcp-bundles`, `dev` ne publie rien : les versions sortent de `main`.

Ces branches sont protégées par des règles GitHub actives (**Settings > Rules > Rulesets**), sur chaque dépôt :

- `main` et `dev` : suppression et réécriture de l'historique (« force push ») interdites.
- `main` : modification par pull request seulement, sans approbation obligatoire tant qu'il n'y a qu'un mainteneur.

Dans le dépôt de l'app, un nouveau numéro de version sur `dev` déclenche la publication, après tous les essais : image sur GHCR, étiquette et version GitHub en préversion. La fiche n'est mise à jour qu'ensuite ; un contrôle refuse une fiche dont l'image n'existe pas.

| | `dev` | `main` |
|---|---|---|
| Rôle | développement et tests | versions publiques, stables ou bêta |
| Accès | poussée après accord | pull request, jamais en avance sur `dev`, sauf correction ou montée de dépendances (voir plus bas) |
| Version GitHub | préversion | la même, sans la mention « préversion », sauf pour un numéro en `-beta.N` |
| Nom du catalogue (`repository.json`) | « Nidobyte (dev) » | « Nidobyte », vérifié par le garde-fou |
| Image GHCR | `<version>` | aucune nouvelle construction, sauf un numéro propre à `main` |
| Docker Hub | rien | `<version>` et `latest` ou `beta` (§5) |

- Une app passe par trois états :
  - **Expérimentale** : seulement sur `dev`. `stage: experimental` et une ligne dans `.github/dev-only.txt`, qui bloque son arrivée sur `main`.
  - **Bêta** : sur `main` après un usage réel et l'accord du mainteneur, qui retire sa ligne de `dev-only.txt`. `name` et `panel_title` finissent par « (bêta) », `stage: experimental` reste, seul libellé que Home Assistant propose, et le README porte la mention « Bêta ».
  - **Stable** : à partir de `1.0.0`. « (bêta) » et `stage: experimental` sont retirés ; pour les personnes déjà installées, c'est une simple mise à jour.
- **Une bêta plus récente que la stable** a sa propre fiche sur `main`, à côté de la première : dossier `<Dossier>-Beta`, identifiant `<identifiant>_beta`, même image, « (bêta) » dans `name` et `panel_title`, `stage: experimental`.
  - Elle se crée à la première bêta qui suit une stable, et reste ensuite. Sans bêta en cours, elle propose la même version que la stable.
  - Elle n'existe que sur `main` : sur `dev`, la fiche de l'app porte déjà cette version.
  - Ce sont deux installations séparées. Avant sa première fiche bêta, une app sait exporter et importer toutes ses données, et la documentation décrit le passage dans les deux sens. On ne revient à la stable que lorsqu'elle a rattrapé la bêta.
- **Correction ou montée de dépendances quand `dev` contient des nouveautés non validées** :
  - Elle est essayée sur `dev`, puis une pull request à part, partie de `main`, ne reprend que ce changement. Jamais de report automatique.
  - Elle est publiée depuis `main`, avec le `CORRECTIF` suivant. Sous `1.0.0`, `dev` et `main` partagent la même suite : elle prend le premier numéro encore libre, et `dev` continue au-dessus.
  - Une faille urgente suit le même chemin sans attendre, dans l'ordre le plus rapide.
  - Si `dev` ne contient rien d'autre, sa version passe sur `main` comme d'habitude.
- Sur `dev`, chaque app se reconnaît :
  - dans la fiche, `name` et `panel_title` finissent par « (dev) », et `environment` contient `NIDOBYTE_BRANCH: "dev"` ;
  - dans sa page, un repère « DEV » près du nom et dans À propos, affiché si `NIDOBYTE_BRANCH` vaut `dev`. L'image est la même sur les deux branches.
  - Ces repères sont retirés dans la pull request vers `main` ; le garde-fou les refuse.
- Les tests tournent dans le workflow et bloquent la publication.
- Images `amd64` et `aarch64`, construites par GitHub Actions, jamais sur la machine de l'utilisateur, réunies dans un seul paquet GHCR.

## 5. Référencement

| Catalogue | Expérimentale | Bêta | Stable |
|---|---|---|---|
| Boutique Home Assistant | sur `dev` | sur `main` | sur `main` |
| README du dépôt | mention « Expérimental » | mention « Bêta » | oui |
| Dépôt de l'app et ses versions GitHub | oui | oui | oui |
| `docker-compose.yml` | oui | oui | oui |
| Portainer (`portainer/templates.json`) | non | possible, « (bêta) » dans le titre | oui |
| Docker Hub et sa page (`dockerhub/<identifiant>.md`) | non | possible, mention « Bêta » | oui |
| Paquet DSM | non | non | quand il existera |
| Site nidobyte.fr | non | à décider, avec la mention « Bêta » | oui |

Sur Docker Hub, `beta` suit la dernière bêta. `latest` suit la stable, ou la bêta tant que l'app n'a pas de stable.

**Être trouvé.** Une page ou un dépôt que rien ne décrit et vers lequel rien ne mène n'est pas trouvé.

- Chaque dépôt public a une description, un site et des sujets, écrits dans [depots.json](depots.json). On modifie ce fichier, jamais la page du dépôt ; un contrôle hebdomadaire signale tout écart.
- Le README d'une app présente sur nidobyte.fr renvoie à sa page, dès les premières lignes. Une page publique de l'app (version en ligne, démo) y renvoie aussi.
- La description et le titre d'une page disent à quoi sert l'app, avec les mots que son public emploie. Ils ne promettent rien que l'app ne fasse pas.
- Ces textes ne changent que si l'app change, ou si les statistiques de recherche montrent qu'ils sont mal compris.
- Les titres et les adresses du site suivent les règles du dépôt du site, vérifiées à chaque pull request.

Première publication sous GHCR : passer le paquet en **public**, sinon l'installation est refusée (erreur 401). Quand une app change de dépôt, donner au nouveau l'accès en écriture à son paquet (**Package settings > Manage Actions access**).

## 6. Trois installations, un seul code

Chaque app s'installe de trois façons, avec les mêmes fonctions et les mêmes données.

| | Add-on Home Assistant | Docker | Serveur de l'utilisateur |
|---|---|---|---|
| Livré comme | fiche de `hassio-addons` | image et `docker-compose.yml` | version GitHub du dépôt, telle quelle |
| Installation | boutique | `docker compose up -d` | par l'administrateur, sur son infrastructure |
| Réglages | options de l'add-on | variables d'environnement | les mêmes variables, ou un fichier `.env` |
| Données | `/data` | volume sur `/data` | dossier au choix, `data` par défaut |
| Page web | ingress, ou port avec mot de passe | port mappé, mot de passe obligatoire | port local, mot de passe obligatoire |
| MQTT | broker du Supervisor | broker à indiquer, sinon désactivé | broker à indiquer, sinon désactivé |
| Fonctions propres à Home Assistant | disponibles | masquées dans l'interface | masquées dans l'interface |

L'add-on et Docker utilisent la même image. L'app est dans Home Assistant si `SUPERVISOR_TOKEN` existe.

- Dans Home Assistant, une requête d'ingress (venant de `172.30.32.2`) ne demande pas de mot de passe : l'utilisateur est déjà identifié. Toute autre adresse passe par le mot de passe.
- Ailleurs, l'adresse d'ingress n'est jamais considérée comme sûre.
- Les liens de la page sont relatifs, pour fonctionner derrière ingress et derrière un proxy, sous-dossier compris.
- L'app fonctionne sans MQTT et sans Home Assistant.

**Serveur de l'utilisateur.** Aucun système n'est visé, et ce qui en dépend n'est pas fourni : service, utilisateur, proxy HTTPS. Ce qui est commun à tous est automatisé.

- `python start.py` installe les dépendances dans le dossier de l'app, lit `.env` et démarre. Une app dans un autre langage suit le même principe avec ses propres outils.
- La documentation donne la version minimale du langage, les outils externes nécessaires, la commande de démarrage et le module à lancer avec un autre serveur.
- L'app n'écrit que dans son dossier, dans celui des données et dans ceux que l'utilisateur lui donne.

**Intégrations et cartes HACS.** Seulement si l'app a besoin de plus que MQTT.

- HACS ne gère qu'une intégration ou une carte par dépôt : chacune a le sien, nommé `<App>-HACS`. Les dépôts plus anciens gardent leur nom.
- Le dépôt contient `hacs.json`, une icône, un README et des versions GitHub ; ses contrôles HACS et Home Assistant (`hassfest`, pour une intégration) passent.
- Le README de l'app et celui de `hassio-addons` y renvoient.

## 7. Ports

- La page écoute sur `8099` dans le conteneur. Sur le serveur de l'utilisateur, elle écoute par défaut sur `127.0.0.1`, au port d'hôte du tableau ci-dessous ; l'adresse et le port se règlent.
- Dans Home Assistant, ce port est déclaré mais fermé par défaut (`8099/tcp: null`) ; l'utilisateur peut l'ouvrir dans la configuration réseau de l'add-on.
- Le mot de passe de cet accès est l'option `admin_password`. Port ouvert sans mot de passe : l'accès direct est refusé avec un message qui dit quoi faire, ingress continue de fonctionner.
- Un port n'est ouvert par défaut que pour ce qui ne peut pas passer par ingress (borne, client MCP, invités).
- Chaque port est décrit dans `ports_description`.
- En Docker et sur un serveur, chaque app a son port par défaut, modifiable par l'utilisateur :

| App | Page (hôte) | Autre port |
|---|---|---|
| MCP Gateway | 8099 | 8780 (MCP) |
| OCPP Server | 8000 | le même (bornes) |
| NidoJob | 8101 | |
| NidoReplay | 8102 | |
| NidoParty | 8103 | 8098 (invités) |
| Prochaine app | 8104 | |

## 8. Secrets et sécurité

- Pas de mot de passe par défaut : absent, l'app refuse l'accès et dit quoi faire.
- Un secret est déclaré `password` dans le schéma ; il n'apparaît ni dans les journaux, ni dans l'interface, ni dans une réponse d'API.
- Accès par mot de passe : 10 échecs en 5 minutes bloquent la connexion, comparaison en temps constant, requêtes venues d'un autre site refusées.
- Signalement privé des failles activé sur chaque dépôt (**Settings > Advanced Security**).
- Aucun secret dans le dépôt ; ceux des workflows sont dans les secrets GitHub, limités à la tâche.
- `hassio_api`, `homeassistant_api` et `map` seulement si une fonction en a besoin.
- La documentation prévient qu'un accès depuis Internet passe par un proxy HTTPS.
- Tout téléchargement d'une adresse fournie par l'utilisateur refuse par défaut les adresses du réseau local.

## 9. Données

- Tout ce qui doit survivre est dans un seul dossier, séparé du code (§6). Il passe d'une installation à l'autre.
- Une mise à jour migre les données seule, sans perte ; la migration est testée.
- Une suppression de données demande une confirmation.
- La documentation dit quoi sauvegarder.

## 10. Interface

- En-tête : nom de l'app, **version**, bouton **jour/nuit**, bouton de **langue** français/anglais, **lien GitHub**, bouton **(i) À propos**.
- À propos : version, auteur (© Nidobyte), licence, code source, bibliothèques utilisées avec leur licence. Le copyright et la licence sont rappelés en bas de page.
- Toute l'interface existe dans les deux langues, messages d'erreur compris.
- Langue et thème de l'appareil par défaut ; le choix fait avec les boutons est mémorisé.
- Utilisable sur téléphone et dans le panneau latéral de Home Assistant.
- Sur téléphone, les onglets sont fixés en bas de l'écran, en icônes, avec ou sans libellé court dessous. Sans libellé, le nom de l'onglet reste donné aux lecteurs d'écran. Ils restent en haut sur un écran large.
- Libellés clairs, états vides expliqués, erreurs qui disent quoi faire.
- L'interface ne parle que de ce que l'app fait elle-même.
- L'interface (scripts, styles, polices, icônes) est servie par l'app, sans appel à un service externe. Les images de contenu venant d'une source que l'app consulte peuvent être chargées par le navigateur, si la page reste utilisable sans elles.
- Favicon : l'icône de l'app, servie par l'app.
- Installable sur un téléphone (PWA) quand la page est accessible directement : manifeste, icônes de 192 et 512 px dont une adaptable (`maskable`), couleur de la barre assortie au thème. Le manifeste et les icônes sont servis sans connexion.
- Dans les pages de l'app, le type de champ suit la valeur attendue : champ numérique pour un nombre, liste déroulante, cases ou boutons pour un choix parmi des valeurs connues, champ de date ou d'heure pour une date ou une heure, texte libre seulement quand la réponse est ouverte. Sur téléphone, le clavier adapté s'ouvre. Un nombre indique son unité et, si possible, ses limites, que le serveur vérifie aussi. Même principe pour les options de l'add-on.
- Accessibilité de base : contrastes, clavier, libellés des champs.

## 11. Textes, code et qualité

- Documentation et changelog en français, sans tiret cadratin. Une phrase en anglais dans le README et sur Docker Hub.
- Aucune référence à une installation personnelle, à une personne ou à une conversation.
- `DOCS.md` commence par **Installer** (les trois façons), **Mettre à jour** et **Sauvegarder**.
- README et notes courts, sans information périmée. Licence MIT ; projets repris cités avec leur licence.
- Dépendances à version fixée, images de base comprises, suivies par Dependabot : une pull request groupée par mois vers `dev`. Ses alertes et ses correctifs de sécurité sont actifs sur chaque dépôt (**Settings > Advanced Security**) ; ces correctifs arrivent à part, sur la branche par défaut. Une pull request de sécurité de Dependabot sert d'alerte, elle n'est jamais fusionnée seule. La gravité décide du délai (§3) :
  - **élevée ou critique, et l'app livrée est touchée** : tout de suite, sur `dev` et `main`, dans l'ordre le plus rapide (§4) ;
  - **tout le reste** : avec la montée groupée du mois, sur `dev` et `main` aussi.
- Une image repose sur un système encore suivi par son éditeur.
- Avant toute poussée : syntaxe et tests complets. Avant toute publication, GitHub installe et démarre les trois formes ; celle du serveur est essayée sous Linux et Windows. Elle l'est aussi sous macOS, sans que la publication attende le résultat : les machines macOS de GitHub manquent souvent. Un échec sous macOS est corrigé dans la version suivante.
- Journaux sur la sortie standard, niveau réglable (`log_level`), version affichée au démarrage.
- `HEALTHCHECK` dans l'image.

## 12. Liste de contrôle d'une nouvelle app

- [ ] Nom et identifiant validés par le mainteneur
- [ ] Dépôt de l'app créé, fichiers du §2, version `0.1.0`
- [ ] Dépôt ajouté à `depots.json` (§5)
- [ ] Branches protégées (§4) et signalement privé des failles activé (§8)
- [ ] Fiche dans `hassio-addons`, `stage: experimental`, ligne dans `dev-only.txt`
- [ ] Trois installations essayées : add-on (ingress, puis port et mot de passe), Docker, serveur
- [ ] Port d'hôte réservé dans la table du §7
- [ ] En-tête conforme au §10
- [ ] Workflows du modèle : essais des trois formes, publication depuis `dev`
- [ ] Paquet GHCR public, installation essayée
- [ ] Passage en bêta sur `main` : accord du mainteneur, usage réel, ligne retirée de `dev-only.txt`, « (bêta) » dans le nom et « Bêta » dans le README
- [ ] Passage en stable, `1.0.0` : une semaine sans incident, « (bêta) » et `stage: experimental` retirés, Portainer, Docker Hub et site
