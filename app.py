import csv
from flask import Flask, render_template, request, redirect, session, Response as FlaskResponse
import io
from config import Config
from models import db, Response, Admin
from werkzeug.security import check_password_hash
app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)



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

    response = Response(
        age_group=age_group,
        gender=gender,
        occupation=occupation,
        hobby=hobby,
        sleep_hours=sleep_hours,
        exercise=exercise,
        phone_type=phone_type,
        state=state,
        district=district,
        city=city,
        pincode=pincode,
        ip_address=ip_address
    )

    db.session.add(response)
    db.session.commit()

    return render_template(
        "thankyou.html",
        response_id=response.id
    )

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        admin = Admin.query.filter_by(username=username).first()

        if admin and check_password_hash(admin.password, password):
            session["admin"] = username
            return redirect("/admin")

        return "Invalid Username or Password"

    return render_template("admin_login.html")


@app.route("/admin")
def admin():

    if "admin" not in session:
        return redirect("/admin/login")

    responses = Response.query.order_by(
        Response.id.desc()
    ).all()

    return render_template("admin.html", responses=responses)

@app.route("/export")
def export():

    if "admin" not in session:
        return redirect("/admin/login")

    responses = Response.query.order_by(
        Response.id.desc()
    ).all()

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
            row.id,
            row.age_group,
            row.gender,
            row.occupation,
            row.hobby,
            row.sleep_hours,
            row.exercise,
            row.phone_type,
            row.state,
            row.district,
            row.city,
            row.pincode,
            row.ip_address,
            row.created_at
        ])

    output.seek(0)

    return FlaskResponse(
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


if __name__ == "__main__":
    app.run(debug=True)