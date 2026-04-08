def get_ai_response(message):
    message = message.lower()

    if "sec" in message and "forte" in message:
        return "🌱 Le maïs et le sorgho sont recommandés au Tchad."

    elif "humide" in message:
        return "🌾 Le riz est recommandé."

    else:
        return "🌿 Essayez le mil ou l’arachide."