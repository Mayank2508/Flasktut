from flask import Flask, render_template,request

application = Flask(__name__)


@application.route("/")
def home():
    # This looks for templates/login.html
    return render_template("loginPage.html")

@application.route("/login", methods=["POST"])
def login():
    # This is where you would normally verify credentials
    username = request.form.get("username")
    return f"Welcome, {username}! You have successfully logged in."

if __name__ == "__main__":
    application.run()
