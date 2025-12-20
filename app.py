from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

# Create a Flask Instance
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
db = SQLAlchemy(app)


# Create a route decorator
@app.route("/")
def index():
    return "<h1>Hello World!</h1>"


# Create a route decorator
@app.route("/user/<name>")
def user(name):
    return "<h1>Hello {}World!</h1>".format(name)


# Route with multiple parameters
@app.route("/user2/<name>/<surname>/<int:age>")
def user2(name, surname, age):
    return f"<h1>Hello {name} {surname}, you are {age} years old!</h1>"


# Run the application
if __name__ == "__main__":
    app.run(debug=True)
