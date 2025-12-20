from flask import Flask, request, redirect, url_for, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
db = SQLAlchemy(app)


class User2(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    date_joined = db.Column(db.DateTime)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    date_joined = db.Column(db.DateTime)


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


## Database fns


def update_first_user():
    user = User.query.first()
    user.name = "Flask User"
    db.session.commit()


def delete_first_user():
    user = User.query.first()
    db.session.delete(user)
    db.session.commit()


# Run the application
if __name__ == "__main__":
    app.run(debug=True)
