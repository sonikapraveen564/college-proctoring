from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Database setup
def get_db():
    conn = sqlite3.connect("students.db")
    return conn

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll"]
        dept = request.form["dept"]
        fee = request.form["fee"]
        attendance = request.form["attendance"]
        marks = request.form["marks"]
        remarks = request.form["remarks"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                roll TEXT,
                dept TEXT,
                fee TEXT,
                attendance INTEGER,
                marks INTEGER,
                remarks TEXT
            )
        """)
        cur.execute("""
            INSERT INTO students 
            (name, roll, dept, fee, attendance, marks, remarks)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, roll, dept, fee, attendance, marks, remarks))
        conn.commit()
        conn.close()

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
