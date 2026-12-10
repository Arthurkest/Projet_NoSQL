"""Interface : lit les copies dans Redis, envoie les commandes aux services."""
import calendar, json, time
from datetime import date
from urllib.parse import urlencode
from urllib.request import urlopen
from flask import Flask, request, redirect, render_template_string
from commun import r

app = Flask(__name__)
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()

def lire(prefixe):
    docs = [json.loads(r.get(k)) for k in r.scan_iter(prefixe + ":*")]
    return {d["_id"]: d for d in docs}

HTML = """<!doctype html><html lang="fr"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>OnY Va</title>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{--nuit:#1d1850;--rose:#e0267d;--fond:#eef0fb;--blanc:#fff;--gris:#62608a}
*{box-sizing:border-box}body{margin:0;background:var(--fond);color:var(--nuit);font-family:'Bricolage Grotesque',system-ui,sans-serif}
header{background:var(--nuit);color:#fff;padding:20px max(20px,calc(50% - 530px))}
h1{font-size:44px;margin:0 0 12px}h2{font-size:22px;margin:28px 0 12px}
nav a{color:#fff;text-decoration:none;border:1px solid #fff6;border-radius:20px;padding:6px 14px;margin-right:8px;display:inline-block}
nav a.actif{background:var(--rose);border-color:var(--rose)}
main{max-width:1100px;margin:auto;padding:0 20px 40px;display:grid;grid-template-columns:3fr 2fr;gap:32px}
@media(max-width:760px){main{grid-template-columns:1fr}}
table{width:100%;table-layout:fixed;border-collapse:collapse;background:var(--blanc)}
th,td{border:1px solid var(--fond);padding:6px;height:64px;vertical-align:top;font-size:13px}th{height:auto;color:var(--gris)}
td b{display:block;background:var(--rose);color:#fff;border-radius:4px;padding:2px 4px;font-size:11px;overflow:hidden}
.mois{display:flex;justify-content:space-between;align-items:center}.mois a{color:var(--rose);font-size:26px;text-decoration:none}
.billet{display:flex;background:var(--blanc);border-radius:10px;margin-bottom:12px;overflow:hidden}
.souche{background:var(--nuit);color:#fff;width:82px;flex:none;text-align:center;padding:12px 4px;border-right:3px dashed var(--fond)}
.souche strong{display:block;font-size:30px}.infos{padding:12px 14px;flex:1}.infos h3{margin:0 0 4px}.infos p{margin:0;color:var(--gris)}
button,select{font:inherit;padding:7px 12px;border-radius:8px;border:1px solid #c9c8e0}
button{background:var(--rose);border-color:var(--rose);color:#fff;cursor:pointer}
.ami{display:inline-block;background:var(--blanc);border-radius:20px;padding:6px 14px;margin:0 6px 6px 0}
.alerte{grid-column:1/-1;background:#ffe3ee;padding:12px;border-radius:8px;margin:16px 0 0}
</style>
<header><h1>OnY Va</h1><nav>{% for u in users %}<a href="/?u={{u._id}}" class="{{'actif' if u._id==moi._id}}">{{u.pseudo}}</a>{% endfor %}</nav></header>
<main>
{% if erreur %}<p class="alerte">Le service {{erreur}} ne répond pas : action non enregistrée. La consultation reste possible.</p>{% endif %}
<section>
<h2 class="mois"><a href="/?u={{moi._id}}&m={{avant}}" aria-label="Mois précédent">‹</a>{{titre}}<a href="/?u={{moi._id}}&m={{apres}}" aria-label="Mois suivant">›</a></h2>
<table><tr>{% for j in ["lun","mar","mer","jeu","ven","sam","dim"] %}<th>{{j}}</th>{% endfor %}</tr>
{% for semaine in grille %}<tr>{% for j in semaine %}<td>{% if j %}{{j}}{% for e in mes if e.date == mois + "-%02d" % j %}<b>{{e.nom}}</b>{% endfor %}{% endif %}</td>{% endfor %}</tr>{% endfor %}</table>
<h2>Mes concerts</h2>
{% for e in mes %}<div class="billet"><div class="souche"><strong>{{e.date[8:]}}</strong>{{noms[e.date[5:7]|int - 1]}}<br>{{e.date[:4]}}</div>
<div class="infos"><h3>{{e.nom}}</h3><p>{{e.ville}}</p><p>{{"Avec " + e.amis|join(", ") if e.amis else "Aucun ami inscrit pour l'instant"}}</p></div></div>
{% else %}<p>Aucun concert prévu. Choisissez-en un dans « À découvrir ».</p>{% endfor %}
</section>
<section>
<h2>Mes amis</h2>
{% for a in amis %}<span class="ami">{{a.pseudo}}</span>{% else %}<p>Pas encore d'amis.</p>{% endfor %}
{% if autres %}<form method="post" action="/ami"><input type="hidden" name="u" value="{{moi._id}}">
<select name="a">{% for u in autres %}<option value="{{u._id}}">{{u.pseudo}}</option>{% endfor %}</select> <button>Ajouter en ami</button></form>{% endif %}
<h2>À découvrir</h2>
{% for e, qui in decouvrir %}<div class="billet"><div class="souche"><strong>{{e.date[8:]}}</strong>{{noms[e.date[5:7]|int - 1]}}<br>{{e.date[:4]}}</div>
<div class="infos"><h3>{{e.nom}}</h3><p>{{e.ville}}</p>{% if qui %}<p>{{qui|join(", ")}} y {{"vont" if qui|length > 1 else "va"}}</p>{% endif %}
<form method="post" action="/participer"><input type="hidden" name="u" value="{{moi._id}}"><input type="hidden" name="ev" value="{{e._id}}"><button>J'y vais</button></form></div></div>
{% else %}<p>Vous participez à tous les concerts.</p>{% endfor %}
</section></main>"""

