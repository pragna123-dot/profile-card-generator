from flask import Flask, render_template, request

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Generate Profile Card
@app.route("/profile", methods=["POST"])
def profile():

    # Get data from form
    name = request.form["name"]
    bio = request.form["bio"]
    image = request.form["image"]

    # Send data to profile page
    return render_template(
        "profile.html",
        name=name,
        bio=bio,
        image=image
    )


if __name__ == "__main__":
    app.run(debug=True)