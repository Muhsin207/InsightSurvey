import csv
from flask import Response
from flask import Flask, render_template, request, redirect, session
import sqlite3
import csv
import io

app = Flask(__name__)
app.secret_key = "survey123"


def get_connection():
    conn = sqlite3.connect("database/survey.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/survey")
def survey():
    return render_template("survey.html")


@app.route("/submit", methods=["POST"])
def submit():

    age_group = request.form["age_group"]
    gender = request.form["gender"]
    occupation = request.form["occupation"]
    hobby = request.form["hobby"]
    sleep_hours = request.form["sleep_hours"]
    exercise = request.form["exercise"]
    phone_type = request.form["phone_type"]

    state = request.form["state"]
    district = request.form["district"]
    city = request.form["city"]
    pincode = request.form["pincode"]

    forwarded_for = request.headers.get("X-Forwarded-For")

    if forwarded_for:
        ip_address = forwarded_for.split(",")[0].strip()
    else:
        ip_address = request.remote_addr

    conn = get_connection()

    conn.execute("""
    INSERT INTO responses
    (
        age_group,
        gender,
        occupation,
        hobby,
        sleep_hours,
        exercise,
        phone_type,
        state,
        district,
        city,
        pincode,
        ip_address
    )

    VALUES
    (?,?,?,?,?,?,?,?,?,?,?,?)
    """,

    (
        age_group,
        gender,
        occupation,
        hobby,
        sleep_hours,
        exercise,
        phone_type,
        state,
        district,
        city,
        pincode,
        ip_address
    ))

    conn.commit()

    response_id = conn.execute(
        "SELECT last_insert_rowid()"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "thankyou.html",
        response_id=response_id
    )

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_connection()

        admin = conn.execute(
            "SELECT * FROM admins WHERE username=? AND password=?",
            (username, password)
        ).fetchone()

        conn.close()

        if admin:
            session["admin"] = username
            return redirect("/admin")

        return "Invalid Username or Password"

    return render_template("admin_login.html")


@app.route("/admin")
def admin():

    if "admin" not in session:
        return redirect("/admin/login")

    conn = get_connection()

    responses = conn.execute(
        "SELECT * FROM responses ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template("admin.html", responses=responses)

@app.route("/export")
def export():

    if "admin" not in session:
        return redirect("/admin/login")

    conn = get_connection()

    responses = conn.execute(
        "SELECT * FROM responses ORDER BY id DESC"
    ).fetchall()

    conn.close()

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "Age Group",
        "Gender",
        "Occupation",
        "Hobby",
        "Sleep Hours",
        "Exercise",
        "Phone Type",
        "State",
        "District",
        "City",
        "Pincode",
        "IP Address",
        "Submitted On"
    ])

    for row in responses:

        writer.writerow([
            row["id"],
            row["age_group"],
            row["gender"],
            row["occupation"],
            row["hobby"],
            row["sleep_hours"],
            row["exercise"],
            row["phone_type"],
            row["state"],
            row["district"],
            row["city"],
            row["pincode"],
            row["ip_address"],
            row["created_at"]
        ])

    output.seek(0)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=survey_responses.csv"
        }
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/export")
def export_csv():

    if "admin" not in session:
        return redirect("/admin/login")

    conn = get_connection()

    rows = conn.execute(
        "SELECT * FROM responses ORDER BY id DESC"
    ).fetchall()

    conn.close()

    def generate():

        data = csv.writer

        yield "ID,Age Group,Gender,Occupation,Hobby,Sleep Hours,Exercise,Phone Type,State,District,City,Pincode,IP Address,Created At\n"

        for row in rows:

            yield f"{row['id']},{row['age_group']},{row['gender']},{row['occupation']},{row['hobby']},{row['sleep_hours']},{row['exercise']},{row['phone_type']},{row['state']},{row['district']},{row['city']},{row['pincode']},{row['ip_address']},{row['created_at']}\n"

    return Response(
        generate(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":"attachment; filename=survey_responses.csv"
        }
    )

if __name__ == "__main__":
    app.run(debug=True)