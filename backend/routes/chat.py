@app.route("/chat", methods=["POST"])
def chat():
    try:
        # 📥 Récupérer les données envoyées par le frontend
        data = request.get_json()
        user_message = data.get("message", "")

        # ❌ Vérification
        if not user_message:
            return jsonify({"error": "Message vide"}), 400

        # 🧠 Appel à ton modèle IA
        answer = get_ai_response(user_message)

        # 📤 Retour de la réponse
        return jsonify({
            "success": True,
            "message": user_message,
            "answer": answer
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500