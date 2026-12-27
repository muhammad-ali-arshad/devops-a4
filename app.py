import os, time, pymysql
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

def db():
    return pymysql.connect(host=os.environ["DB_HOST"], user="root",
                           password=os.environ["DB_PASSWORD"], database="notesdb",
                           autocommit=True, connect_timeout=3)

def query(sql, args=()):
    con = db()
    try:
        with con.cursor() as cur:
            cur.execute("CREATE TABLE IF NOT EXISTS notes (id INT AUTO_INCREMENT PRIMARY KEY, body VARCHAR(200))")
            cur.execute(sql, args)
            return cur.fetchall()
    finally:
        con.close()

@app.route("/")
def home():
    with open("RESPONSE_DELAY") as f:
        time.sleep(float(f.read().strip() or 0))
    rows = query("SELECT body FROM notes ORDER BY id DESC LIMIT 20")
    items = "".join(f"<li>{escape(r[0])}</li>" for r in rows)
    return ("<h1>My Notes</h1><form method='post' action='/add'>"
            "<input name='body' required maxlength='200'><button>Add</button></form>"
            f"<ul>{items}</ul>")

@app.route("/add", methods=["POST"])
def add():
    query("INSERT INTO notes (body) VALUES (%s)", (request.form["body"],))
    return redirect("/")

@app.route("/healthz")
def healthz():
    return "ok"
