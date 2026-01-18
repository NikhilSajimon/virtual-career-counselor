from flask import Flask, render_template, request, redirect, url_for, session, flash
import json
import os

app = Flask(__name__)
app.secret_key = "career_secret_key"  # Required for sessions

USER_DB = 'users.json'


# Helper to load/save local users (temporary until DynamoDB)
def get_users():
    if not os.path.exists(USER_DB):
        return {}
    with open(USER_DB, 'r') as f:
        return json.load(f)


def save_users(users):
    with open(USER_DB, 'w') as f:
        json.dump(users, f)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role')  # 'user' or 'admin'

        users = get_users()
        if email in users:
            flash("User already exists!")
            return redirect(url_for('signup'))

        users[email] = {'password': password, 'role': role}
        save_users(users)
        flash("Registration successful! Please login.")
        return redirect(url_for('login'))

    return render_template('signup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        users = get_users()
        if email in users and users[email]['password'] == password:
            session['user'] = email
            session['role'] = users[email]['role']
            return redirect(url_for('index'))

        flash("Invalid credentials!")
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)