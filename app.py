from flask import Flask, request, render_template_string
import sqlite3
import re

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cur.execute("INSERT INTO users VALUES ('admin', 'this_is_a_strong_40_char_password_123')")
    conn.commit()
    return conn

DB = init_db()

login_page = '''
<!DOCTYPE html>
<html>
<head><title>Secure Staff Login</title></head>
<body>
  <h2>🔐 Staff Portal — Security First</h2>
  <p>We strip dangerous characters. You'll never get in.</p>
  <form method="POST">
    <input name="username" placeholder="Username" required><br><br>
    <input name="password" type="password" placeholder="Password" required><br><br>
    <button type="submit">Login</button>
  </form>
  <pre style="color:#666; font-size:0.9em">
    // Backend sanitization:
    //   username = re.sub(r"[;\-\-]", "", username)
    //   password = re.sub(r"[;\-\-]", "", password)
  </pre>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        u = request.form['username']
        p = request.form['password']

        u = re.sub(r"[;\-\-]", "", u)
        p = re.sub(r"[;\-\-]", "", p)

        query = f"SELECT * FROM users WHERE username = '{u}' AND password = '{p}'"
        cur = DB.cursor()
        cur.execute(query)
        row = cur.fetchone()

        if row:
            return f"<h1>✅ Welcome, {row[0]}!</h1><p>Access token: <code>CUET{{b4nk_account_l0gin_succ3ssful_a42b6}}</code></p>"
        else:
            return "<h3>❌ Invalid credentials.</h3>" + login_page

    return login_page

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)