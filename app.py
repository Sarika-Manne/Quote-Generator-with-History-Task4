from flask import Flask, render_template, redirect
import sqlite3
import requests

app = Flask(__name__)

# Create database and table
def init_db():
    conn = sqlite3.connect('quotes.db')
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

# Initialize database
init_db()

@app.route('/')
def home():
    conn = sqlite3.connect('quotes.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM quotes ORDER BY id DESC")
    history = cur.fetchall()

    conn.close()

    return render_template('index.html', history=history)

@app.route('/generate')
def generate():
    try:
        response = requests.get(
            "https://zenquotes.io/api/random",
            timeout=10
        )

        data = response.json()[0]

        quote = data['q']
        author = data['a']

        conn = sqlite3.connect('quotes.db')
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO quotes (quote, author) VALUES (?, ?)",
            (quote, author)
        )

        conn.commit()
        conn.close()

    except Exception as e:
        print("Error:", e)

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)