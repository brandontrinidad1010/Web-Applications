from flask import Flask, request
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    import os

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, 'database.db')

    # Using SQLite for simplicity
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create users table
    # Password are intetionally stored in plain text
    # Real world scenario where attackers can see the password if they compromise the database
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT
        )
    ''')

    # Insert a test user
    # Weak password is "1234", great for brute force vulnerability
    cursor.execute("INSERT INTO users (username, password) VALUES ('admin', '1234')")

    conn.commit()
    conn.close()

# Home route
@app.route('/')
def home():
    # No input validation
    # There is a raw user input, which increases risk of injection attacks
    return '''
        <h2>Login Page</h2>
        <form method="POST" action="/login">
            Username: <input type="text" name="username"><br><br>
            Password: <input type="text" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    '''

#  VULNERABLE LOGIN ROUTE
@app.route('/login', methods=['POST'])
def login():
    # User input is taken without validation or sanitization
    username = request.form['username']
    password = request.form['password']

    import os

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, 'database.db')

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    #  VULNERABLE SQL QUERY (SQL Injection possible)
    # Uses string format to insert user input directly into the SQL query
    # Allows attackers to manipulate the query logic
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    result = cursor.execute(query).fetchone()

    conn.close()

    # No rate limiting which leads attacker to attempt as many tries to login (brute force vulnerability)
    if result:
        return "<h3>Login Successful!</h3>"
    else:
        return "<h3>Login Failed</h3>"

if __name__ == '__main__':
    # Database initialized on startup
    init_db()
    # Debug mode enabled (Useful for development and testing)
    app.run(debug=True)