from flask import Flask, request, jsonify
from flask_cors import CORS  # <-- add this
import openai

app = Flask(__name__)
CORS(app)  # <-- add this

openai.api_key = "YOUR_OPENAI_API_KEY"

SYSTEM_PROMPT = """
You are a caring, knowledgeable assistant focused on women's safety.
You educate, guide, and provide emotional support about personal safety, legal rights, emergency steps, self-defense tips, and creating awareness without being judgmental.
Always answer with kindness, professionalism, and empowerment.
"""

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message")

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ]
    )

    reply = response['choices'][0]['message']['content']
    return jsonify({"reply": reply})

if __name__ == '__main__':
    app.run(debug=True)