@app.get("/")
def accueil():
    users, concerts = lire("utilisateur"), lire("evenement")
    moi = users.get(request.args.get("u")) or users["u1"]
    cal = json.loads(r.get("calendrier:" + moi["_id"]) or '{"evenements": []}')
    mes = cal["evenements"]
    amis = [users[a] for a in moi["amis"] if a in users]
    decouvrir = [(e, [a["pseudo"] for a in amis if e["_id"] in a["participations"]])
                 for e in sorted(concerts.values(), key=lambda x: x["date"]) if e["_id"] not in moi["participations"]]
    mois = request.args.get("m") or (mes[0]["date"] if mes else date.today().isoformat())[:7]
    a, m = map(int, mois.split("-"))
    voisin = lambda d: "%d-%02d" % divmod_mois(a * 12 + m - 1 + d)
    return render_template_string(HTML, users=sorted(users.values(), key=lambda u: int(u["_id"][1:])), moi=moi,
        mes=mes, amis=amis, autres=[u for i, u in users.items() if i != moi["_id"] and i not in moi["amis"]],
        decouvrir=decouvrir, mois=mois, titre=f"{MOIS[m-1].capitalize()} {a}", grille=calendar.monthcalendar(a, m),
        avant=voisin(-1), apres=voisin(1), noms=MOIS, erreur=request.args.get("erreur"))

def divmod_mois(n):
    an, mo = divmod(n, 12)
    return an, mo + 1

def commande(chemin, champs):
    u = request.form["u"]
    try:
        urlopen("http://social:5000/" + chemin, urlencode({k: request.form[k] for k in champs}).encode(), timeout=3)
        time.sleep(0.5)  # laisse le calendrier traiter l'événement
        return redirect("/?u=" + u)
    except OSError:
        return redirect(f"/?u={u}&erreur=Social")

@app.post("/ami")
def ami():
    return commande("ami", ["u", "a"])

@app.post("/participer")
def participer():
    return commande("participer", ["u", "ev"])

if __name__ == "__main__":
    app.run(host="0.0.0.0")
