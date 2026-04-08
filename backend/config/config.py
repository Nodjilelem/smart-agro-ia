import os
from dotenv import load_dotenv

# Charger les variables d'environnement (.env)
load_dotenv()

class Config:
    # 🔐 Clé OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    # 🌍 Mode application
    DEBUG = True

    # 🔌 Port du serveur
    PORT = 5000

    # 🌐 URL frontend (React)
    FRONTEND_URL = "http://localhost:3000"

    # 🤖 Modèle IA
    MODEL = "gpt-4o-mini"

    # 🌡️ Paramètres IA
    TEMPERATURE = 0.7
    MAX_TOKENS = 1000