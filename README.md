# OnY Va 🎸

OnY Va permet de découvrir des concerts, d’indiquer qu’on y va et de voir quels amis y vont.

**Équipe** : Arthur, Martin, Baptiste (projet NoSQL, EFREI)

## Installation

### Prérequis

- [Docker Desktop](https://www.docker.com/products/docker-desktop/), **ouvert** (« Engine running »)
- [Git](https://git-scm.com/downloads)

Python, MongoDB et Redis n’ont **pas** besoin d’être installés : tout tourne dans Docker.

### Lancement

```bash
git clone https://github.com/Arthurkest/Projet_NoSQL.git
cd Projet_NoSQL
docker compose up -d --build
docker compose ps -a
```

Le premier lancement télécharge les images et prend quelques minutes. Tous les conteneurs doivent être `Up`, sauf `redis-init` en `Exited (0)` : il charge les données de départ puis s’arrête.

### Adresses

| Page | Adresse |
|---|---|
| **Interface utilisateur** | http://localhost:8000 |
| Service Événements | http://localhost:5001 |
| Service Social | http://localhost:5002 |
| Service Calendrier | http://localhost:5003 |

MongoDB est sur le port `27017` et Redis sur le port `6380` (pour éviter un conflit avec un Redis déjà installé). Il n’y a pas de mot de passe : les ports ne sont ouverts que sur votre machine.

### Arrêter ou réinitialiser

```bash
docker compose stop        # arrête, en gardant les données
docker compose start       # redémarre
docker compose down -v     # supprime tout et repart des données de départ
```

## Architecture

| Service | Rôle | Base MongoDB | Commandes |
|---|---|---|---|
| **Evenements** | gère les concerts | `evenements_db` | `CreerEvenement`, `ReprogrammerEvenement` |
| **Social** | gère les utilisateurs, amis et participations | `social_db` | `CreerUtilisateur`, `AjouterAmi`, `Participer` |
| **Calendrier** | projection : mes concerts et les amis présents | `calendrier_db` | aucune |

Chaque service a sa propre base et ne lit jamais celle d’un autre. Ils communiquent par événements, via Redis Streams.

```
Evenements ──flux:evenements──► Social
Evenements ──flux:evenements──► Calendrier
Social     ──flux:social──────► Calendrier
```

L’interface (port 8000) n’est pas un service métier et n’a pas de base. Elle lit les copies dans Redis et envoie les commandes au service Social.

### Commandes (exemples)

```json
{ "commande": "CreerEvenement", "donnees": { "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris" } }
{ "commande": "ReprogrammerEvenement", "donnees": { "id": "evt1", "date": "2027-09-05" } }
{ "commande": "CreerUtilisateur", "donnees": { "pseudo": "Léa" } }
{ "commande": "AjouterAmi", "donnees": { "u": "u1", "a": "u2" } }
{ "commande": "Participer", "donnees": { "u": "u1", "ev": "evt1" } }
```

Dans l’application, les commandes sont envoyées par les formulaires web.

### Agrégats

```json
{ "_id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris" }
```

```json
{ "_id": "u1", "pseudo": "Léa", "amis": ["u2", "u3"], "participations": ["evt1", "evt2"] }
```

```json
{
  "_id": "u1",
  "pseudo": "Léa",
  "amis": [{ "id": "u2", "pseudo": "Tom" }],
  "evenements": [
    { "id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris", "amis": ["Tom"] }
  ]
}
```

### Événements

| Événement | De → vers | Données | Effet |
|---|---|---|---|
| `EvenementCree` | Evenements → Social, Calendrier | id, nom, date, ville | crée le réplica |
| `EvenementReprogramme` | Evenements → Social, Calendrier | id, date | met à jour le réplica |
| `UtilisateurCree` | Social → Calendrier | id, pseudo | crée le réplica |
| `AmiAjoute` | Social → Calendrier | userId, amiId | met à jour les amis |
| `ParticipationAjoutee` | Social → Calendrier | userId, evenementId | met à jour les participations |

### Réplicas et projection

- **Social** garde un réplica des concerts (`id`, `nom`, `date`).
- **Calendrier** garde des réplicas des concerts et des utilisateurs, puis les transforme en un calendrier prêt à lire par utilisateur.

À son démarrage, un service relit tout l’historique des événements : il rattrape ainsi ce qu’il a manqué pendant un arrêt.

### Redis

| Clé | Contenu |
|---|---|
| `evenement:<id>` | agrégat concert |
| `utilisateur:<id>` | agrégat utilisateur |
| `calendrier:<id>` | agrégat calendrier |
| `flux:evenements` | événements du service Evenements |
| `flux:social` | événements du service Social |

## Consulter les données

```bash
docker compose exec mongo mongosh calendrier_db --eval "db.calendriers.findOne({_id:'u1'})"
docker compose exec redis redis-cli --raw GET calendrier:u1
docker compose exec redis redis-cli --raw XRANGE flux:social - +
```

## Démonstration de l’autonomie

1. Arrêter le service Événements : `docker compose stop evenements`
2. Sur http://localhost:8000, les concerts restent visibles et « J’y vais » fonctionne.
3. Le redémarrer : `docker compose start evenements`

Pour montrer le rattrapage : arrêter `calendrier`, ajouter une participation sur le port 5002, puis redémarrer `calendrier`. Son calendrier est mis à jour.

## Fichiers

| Fichier | Rôle |
|---|---|
| `docker-compose.yml` | MongoDB, Redis et chargement des données |
| `docker-compose.override.yml` | services et interface (pris en compte automatiquement) |
| `init-mongo.js`, `init-redis.redis` | données de départ |
| `app/evenements.py`, `social.py`, `calendrier.py` | les trois services |
| `app/web.py` | interface utilisateur |
| `app/commun.py` | connexions, copie dans Redis, lecture des événements |

## En cas de problème

- **`port is already allocated` ou `ports are not available`** : un autre programme utilise le port. Changer le **premier** numéro dans le fichier compose concerné.
- **Une page ne s’affiche pas** : `docker compose logs --tail 30`

## Limites et évolutions

- Pas d’authentification ni de gestion avancée des erreurs : c’est une démonstration.
- L’enregistrement en base et la publication de l’événement ne sont pas atomiques.
- Évolutions possibles : publications et photos, avis, artistes suivis, annulation d’un concert ou d’une participation.
