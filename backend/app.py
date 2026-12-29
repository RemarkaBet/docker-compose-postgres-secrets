import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host="db",
	database=os.environ.get("POSTGRES_DB"),
	user=os.environ.get("POSTGRES_USER"),
	password=os.environ.get("POSTGRES_PASSWORD")
    )

@app.route("/api/visits")
def visits():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY, visited_at TIMESTAMP DEFAULT NOW());")
    cur.execute("INSERT INTO visits DEFAULT VALUES;")
    cur.execute("SELECT COUNT(*) FROM visits;")
    total_visits = cur.fetchone() [0]
    conn.commit()
    cur.close
    conn.close()
    return jsonify({"status": "ok", "database": "PostgreSQL", "total_visits": total_visits})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
