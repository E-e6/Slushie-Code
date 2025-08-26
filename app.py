from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("slushies.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS slushies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        color TEXT NOT NULL
    )""")
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/slushies")
def slushies():
    conn = sqlite3.connect("slushies.db")
    c = conn.cursor()
    c.execute("SELECT * FROM slushies")
    slushies = c.fetchall()
    conn.close()
    return render_template("slushies.html", slushies=slushies)

@app.route("/create", methods=["GET","POST"])
def create():
    if request.method == "POST":
        name = request.form["name"]
        color = request.form["color"]
        conn = sqlite3.connect("slushies.db")
        c = conn.cursor()
        c.execute("INSERT INTO slushies (name,color) VALUES (?,?)",(name,color))
        conn.commit()
        conn.close()
        return redirect(url_for("slushies"))
    return render_template("create.html")

if __name__ == "__main__":
    app.run(debug=True)
