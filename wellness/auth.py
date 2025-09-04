from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from .models import User
from flask_login import login_user, login_required, logout_user
from . import db

auth = Blueprint('auth', __name__)

# Default route → login page
@auth.route('/')
def index():
    return render_template("login.html")

# Login page (GET)
@auth.route("/login")
def login():
    return render_template("login.html")

# Login form submission (POST)
@auth.route("/login", methods=['POST'])
def login_post():
    email = request.form['email']
    password = request.form['password']

    user = User.query.filter_by(email=email).first()

    if not user or not check_password_hash(user.password, password):
        flash("Invalid email or password. Please try again.", "danger")
        return redirect(url_for("auth.login"))

    # Log the user in
    login_user(user, remember=True)

    # ✅ Redirect everyone to the dashboard
    return redirect(url_for("main.dashboard"))

# Signup page (GET)
@auth.route("/signup")
def signup():
    return render_template("signup.html")

# Signup form submission (POST)
@auth.route("/signup", methods=['POST'])
def signup_post():
    email = request.form['email']
    password = request.form['password']
    rollno = request.form['rollno']
    dept = request.form['dept']
    name = request.form['name']
    gender = request.form['gender']

    # Check if user already exists
    user = User.query.filter_by(email=email).first()
    if user:
        flash("User already exists. Please login.", "warning")
        return redirect(url_for("auth.login"))

    # New user always gets role = USER
    new_user = User(
        email=email,
        name=name,
        password=generate_password_hash(password),
        id=rollno,
        gender=gender,
        dept=dept,
        points=10,
        role="USER"
    )

    db.session.add(new_user)
    db.session.commit()

    flash("Signup successful! Please login.", "success")
    return redirect(url_for("auth.login"))

# Logout
@auth.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))
