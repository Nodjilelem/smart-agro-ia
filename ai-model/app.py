from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)  # 🔥 Permet à React de communiquer avec Flask

# Charger le modèle et les encodeurs
model = joblib.load("model_agri.pkl")
le_sol = joblib.load("le_sol.pkl")
le_pluie = joblib.load("le_pluie.pkl")
le_culture = joblib.load("le_culture.pkl")


@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        # Vérification des données
        if not data:
            return jsonify({"error": "Aucune donnée reçue"}), 400

        sol = data.get("sol")
        pluie = data.get("pluie")
        temperature = data.get("temperature")

        if sol is None or pluie is None or temperature is None:
            return jsonify({"error": "Champs manquants"}), 400

        temperature = float(temperature)

        # Encoder les données
        sol_encoded = le_sol.transform([sol])[0]
        pluie_encoded = le_pluie.transform([pluie])[0]

        # Créer le tableau
        X = np.array([[sol_encoded, pluie_encoded, temperature]])

        # Prédiction
        prediction_encoded = model.predict(X)[0]

        # Décodage
        prediction = le_culture.inverse_transform([prediction_encoded])[0]

        return jsonify({
            "message": f"La meilleure culture est : {prediction} 🌱"
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)