import sqlite3
import datetime
from flask import Flask, render_template, request, redirect, url_for
 
DB_NAME = "attendance.db"

app = Flask(__name__)


# ---------- DATABASE HELPERS ----------

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # so we can use row["column_name"]
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()

    # Students table
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            course TEXT,
            semester INTEGER
        );
        """
    )

    # Attendance table
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('Present', 'Absent')),
            FOREIGN KEY(student_id) REFERENCES students(id)
        );
        """
    )

    conn.commit()
    conn.close()


# Call once at startup
init_db()


# ---------- ROUTES ----------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/students", methods=["GET", "POST"])
def manage_students():
    conn = get_db()
    cur = conn.cursor()

    if request.method == "POST":
        roll_no = request.form["roll_no"]
        name = request.form["name"]
        course = request.form["course"]
        semester = request.form["semester"]

        try:
            cur.execute(
                "INSERT INTO students (roll_no, name, course, semester) VALUES (?, ?, ?, ?)",
                (roll_no, name, course, semester),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            # duplicate roll number – ignore for now or you can show a message
            pass

        conn.close()
        return redirect(url_for("manage_students"))

    cur.execute("SELECT * FROM students ORDER BY roll_no")
    students = cur.fetchall()
    conn.close()
    return render_template("students.html", students=students)


@app.route("/attendance/mark", methods=["GET", "POST"])
def mark_attendance():
    conn = get_db()
    cur = conn.cursor()

    if request.method == "POST":
        date_str = request.form["date"]
        present_ids = request.form.getlist("present_ids")

        cur.execute("SELECT id FROM students")
        all_student_ids = [row["id"] for row in cur.fetchall()]

        for sid in all_student_ids:
            status = "Present" if str(sid) in present_ids else "Absent"
            cur.execute(
                "INSERT INTO attendance (student_id, date, status) VALUES (?, ?, ?)",
                (sid, date_str, status),
            )

        conn.commit()
        conn.close()
        return redirect(url_for("mark_attendance"))

    cur.execute("SELECT * FROM students ORDER BY roll_no")
    students = cur.fetchall()
    conn.close()

    today = datetime.date.today().isoformat()
    return render_template("mark_attendance.html", students=students, today=today)


@app.route("/attendance/report")
def attendance_report():
    date_str = request.args.get("date", "")

    records = []
    if date_str:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            """
            SELECT s.roll_no, s.name, a.status
            FROM students s
            LEFT JOIN attendance a ON s.id = a.student_id AND a.date = ?
            ORDER BY s.roll_no
            """,
            (date_str,),
        )
        records = cur.fetchall()
        conn.close()

    return render_template("attendance_report.html", date=date_str, records=records)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
