import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def analyze_intent(message):
    return "general_query"

def analyze_sentiment(message):
    return "neutral"

def generate_response(message, intent):
    prompt = f"Customer asked: {message}\nGenerate a polite helpful answer:"
    response = openai.Completion.create(
        engine="text-davinci-003", prompt=prompt, max_tokens=100
    )
    return response.choices[0].text.strip()

def predict_satisfaction(reply):
    return "likely_satisfied"
