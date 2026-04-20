from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "change-this-secret-key"


@app.route("/")
def home():
    return render_template("index.html", page_title="Home")


@app.route("/about")
def about():
    return render_template("about.html", page_title="About")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please fill out all fields.", "error")
        else:
            flash(f"Thanks, {name}! Your message has been received.", "success")
            return redirect(url_for("contact"))

    return render_template("contact.html", page_title="Contact")


if __name__ == "__main__":
    app.run(debug=True)