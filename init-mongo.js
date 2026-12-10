// Une base par service

db.getSiblingDB("evenements_db").evenements.insertMany([
  {"_id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris"},
  {"_id": "evt2", "nom": "Jazz au Sunset", "date": "2027-03-12", "ville": "Paris"},
  {"_id": "evt3", "nom": "Les Nuits Sonores", "date": "2027-05-06", "ville": "Lyon"},
  {"_id": "evt4", "nom": "Soirée Électro des Docks", "date": "2027-01-16", "ville": "Marseille"},
  {"_id": "evt5", "nom": "Rock sur la Garonne", "date": "2027-02-20", "ville": "Toulouse"},
  {"_id": "evt6", "nom": "Nuit du Rap", "date": "2027-03-27", "ville": "Lille"},
  {"_id": "evt7", "nom": "Printemps Pop", "date": "2027-04-10", "ville": "Nantes"},
  {"_id": "evt8", "nom": "Festival des Deux Rives", "date": "2027-06-19", "ville": "Bordeaux"},
  {"_id": "evt9", "nom": "Classique sous les étoiles", "date": "2027-07-03", "ville": "Paris"},
  {"_id": "evt10", "nom": "Reggae Plage", "date": "2027-07-17", "ville": "Nice"},
  {"_id": "evt11", "nom": "Metal Fest", "date": "2027-08-07", "ville": "Rennes"},
  {"_id": "evt12", "nom": "Folk en forêt", "date": "2027-09-11", "ville": "Strasbourg"}
]);

db.getSiblingDB("social_db").utilisateurs.insertMany([
  {"_id": "u1", "pseudo": "Léa", "amis": ["u2", "u3", "u5", "u9"], "participations": ["evt1", "evt2", "evt7", "evt8"]},
  {"_id": "u2", "pseudo": "Tom", "amis": ["u1", "u4", "u6"], "participations": ["evt1", "evt4", "evt6"]},
  {"_id": "u3", "pseudo": "Sarah", "amis": ["u1", "u5", "u7"], "participations": ["evt1", "evt3", "evt8", "evt9"]},
  {"_id": "u4", "pseudo": "Hugo", "amis": ["u2", "u6", "u8"], "participations": ["evt4", "evt6", "evt11"]},
  {"_id": "u5", "pseudo": "Emma", "amis": ["u1", "u3", "u7"], "participations": ["evt1", "evt7", "evt9"]},
  {"_id": "u6", "pseudo": "Lucas", "amis": ["u2", "u4", "u10"], "participations": ["evt5", "evt6", "evt10"]},
  {"_id": "u7", "pseudo": "Chloé", "amis": ["u5", "u9", "u3"], "participations": ["evt3", "evt7", "evt12"]},
  {"_id": "u8", "pseudo": "Nathan", "amis": ["u4", "u10"], "participations": ["evt5", "evt10", "evt11"]},
  {"_id": "u9", "pseudo": "Inès", "amis": ["u1", "u7"], "participations": ["evt2", "evt8", "evt9"]},
  {"_id": "u10", "pseudo": "Yanis", "amis": ["u6", "u8"], "participations": ["evt4", "evt10", "evt11", "evt12"]}
]);

db.getSiblingDB("social_db").evenements.insertMany([
  {"_id": "evt1", "nom": "Phoenix", "date": "2027-08-28"},
  {"_id": "evt2", "nom": "Jazz au Sunset", "date": "2027-03-12"},
  {"_id": "evt3", "nom": "Les Nuits Sonores", "date": "2027-05-06"},
  {"_id": "evt4", "nom": "Soirée Électro des Docks", "date": "2027-01-16"},
  {"_id": "evt5", "nom": "Rock sur la Garonne", "date": "2027-02-20"},
  {"_id": "evt6", "nom": "Nuit du Rap", "date": "2027-03-27"},
  {"_id": "evt7", "nom": "Printemps Pop", "date": "2027-04-10"},
  {"_id": "evt8", "nom": "Festival des Deux Rives", "date": "2027-06-19"},
  {"_id": "evt9", "nom": "Classique sous les étoiles", "date": "2027-07-03"},
  {"_id": "evt10", "nom": "Reggae Plage", "date": "2027-07-17"},
  {"_id": "evt11", "nom": "Metal Fest", "date": "2027-08-07"},
  {"_id": "evt12", "nom": "Folk en forêt", "date": "2027-09-11"}
]);

