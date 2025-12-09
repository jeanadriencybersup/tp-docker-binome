import os
import datetime
import logging
from flask import Flask, jsonify
import psycopg2
from psycopg2 import OperationalError

app = Flask(__name__)

# --- CONFIGURATION ---
PORT = int(os.environ.get("PORT", 5000))
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_NAME = os.environ.get("POSTGRES_DB", "madb")
DB_USER = os.environ.get("POSTGRES_USER", "monuser")
DB_PASS = os.environ.get("POSTGRES_PASSWORD", "monpassword")

# --- LOGS (Obligatoire TP) ---
LOG_DIR = "/app/logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR, exist_ok=True)

# Configuration du logger pour écrire dans le fichier ET la console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(message)s',
    handlers=[
        logging.FileHandler(f"{LOG_DIR}/api.log"),
        logging.StreamHandler()
    ]
)

@app.route('/')
def home():
    logging.info("GET / - Vérification du statut")
    
    # Test connexion DB
    db_status = "Déconnectée"
    try:
        conn = psycopg2.connect(
            host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS
        )
        conn.close()
        db_status = "Connectée"
    except OperationalError:
        db_status = "Erreur connexion DB (Normal si DB pas encore lancée)"
    
    return jsonify({"status": "API Python en ligne", "db_status": db_status})

if __name__ == '__main__':
    logging.info(f"Démarrage de l'API sur le port {PORT}")
    app.run(host='0.0.0.0', port=PORT)
