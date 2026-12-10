import json, threading, time
import redis
from flask import render_template_string
from pymongo import MongoClient

mongo = MongoClient("mongodb://mongo:27017")
r = redis.Redis(host="redis", decode_responses=True)

def copier(cle, doc):
    """Copie un agrégat dans Redis."""
    r.set(cle, json.dumps(doc, ensure_ascii=False))

def ecouter(flux, traiter, apres=None):
    """Lit les événements en arrière-plan. Au démarrage, relit tout l'historique."""
    def boucle():
        lus = {f: "0" for f in flux}
        while True:
            try:
                recu = r.xread(lus, block=1000)
                for nom, messages in recu:
                    for ident, e in messages:
                        traiter(e)
                        lus[nom] = ident
                if recu and apres:
                    apres()
            except Exception as erreur:
                print("Erreur :", erreur, flush=True)
                time.sleep(2)
    threading.Thread(target=boucle, daemon=True).start()

def page(titre, corps, **donnees):
    style = """<meta charset="utf-8"><style>
    body{font-family:sans-serif;max-width:700px;margin:30px auto;padding:0 15px}
    table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:6px;text-align:left}
    form{margin:15px 0}input,select,button{padding:6px}</style>"""
    return render_template_string(style + "<h1>" + titre + "</h1>" + corps, **donnees)
