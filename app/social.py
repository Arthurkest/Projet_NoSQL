from flask import Flask, request, redirect
from commun import mongo, r, copier, ecouter, page

app = Flask(__name__)
users = mongo.social_db.utilisateurs
concerts = mongo.social_db.evenements  # réplica

def traiter(e):
    if e["type"] == "EvenementCree":
        concerts.update_one({"_id": e["id"]}, {"$set": {"nom": e["nom"], "date": e["date"]}}, upsert=True)
    elif e["type"] == "EvenementReprogramme":
        concerts.update_one({"_id": e["id"]}, {"$set": {"date": e["date"]}})

def sauver(i):
    copier("utilisateur:" + i, users.find_one({"_id": i}))

@app.get("/")
def accueil():
    us = list(users.find())
    evs = list(concerts.find().sort("date"))
    return page("Service Social", """
<table><tr><th>Pseudo</th><th>Amis</th><th>Participe à</th></tr>
{% for u in us %}<tr><td>{{u.pseudo}}</td><td>{% for a in u.amis %}{{p[a]}} {% endfor %}</td>
<td>{% for i in u.participations %}{{n.get(i, i)}}<br>{% endfor %}</td></tr>{% endfor %}</table>
<h2>Créer un utilisateur</h2><form method="post" action="/creer">
<input name="pseudo" placeholder="Pseudo" required> <button>Créer</button></form>
<h2>Ajouter un ami</h2><form method="post" action="/ami">
<select name="u">{% for u in us %}<option value="{{u._id}}">{{u.pseudo}}</option>{% endfor %}</select>
<select name="a">{% for u in us %}<option value="{{u._id}}">{{u.pseudo}}</option>{% endfor %}</select> <button>Ajouter</button></form>
<h2>J'y vais</h2><form method="post" action="/participer">
<select name="u">{% for u in us %}<option value="{{u._id}}">{{u.pseudo}}</option>{% endfor %}</select>
<select name="ev">{% for e in evs %}<option value="{{e._id}}">{{e.nom}} ({{e.date}})</option>{% endfor %}</select> <button>J'y vais</button></form>""",
        us=us, evs=evs, p={u["_id"]: u["pseudo"] for u in us}, n={e["_id"]: e["nom"] for e in evs})

@app.post("/creer")
def creer():
    u = {"_id": f"u{users.count_documents({}) + 1}", "pseudo": request.form["pseudo"], "amis": [], "participations": []}
    users.insert_one(u)
    sauver(u["_id"])
    r.xadd("flux:social", {"type": "UtilisateurCree", "id": u["_id"], "pseudo": u["pseudo"]})
    return redirect("/")

@app.post("/ami")
def ami():
    u, a = request.form["u"], request.form["a"]
    if u != a:
        for x, y in ((u, a), (a, u)):
            users.update_one({"_id": x}, {"$addToSet": {"amis": y}})
            sauver(x)
        r.xadd("flux:social", {"type": "AmiAjoute", "userId": u, "amiId": a})
    return redirect("/")

@app.post("/participer")
def participer():
    u, ev = request.form["u"], request.form["ev"]
    users.update_one({"_id": u}, {"$addToSet": {"participations": ev}})
    sauver(u)
    r.xadd("flux:social", {"type": "ParticipationAjoutee", "userId": u, "evenementId": ev})
    return redirect("/")

if __name__ == "__main__":
    ecouter(["flux:evenements"], traiter)
    app.run(host="0.0.0.0")
