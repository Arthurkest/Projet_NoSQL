// Une base par service

db.getSiblingDB("evenements_db").evenements.insertMany([
  {"_id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris"},
  {"_id": "evt2", "nom": "Jazz au Sunset", "date": "2027-03-12", "ville": "Paris"},
  {"_id": "evt3", "nom": "Les Nuits Sonores", "date": "2027-05-06", "ville": "Lyon"}
]);

db.getSiblingDB("social_db").utilisateurs.insertMany([
  {"_id": "u1", "pseudo": "Léa", "amis": ["u2", "u3"], "participations": ["evt1", "evt2"]},
  {"_id": "u2", "pseudo": "Tom", "amis": ["u1"], "participations": ["evt1"]},
  {"_id": "u3", "pseudo": "Sarah", "amis": ["u1"], "participations": ["evt1", "evt3"]}
]);

db.getSiblingDB("social_db").evenements.insertMany([
  {"_id": "evt1", "nom": "Phoenix", "date": "2027-08-28"},
  {"_id": "evt2", "nom": "Jazz au Sunset", "date": "2027-03-12"},
  {"_id": "evt3", "nom": "Les Nuits Sonores", "date": "2027-05-06"}
]);

db.getSiblingDB("calendrier_db").calendriers.insertMany([
  {"_id": "u1", "pseudo": "Léa", "amis": [{"id": "u2", "pseudo": "Tom"}, {"id": "u3", "pseudo": "Sarah"}], "evenements": [{"id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris", "amis": ["Tom", "Sarah"]}, {"id": "evt2", "nom": "Jazz au Sunset", "date": "2027-03-12", "ville": "Paris", "amis": []}]},
  {"_id": "u2", "pseudo": "Tom", "amis": [{"id": "u1", "pseudo": "Léa"}], "evenements": [{"id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris", "amis": ["Léa"]}]},
  {"_id": "u3", "pseudo": "Sarah", "amis": [{"id": "u1", "pseudo": "Léa"}], "evenements": [{"id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris", "amis": ["Léa"]}, {"id": "evt3", "nom": "Les Nuits Sonores", "date": "2027-05-06", "ville": "Lyon", "amis": []}]}
]);
