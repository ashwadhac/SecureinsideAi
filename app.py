from flask import Flask, render_template, request
import pandas as pd
import joblib
import sqlite3

app = Flask(__name__)

model = joblib.load("model/anomaly_model.pkl")

employees = [
    {"name":"Rahul","dept":"Finance"},
    {"name":"Priya","dept":"HR"},
    {"name":"Arun","dept":"IT"},
    {"name":"Ashwadha","dept":"Security"}
]

@app.route("/")
def login():
    return render_template("login.html")


@app.route("/dashboard", methods=["GET"])
def dashboard():
    return render_template(
        "dashboard.html",
        employees=employees,
        total=150,
        safe=142,
        medium=5,
        high=3
    )


@app.route("/analyze/<name>")
def analyze(name):
    return render_template("analyze.html",name=name)


@app.route("/predict",methods=["POST"])
def predict():

    name=request.form["name"]

    login=int(request.form["login"])

    download=int(request.form["download"])

    failed=int(request.form["failed"])

    device=int(request.form["device"])

    usb=int(request.form["usb"])

    sample=pd.DataFrame({

        "login_hour":[login],

        "download_count":[download],

        "failed_logins":[failed],

        "unknown_device":[device],

        "usb_used":[usb]

    })

    result=model.predict(sample)

    score=25

    reasons=[]

    if login<6:
        score+=25
        reasons.append("Midnight Login")

    if download>100:
        score+=25
        reasons.append("Massive File Download")

    if failed>3:
        score+=20
        reasons.append("Multiple Failed Login")

    if device==1:
        score+=15
        reasons.append("Unknown Device")

    if usb==1:
        score+=15
        reasons.append("USB Connected")

    if score>100:
        score=100

    if score>=80:
        level="HIGH RISK"

    elif score>=50:
        level="MEDIUM"

    else:
        level="SAFE"


    return render_template(
        "result.html",
        name=name,
        score=score,
        level=level,
        reasons=reasons
    )

if __name__=="__main__":
    app.run(debug=True)