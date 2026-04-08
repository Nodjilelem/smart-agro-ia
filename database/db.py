# backend/database/db.py
import sqlite3
from pathlib import Path

# Chemin vers le fichier SQLite
DB_FILE = Path(__file__).parent / "smart_agro.db"

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # Pour obtenir des dictionnaires
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    # Exemple : table des questions-réponses
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT NOT NULL,
        ai_response TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Base de données initialisée ✅")