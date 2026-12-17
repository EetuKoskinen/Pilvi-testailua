import os
import psycopg
from flask import Flask, request, redirect, jsonify
from markupsafe import escape
import tkinter as tk
from tkinter import ttk

app = Flask(__name__)

def yhteys():
    return psycopg.connect(os.environ["DATABASE_URL"])

@app.get("/api/kirjat")
def api_kirjat():
    with yhteys() as conn:
        rivit = conn.execute(
            "SELECT nimi, kirjailija, vuosi FROM kirjat ORDER BY vuosi"
        ).fetchall()
    return jsonify([{"nimi": n, "kirjailija": k, "vuosi": v} for n, k, v in rivit])


def etusivu():
    with yhteys() as conn:
        rivit = conn.execute(
            "SELECT nimi, kirjailija, vuosi FROM kirjat ORDER BY vuosi"
        ).fetchall()
    lista = "".join(f"<li>{escape(n)}, {escape(k)} ({v})</li>" for n, k, v in rivit)
    return f"""
    <h1>Kirjat</h1>
    <form method="post" action="/lisaa">
        <input name="nimi" placeholder="Nimi" required>
        <input name="kirjailija" placeholder="Kirjailija">
        <input name="vuosi" type="number" placeholder="Vuosi">
        <button type="submit">Tallenna</button>
    </form>
    <ul>{lista}</ul>
    """

@app.post("/lisaa")
def lisaa():
    nimi = request.form["nimi"]
    kirjailija = request.form.get("kirjailija")
    vuosi = request.form.get("vuosi") or None
    with yhteys() as conn:
        conn.execute(
            "INSERT INTO kirjat (nimi, kirjailija, vuosi) VALUES (%s, %s, %s)",
            (nimi, kirjailija, vuosi),
        )
    return redirect("/")