from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)
app.secret_key = 'password123'

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    
    if user:
        print(f"Login successful for {username} with password {password}")
        return render_template('dashboard.html', user=user)
    else:
        return f"<h1>Login failed for user {username}</h1>"

if __name__ == '__main__':
    app.run(debug=True)
