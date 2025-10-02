from pymongo import MongoClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client["customer_support"]

def save_message(user_id, user_msg, bot_reply, intent, sentiment, satisfaction):
    db.conversations.insert_one({
        "user_id": user_id,
        "user_msg": user_msg,
        "bot_reply": bot_reply,
        "intent": intent,
        "sentiment": sentiment,
        "satisfaction": satisfaction
    })

def get_conversation(user_id):
    return list(db.conversations.find({"user_id": user_id}, {"_id": 0}))
