from flask import Flask, request
import sqlite3
import bcrypt
import os

app = Flask(__name__)

# Track login attempts
# Helps mitigate brute force attacks by limited amount of login attempts
login_attempts = {}

# Get database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, 'secure_database.db')

# Initialize secure database
def init_db():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Store password as BLOB
    # Password is hidden if database is compromised
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password BLOB
        )
    ''')

    # Hash password before storing
    hashed_password = bcrypt.hashpw("1234".encode('utf-8'), bcrypt.gensalt())

    # parameterized insert prevents injection
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("admin", hashed_password))

    conn.commit()
    conn.close()

@app.route('/')
def home():
    # prevents password from being visible on screen
    return '''
        <h2>Secure Login Page</h2>
        <form method="POST" action="/login">
            Username: <input type="text" name="username"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    '''

# SECURE LOGIN ROUTE
@app.route('/login', methods=['POST'])
def login():
    # input is still taken from user, it will be handled securely
    username = request.form['username']
    password = request.form['password']

    # Rate limiting (max 3 attempts)
    # Limits login attempts to reduce brute force attacks
    if username not in login_attempts:
        login_attempts[username] = 0

    if login_attempts[username] >= 3:
        # Blocks further attempts after threshold is reached
        return "<h3>Too many failed attempts. Try again later.</h3>"

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Parameterized query (prevents SQL Injection)
    # User input is treated as data
    cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()

    conn.close()

    if result:
        stored_password = result[0]

        # Check hashed password
        # Ensures secure verification without revealing the password
        if bcrypt.checkpw(password.encode('utf-8'), stored_password):
            login_attempts[username] = 0
            return "<h3>Login Successful!</h3>"

    # Failed attempt
    login_attempts[username] += 1
    return "<h3>Login Failed</h3>"

if __name__ == '__main__':
    init_db()

    # During real scenarios, debug mode should be off to prevent information from being leaked.
    app.run(debug=True)