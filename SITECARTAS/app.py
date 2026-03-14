from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3
import datetime

app = Flask(__name__)
app.secret_key = "segredo"

def get_db():
    return sqlite3.connect("database.db")

@app.route("/")
def home():
    if "user" in session:
        return redirect("/editor")
    return render_template("login.html")

@app.route("/register", methods=["POST"])
def register():
    nome = request.form["nome"]
    email = request.form["email"]
    senha = request.form["senha"]

    db = get_db()
    db.execute("INSERT INTO users(nome,email,senha) VALUES(?,?,?)",(nome,email,senha))
    db.commit()

    return redirect("/")

@app.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    senha = request.form["senha"]

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE email=? AND senha=?",(email,senha)).fetchone()

    if user:
        session["user"] = user[0]
        return redirect("/editor")

    return redirect("/")

@app.route("/editor")
def editor():
    if "user" not in session:
        return redirect("/")
    return render_template("editor.html")

@app.route("/save", methods=["POST"])
def save():
    texto = request.json["texto"]
    user = session["user"]
    data = datetime.datetime.now()

    db = get_db()
    db.execute("INSERT INTO cartas(user,texto,data) VALUES(?,?,?)",(user,texto,data))
    db.commit()

    return jsonify({"status":"ok"})

@app.route("/cartas")
def cartas():

    user = session["user"]

    db = get_db()
    cartas = db.execute("SELECT texto,data FROM cartas WHERE user=? ORDER BY data DESC",(user,)).fetchall()

    lista = [{"texto":c[0],"data":c[1]} for c in cartas]

    return jsonify(lista)

app.run(debug=True)