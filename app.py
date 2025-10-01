from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for session management

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/student")
def student_dashboard():
    return render_template("student_dashboard.html")

@app.route("/lecturer")
def lecturer_dashboard():
    return render_template("lecturer_dashboard.html")

@app.route("/admin")
def admin_dashboard():
    return render_template("admin_dashboard.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Dummy check (replace with DB later)
        if username == "student" and password == "123":
            return redirect(url_for("student_dashboard"))
        elif username == "lecturer" and password == "123":
            return redirect(url_for("lecturer_dashboard"))
        elif username == "admin" and password == "123":
            return redirect(url_for("admin_dashboard"))
        else:
            return render_template("login.html", error="Invalid credentials")
    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)