db.getSiblingDB("calendrier_db").calendriers.insertMany([
  {"_id": "u1", "pseudo": "Léa", "amis": [{"id": "u2", "pseudo": "Tom"}, {"id": "u3", "pseudo": "Sarah"}, {"id": "u5", "pseudo": "Emma"}, {"id": "u9", "pseudo": "Inès"}], "evenements": [{"id": "evt2", "nom": "Jazz au Sunset", "date": "2027-03-12", "ville": "Paris", "amis": ["Inès"]}, {"id": "evt7", "nom": "Printemps Pop", "date": "2027-04-10", "ville": "Nantes", "amis": ["Emma"]}, {"id": "evt8", "nom": "Festival des Deux Rives", "date": "2027-06-19", "ville": "Bordeaux", "amis": ["Sarah", "Inès"]}, {"id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris", "amis": ["Tom", "Sarah", "Emma"]}]},
  {"_id": "u2", "pseudo": "Tom", "amis": [{"id": "u1", "pseudo": "Léa"}, {"id": "u4", "pseudo": "Hugo"}, {"id": "u6", "pseudo": "Lucas"}], "evenements": [{"id": "evt4", "nom": "Soirée Électro des Docks", "date": "2027-01-16", "ville": "Marseille", "amis": ["Hugo"]}, {"id": "evt6", "nom": "Nuit du Rap", "date": "2027-03-27", "ville": "Lille", "amis": ["Hugo", "Lucas"]}, {"id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris", "amis": ["Léa"]}]},
  {"_id": "u3", "pseudo": "Sarah", "amis": [{"id": "u1", "pseudo": "Léa"}, {"id": "u5", "pseudo": "Emma"}, {"id": "u7", "pseudo": "Chloé"}], "evenements": [{"id": "evt3", "nom": "Les Nuits Sonores", "date": "2027-05-06", "ville": "Lyon", "amis": ["Chloé"]}, {"id": "evt8", "nom": "Festival des Deux Rives", "date": "2027-06-19", "ville": "Bordeaux", "amis": ["Léa"]}, {"id": "evt9", "nom": "Classique sous les étoiles", "date": "2027-07-03", "ville": "Paris", "amis": ["Emma"]}, {"id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris", "amis": ["Léa", "Emma"]}]},
  {"_id": "u4", "pseudo": "Hugo", "amis": [{"id": "u2", "pseudo": "Tom"}, {"id": "u6", "pseudo": "Lucas"}, {"id": "u8", "pseudo": "Nathan"}], "evenements": [{"id": "evt4", "nom": "Soirée Électro des Docks", "date": "2027-01-16", "ville": "Marseille", "amis": ["Tom"]}, {"id": "evt6", "nom": "Nuit du Rap", "date": "2027-03-27", "ville": "Lille", "amis": ["Tom", "Lucas"]}, {"id": "evt11", "nom": "Metal Fest", "date": "2027-08-07", "ville": "Rennes", "amis": ["Nathan"]}]},
  {"_id": "u5", "pseudo": "Emma", "amis": [{"id": "u1", "pseudo": "Léa"}, {"id": "u3", "pseudo": "Sarah"}, {"id": "u7", "pseudo": "Chloé"}], "evenements": [{"id": "evt7", "nom": "Printemps Pop", "date": "2027-04-10", "ville": "Nantes", "amis": ["Léa", "Chloé"]}, {"id": "evt9", "nom": "Classique sous les étoiles", "date": "2027-07-03", "ville": "Paris", "amis": ["Sarah"]}, {"id": "evt1", "nom": "Phoenix", "date": "2027-08-28", "ville": "Paris", "amis": ["Léa", "Sarah"]}]},
  {"_id": "u6", "pseudo": "Lucas", "amis": [{"id": "u2", "pseudo": "Tom"}, {"id": "u4", "pseudo": "Hugo"}, {"id": "u10", "pseudo": "Yanis"}], "evenements": [{"id": "evt5", "nom": "Rock sur la Garonne", "date": "2027-02-20", "ville": "Toulouse", "amis": []}, {"id": "evt6", "nom": "Nuit du Rap", "date": "2027-03-27", "ville": "Lille", "amis": ["Tom", "Hugo"]}, {"id": "evt10", "nom": "Reggae Plage", "date": "2027-07-17", "ville": "Nice", "amis": ["Yanis"]}]},
  {"_id": "u7", "pseudo": "Chloé", "amis": [{"id": "u5", "pseudo": "Emma"}, {"id": "u9", "pseudo": "Inès"}, {"id": "u3", "pseudo": "Sarah"}], "evenements": [{"id": "evt7", "nom": "Printemps Pop", "date": "2027-04-10", "ville": "Nantes", "amis": ["Emma"]}, {"id": "evt3", "nom": "Les Nuits Sonores", "date": "2027-05-06", "ville": "Lyon", "amis": ["Sarah"]}, {"id": "evt12", "nom": "Folk en forêt", "date": "2027-09-11", "ville": "Strasbourg", "amis": []}]},
  {"_id": "u8", "pseudo": "Nathan", "amis": [{"id": "u4", "pseudo": "Hugo"}, {"id": "u10", "pseudo": "Yanis"}], "evenements": [{"id": "evt5", "nom": "Rock sur la Garonne", "date": "2027-02-20", "ville": "Toulouse", "amis": []}, {"id": "evt10", "nom": "Reggae Plage", "date": "2027-07-17", "ville": "Nice", "amis": ["Yanis"]}, {"id": "evt11", "nom": "Metal Fest", "date": "2027-08-07", "ville": "Rennes", "amis": ["Hugo", "Yanis"]}]},
  {"_id": "u9", "pseudo": "Inès", "amis": [{"id": "u1", "pseudo": "Léa"}, {"id": "u7", "pseudo": "Chloé"}], "evenements": [{"id": "evt2", "nom": "Jazz au Sunset", "date": "2027-03-12", "ville": "Paris", "amis": ["Léa"]}, {"id": "evt8", "nom": "Festival des Deux Rives", "date": "2027-06-19", "ville": "Bordeaux", "amis": ["Léa"]}, {"id": "evt9", "nom": "Classique sous les étoiles", "date": "2027-07-03", "ville": "Paris", "amis": []}]},
  {"_id": "u10", "pseudo": "Yanis", "amis": [{"id": "u6", "pseudo": "Lucas"}, {"id": "u8", "pseudo": "Nathan"}], "evenements": [{"id": "evt4", "nom": "Soirée Électro des Docks", "date": "2027-01-16", "ville": "Marseille", "amis": []}, {"id": "evt10", "nom": "Reggae Plage", "date": "2027-07-17", "ville": "Nice", "amis": ["Lucas", "Nathan"]}, {"id": "evt11", "nom": "Metal Fest", "date": "2027-08-07", "ville": "Rennes", "amis": ["Nathan"]}, {"id": "evt12", "nom": "Folk en forêt", "date": "2027-09-11", "ville": "Strasbourg", "amis": []}]}
]);
