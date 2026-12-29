from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "titan-gym-demo-secret-key"

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html", page="home")

@app.route("/about")
def about():
    return render_template("about.html", page="about")

@app.route("/membership")
def membership():
    return render_template("membership.html", page="membership")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if name and email and message:
            flash("Thank you! Your message has been received in this demo.", "success")
        else:
            flash("Please complete all fields before sending.", "error")
        return redirect(url_for("contact"))
    return render_template("contact.html", page="contact")

if __name__ == "__main__":
    app.run(debug=True)
