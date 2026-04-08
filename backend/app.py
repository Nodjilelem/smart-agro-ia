from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# 🔐 Charger les variables d'environnement
load_dotenv()

# 📦 Import du modèle IA
from models.agro_model import get_ai_response

app = Flask(__name__)
CORS(app)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"error": "Message vide"}), 400

    # 🧠 Appel à ton IA
    answer = get_ai_response(user_message)

    return jsonify({"answer": answer})


@app.route("/")
def home():
    return jsonify({"message": "SMART AGRO IA API fonctionne 🚀"})


if __name__ == "__main__":
    app.run(debug=True, port=5001)  # ← ici on définit le port explicitement