from flask import Flask, request
from commun import mongo, copier, ecouter, page

app = Flask(__name__)
db = mongo.calendrier_db

def traiter(e):
    t = e["type"]
    if t == "EvenementCree":
        db.evenements.update_one({"_id": e["id"]}, {"$set": {k: e[k] for k in ("nom", "date", "ville")}}, upsert=True)
    elif t == "EvenementReprogramme":
        db.evenements.update_one({"_id": e["id"]}, {"$set": {"date": e["date"]}})
    elif t == "UtilisateurCree":
        db.utilisateurs.update_one({"_id": e["id"]}, {"$set": {"pseudo": e["pseudo"]}}, upsert=True)
    elif t == "AmiAjoute":
        for x, y in ((e["userId"], e["amiId"]), (e["amiId"], e["userId"])):
            db.utilisateurs.update_one({"_id": x}, {"$addToSet": {"amis": y}}, upsert=True)
    elif t == "ParticipationAjoutee":
        db.utilisateurs.update_one({"_id": e["userId"]}, {"$addToSet": {"participations": e["evenementId"]}}, upsert=True)

def projeter():
    """Reconstruit les calendriers à partir des réplicas."""
    us = {u["_id"]: u for u in db.utilisateurs.find()}
    evs = {x["_id"]: x for x in db.evenements.find()}
    for i, u in us.items():
        amis = [{"id": a, "pseudo": us[a].get("pseudo", a)} for a in u.get("amis", []) if a in us]
        liste = [{"id": k, "nom": evs[k]["nom"], "date": evs[k]["date"], "ville": evs[k]["ville"],
                  "amis": [a["pseudo"] for a in amis if k in us[a["id"]].get("participations", [])]}
                 for k in u.get("participations", []) if k in evs]
        cal = {"_id": i, "pseudo": u.get("pseudo", i), "amis": amis, "evenements": sorted(liste, key=lambda x: x["date"])}
        db.calendriers.replace_one({"_id": i}, cal, upsert=True)
        copier("calendrier:" + i, cal)

@app.get("/")
def accueil():
    cals = list(db.calendriers.find().sort("_id"))
    choix = request.args.get("u", "u1")
    return page("Calendrier", """
<p>{% for c in cals %}<a href="/?u={{c._id}}">{{c.pseudo}}</a> &nbsp; {% endfor %}</p>
{% if cal %}<h2>Concerts de {{cal.pseudo}}</h2>
<table><tr><th>Date</th><th>Concert</th><th>Ville</th><th>Amis présents</th></tr>
{% for e in cal.evenements %}<tr><td>{{e.date}}</td><td>{{e.nom}}</td><td>{{e.ville}}</td>
<td>{{e.amis|join(", ")}}</td></tr>{% endfor %}</table>{% endif %}""",
        cals=cals, cal=db.calendriers.find_one({"_id": choix}))

if __name__ == "__main__":
    ecouter(["flux:evenements", "flux:social"], traiter, projeter)
    app.run(host="0.0.0.0")
