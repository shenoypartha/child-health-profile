from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-for-local-demo"
DB_PATH = Path(__file__).with_name("health_profiles.db")


def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                class_name TEXT NOT NULL,
                age INTEGER NOT NULL,
                blood_group TEXT NOT NULL,
                height_cm REAL,
                weight_kg REAL,
                notes TEXT
            )
        """)


@app.route("/")
def home():
    search = request.args.get("q", "").strip()
    with get_db() as db:
        if search:
            students = db.execute(
                """SELECT * FROM students
                   WHERE student_name LIKE ? OR class_name LIKE ?
                   ORDER BY student_name""",
                (f"%{search}%", f"%{search}%")
            ).fetchall()
        else:
            students = db.execute(
                "SELECT * FROM students ORDER BY student_name"
            ).fetchall()
        total = db.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    return render_template("index.html", students=students, total=total, search=search)


@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("student_name", "").strip()
        class_name = request.form.get("class_name", "").strip()
        age_text = request.form.get("age", "").strip()
        blood_group = request.form.get("blood_group", "").strip()
        height_text = request.form.get("height_cm", "").strip()
        weight_text = request.form.get("weight_kg", "").strip()
        notes = request.form.get("notes", "").strip()

        if not name or not class_name or not age_text or not blood_group:
            flash("Please fill in all required fields.")
            return render_template("form.html", student=request.form, page_title="Add Student")

        try:
            age = int(age_text)
            height = float(height_text) if height_text else None
            weight = float(weight_text) if weight_text else None
            if age < 1 or age > 18 or (height is not None and height <= 0) or (weight is not None and weight <= 0):
                raise ValueError
        except ValueError:
            flash("Enter a valid age, height and weight.")
            return render_template("form.html", student=request.form, page_title="Add Student")

        with get_db() as db:
            db.execute(
                """INSERT INTO students
                   (student_name, class_name, age, blood_group, height_cm, weight_kg, notes)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (name, class_name, age, blood_group, height, weight, notes)
            )
        flash("Student profile added.")
        return redirect(url_for("home"))

    return render_template("form.html", student={}, page_title="Add Student")


@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    with get_db() as db:
        student = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
        if student is None:
            flash("Student profile not found.")
            return redirect(url_for("home"))

        if request.method == "POST":
            name = request.form.get("student_name", "").strip()
            class_name = request.form.get("class_name", "").strip()
            blood_group = request.form.get("blood_group", "").strip()
            notes = request.form.get("notes", "").strip()
            try:
                age = int(request.form.get("age", ""))
                height_text = request.form.get("height_cm", "").strip()
                weight_text = request.form.get("weight_kg", "").strip()
                height = float(height_text) if height_text else None
                weight = float(weight_text) if weight_text else None
                if not name or not class_name or not blood_group or age < 1 or age > 18:
                    raise ValueError
                if (height is not None and height <= 0) or (weight is not None and weight <= 0):
                    raise ValueError
            except ValueError:
                flash("Please check the required fields and numeric values.")
                return render_template("form.html", student=request.form, page_title="Edit Student", edit_mode=True)

            db.execute(
                """UPDATE students SET student_name=?, class_name=?, age=?,
                   blood_group=?, height_cm=?, weight_kg=?, notes=? WHERE id=?""",
                (name, class_name, age, blood_group, height, weight, notes, student_id)
            )
            flash("Student profile updated.")
            return redirect(url_for("home"))

    return render_template("form.html", student=student, page_title="Edit Student", edit_mode=True)


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    with get_db() as db:
        db.execute("DELETE FROM students WHERE id = ?", (student_id,))
    flash("Student profile deleted.")
    return redirect(url_for("home"))


create_table()

if __name__ == "__main__":
    # Local classroom demonstration only. Do not use Flask's debug server publicly.
    app.run(debug=True)
