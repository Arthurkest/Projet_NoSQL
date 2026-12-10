from flask import Flask, request, redirect
from commun import mongo, r, copier, page

app = Flask(__name__)
db = mongo.evenements_db.evenements

@app.get("/")
def accueil():
    return page("Service Événements", """
<table><tr><th>Concert</th><th>Date</th><th>Ville</th><th>Reprogrammer</th></tr>
{% for e in evs %}<tr><td>{{e.nom}}</td><td>{{e.date}}</td><td>{{e.ville}}</td><td>
<form method="post" action="/reprogrammer"><input type="hidden" name="id" value="{{e._id}}">
<input type="date" name="date" required> <button>OK</button></form></td></tr>{% endfor %}</table>
<h2>Créer un concert</h2><form method="post" action="/creer">
<input name="nom" placeholder="Nom" required> <input type="date" name="date" required>
<input name="ville" placeholder="Ville" required> <button>Créer</button></form>""",
        evs=list(db.find().sort("date")))

@app.post("/creer")
def creer():
    e = {"_id": f"evt{db.count_documents({}) + 1}", **{k: request.form[k] for k in ("nom", "date", "ville")}}
    db.insert_one(e)
    copier("evenement:" + e["_id"], e)
    r.xadd("flux:evenements", {"type": "EvenementCree", "id": e["_id"], "nom": e["nom"], "date": e["date"], "ville": e["ville"]})
    return redirect("/")

@app.post("/reprogrammer")
def reprogrammer():
    i, date = request.form["id"], request.form["date"]
    if db.update_one({"_id": i}, {"$set": {"date": date}}).matched_count:
        copier("evenement:" + i, db.find_one({"_id": i}))
        r.xadd("flux:evenements", {"type": "EvenementReprogramme", "id": i, "date": date})
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0")
