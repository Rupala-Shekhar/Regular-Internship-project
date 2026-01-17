from flask import Flask, render_template, request, redirect, session
import sqlite3
import re

app = Flask(__name__)
app.secret_key = "secret123"

# Create DB & table
def init_db():
    conn = sqlite3.connect('users.db')
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            email TEXT,z
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# Email validation
def valid_email(email):
    return re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email)

@app.route('/', methods=['GET', 'POST'])
def login():
    msg = ""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()
        conn.close()

        if user:
            session['user'] = username
            return redirect('/dashboard')
        else:
            msg = "Invalid login details"

    return render_template('login.html', msg=msg)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    msg = ""
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        if not valid_email(email):
            msg = "Invalid email"
        elif len(password) < 6:
            msg = "Password must be at least 6 characters"
        else:
            try:
                conn = sqlite3.connect('users.db')
                cur = conn.cursor()
                cur.execute("INSERT INTO users (username,email,password) VALUES (?,?,?)",
                            (username, email, password))
                conn.commit()
                conn.close()
                return redirect('/')
            except:
                msg = "Username already exists"

    return render_template('signup.html', msg=msg)

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return render_template('dashboard.html', user=session['user'])
    return redirect('/')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
