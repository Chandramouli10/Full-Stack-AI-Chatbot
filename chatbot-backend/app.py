from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

API_URL = "https://openrouter.ai/api/v1/chat/completions"

OPENROUTER_API_KEY = "Enter your OpenRouter API key here"

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json",
    "HTTP-Referer": "http://localhost:4200",
    "X-Title": "Chatbot"
}

MODEL_NAME = "mistralai/mistral-7b-instruct"


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(force=True)
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"reply": "Please type a message"}), 400

        payload = {
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are a friendly chatbot. "
                        "Reply briefly and conversationally. "
                        "Do not include code, tutorials, or explanations unless asked."
                    )
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "temperature": 0.6,
            "max_tokens": 80
        }

        response = requests.post(
            API_URL,
            headers=HEADERS,
            json=payload,
            timeout=30
        )

        result = response.json()
        raw_reply = result["choices"][0]["message"]["content"]
        bot_reply = (
            raw_reply.replace("<s>", "")
              .replace("</s>", "")
              .strip()
        )

        return jsonify({"reply": bot_reply})

    except Exception as e:
        print("SERVER ERROR:", repr(e))
        return jsonify({"reply": "Internal server error"}), 500



if __name__ == "__main__":
    app.run(debug=True)
