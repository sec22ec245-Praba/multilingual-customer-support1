from flask import Flask, request, jsonify
from db import save_message, get_conversation
from nlu import analyze_intent, generate_response, analyze_sentiment, predict_satisfaction
from stt_tts import speech_to_text
import os

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_id = data.get("user_id")
    message = data.get("message")

    intent = analyze_intent(message)
    sentiment = analyze_sentiment(message)
    reply = generate_response(message, intent)
    satisfaction = predict_satisfaction(reply)

    save_message(user_id, message, reply, intent, sentiment, satisfaction)
    return jsonify({"reply": reply, "intent": intent, "sentiment": sentiment, "satisfaction": satisfaction})

@app.route("/voice", methods=["POST"])
def voice():
    file = request.files["file"]
    text = speech_to_text(file)
    return jsonify({"text": text})

@app.route("/history/<user_id>", methods=["GET"])
def history(user_id):
    messages = get_conversation(user_id)
    return jsonify(messages)

if __name__ == "__main__":
    app.run(debug=True)
