from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import psycopg2
import os
from dotenv import load_dotenv

# Charge les variables depuis .env
load_dotenv()

DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_PORT = int(os.environ.get("DB_PORT", 5432))
DB_NAME = os.environ.get("DB_NAME", "blipbloup")
DB_USER = os.environ.get("DB_USER", "postgres")
DB_PASSWORD = os.environ.get("DB_PASSWORD")  # PAS de valeur par défaut !

app = Flask(__name__)
CORS(app)

# Connexion PostgreSQL avec try/except pour ne pas bloquer Flask
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    cur = conn.cursor()
    print("✅ Connexion à PostgreSQL réussie !")
    # Création de la table si elle n'existe pas
    cur.execute("""
    CREATE TABLE IF NOT EXISTS pings (
        id SERIAL PRIMARY KEY,
        timestamp TIMESTAMP NOT NULL,
        ip VARCHAR(45) NOT NULL
    )
    """)
    conn.commit()
except Exception as e:
    print("⚠️ Impossible de se connecter à PostgreSQL :", e)
    conn = None
    cur = None

# Routes Flask
pings_cache = []  # stockage en mémoire si DB non disponible

@app.route('/ping', methods=['POST'])
def ping():
    ip = request.remote_addr
    timestamp = datetime.utcnow()
    entry = {"timestamp": timestamp.isoformat(), "ip": ip}

    if cur:
        try:
            cur.execute("INSERT INTO pings (timestamp, ip) VALUES (%s, %s)", (timestamp, ip))
            conn.commit()
        except Exception as e:
            print("⚠️ Erreur insertion DB :", e)
            pings_cache.append(entry)
    else:
        pings_cache.append(entry)

    return jsonify({"status": "ok"})

@app.route('/history', methods=['GET'])
def history():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 100))
    offset = (page - 1) * limit

    if cur:
        try:
            cur.execute("SELECT timestamp, ip FROM pings ORDER BY id DESC LIMIT %s OFFSET %s", (limit, offset))
            rows = cur.fetchall()
            data = [{"timestamp": r[0].isoformat(), "ip": r[1]} for r in rows]
        except Exception as e:
            print("⚠️ Erreur lecture DB :", e)
            data = list(reversed(pings_cache[-limit:]))
    else:
        data = list(reversed(pings_cache[-limit:]))

    return jsonify(data)

if __name__ == '__main__':
    # Flask écoute sur toutes les interfaces
    app.run(host='0.0.0.0', port=8000, debug=True)
