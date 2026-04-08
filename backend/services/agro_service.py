import json

# 📂 Charger les données agricoles
with open("data/agro_data.json", "r", encoding="utf-8") as f:
    agro_data = json.load(f)


def get_agro_context():
    """
    Retourne les connaissances agricoles
    """
    return "\n".join([f"- {item}" for item in agro_data.get("connaissances", [])])


def detect_crop_type(user_message):
    """
    Détecte la culture mentionnée
    """
    crops = ["maïs", "mil", "sorgho", "riz", "arachide", "coton"]

    for crop in crops:
        if crop.lower() in user_message.lower():
            return crop

    return None


def build_agro_prompt(user_message):
    """
    Construit un prompt intelligent
    """
    context = get_agro_context()
    crop = detect_crop_type(user_message)

    crop_info = f"La culture concernée est : {crop}." if crop else ""

    prompt = f"""
Tu es un expert agricole spécialisé au Tchad.

Contexte agricole local :
{context}

{crop_info}

Question de l'utilisateur :
{user_message}

Donne une réponse :
- claire
- pratique
- adaptée au climat du Tchad
- avec conseils concrets
"""
    return prompt