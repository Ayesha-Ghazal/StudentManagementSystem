
import os
import pyodbc
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "change-this-secret")

DB_SERVER = os.getenv(
    "DB_SERVER",
    r"DESKTOP-LS1M4HB\SQLEXPRESS"
)

DB_NAME = os.getenv("DB_NAME", "StudentDB")
DB_DRIVER = os.getenv(
    "DB_DRIVER",
    "ODBC Driver 18 for SQL Server"
)

_db_initialized = False


def get_connection(database=DB_NAME):
    connection_string = (
        f"DRIVER={{{DB_DRIVER}}};"
        f"SERVER={DB_SERVER};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    return pyodbc.connect(connection_string)


def init_db():
    with get_connection("master") as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            IF DB_ID(?) IS NULL
            BEGIN
                CREATE DATABASE StudentDB
            END
            """,
            DB_NAME
        )

        conn.commit()

    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            IF OBJECT_ID('dbo.Students', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.Students (
                    id INT IDENTITY(1,1) PRIMARY KEY,
                    name NVARCHAR(100) NOT NULL,
                    email NVARCHAR(150) NOT NULL UNIQUE,
                    department NVARCHAR(100) NOT NULL
                )
            END
        """)

        conn.commit()


@app.before_request
def ensure_database():
    global _db_initialized

    if not _db_initialized:
        try:
            init_db()
            _db_initialized = True
        except Exception as exc:
            print("Database initialization error:", exc)


@app.route("/")
def index():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            students = cursor.execute(
                """
                SELECT id, name, email, department
                FROM dbo.Students
                ORDER BY id DESC
                """
            ).fetchall()

        return render_template("index.html", students=students)

    except Exception as exc:
        return render_template(
            "index.html",
            students=[],
            db_error=str(exc)
        )


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    department = request.form.get("department", "").strip()

    if not all([name, email, department]):
        flash("Please fill in all fields.")
        return redirect(url_for("index"))

    try:
        with get_connection() as conn:
            conn.cursor().execute(
                """
                INSERT INTO dbo.Students
                (name, email, department)
                VALUES (?, ?, ?)
                """,
                name, email, department
            )

            conn.commit()

        flash("Student added successfully.")

    except Exception as exc:
        flash(f"Could not add student: {exc}")

    return redirect(url_for("index"))


@app.route("/update/<int:student_id>", methods=["POST"])
def update_student(student_id):
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    department = request.form.get("department", "").strip()

    if not all([name, email, department]):
        flash("Please fill in all fields.")
        return redirect(url_for("index"))

    try:
        with get_connection() as conn:
            conn.cursor().execute(
                """
                UPDATE dbo.Students
                SET name=?, email=?, department=?
                WHERE id=?
                """,
                name, email, department, student_id
            )

            conn.commit()

        flash("Student updated successfully.")

    except Exception as exc:
        flash(f"Could not update student: {exc}")

    return redirect(url_for("index"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    try:
        with get_connection() as conn:
            conn.cursor().execute(
                "DELETE FROM dbo.Students WHERE id=?",
                student_id
            )

            conn.commit()

        flash("Student deleted successfully.")

    except Exception as exc:
        flash(f"Could not delete student: {exc}")

    return redirect(url_for("index"))


@app.get("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
