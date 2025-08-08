from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "neurosphere_secret"

reminders_db = [{"text": "Urgent: Follow up", "date": "2025-05-28"}]
messages_db = [{"text": "Send MRI request", "timestamp": "2025-05-27 15:00"}]
schedules_db = [{"name": "Jane Doe", "status": "pending", "date": "2025-05-28"}]

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["user"] = request.form["username"]
        return redirect(url_for("dashboard"))
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template(
        "dashboard.html",
        total_messages=len(messages_db),
        pending_schedules=len([s for s in schedules_db if s["status"] == "pending"]),
        today_reminders=len([r for r in reminders_db if r["date"] == "2025-05-28"]),
        urgent_reminders=len([r for r in reminders_db if "urgent" in r["text"].lower()])
    )

@app.route("/messages")
def messages():
    return render_template("messages.html", messages=messages_db)

@app.route("/reminders")
def reminders():
    return render_template("reminders.html", reminders=reminders_db)

@app.route("/calendar")
def calendar():
    return render_template("calendar.html", reminders=reminders_db)

@app.route("/schedules")
def schedules():
    return render_template("schedules.html", schedules=schedules_db)

if __name__ == "__main__":
    app.run(debug=True)
