import os
import psycopg
from flask import Flask
from markupsafe import escape

app = Flask(__name__)

@app.get("/")
def etusivu():
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        rivit = conn.execute(
            "SELECT nimi, kirjailija, vuosi FROM kirjat ORDER BY vuosi"
        ).fetchall()
    lista = "".join(f"<li>{escape(n)}, {escape(k)} ({v})</li>" for n, k, v in rivit)
    return f"<h1>Kirjat</h1><ul>{lista}</ul>"