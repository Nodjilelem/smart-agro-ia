from openai import OpenAI
from config.config import Config

# 🔑 Initialisation OpenAI
client = OpenAI(api_key=Config.OPENAI_API_KEY)


def generate_ai_response(messages):
    """
    Appel à OpenAI (GPT)
    """
    try:
        response = client.chat.completions.create(
            model=Config.MODEL,
            messages=messages,
            temperature=Config.TEMPERATURE,
            max_tokens=Config.MAX_TOKENS
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Erreur IA: {str(e)}"