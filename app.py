import os
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from openai import OpenAI
import pymongo
from dotenv import load_dotenv

# Load API keys from .env file
load_dotenv()

# OpenAI setup
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# MongoDB setup
mongo_uri = os.getenv("MONGO_URI")
try:
    mongo_client = pymongo.MongoClient(mongo_uri)
    db = mongo_client["chatbot"]
    collection = db["messages"]
    mongo_ready = True
except Exception as e:
    print(f"❌ MongoDB connection failed: {e}")
    mongo_ready = False

# Flask app setup
app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    incoming_msg = request.values.get("Body", "").strip()
    sender = request.values.get("From", "")

    print(f"📩 Message from {sender}: {incoming_msg}")

    # GPT response
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": incoming_msg}
            ]
        )
        reply = response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ OpenAI error: {e}")
        reply = "Sorry, something went wrong while generating a response."

    # Save to MongoDB
    if mongo_ready:
        try:
            collection.insert_one({
                "from": sender,
                "message": incoming_msg,
                "reply": reply
            })
        except Exception as e:
            print(f"❌ MongoDB write error: {e}")

    # Send reply to WhatsApp
    twilio_resp = MessagingResponse()
    twilio_resp.message(reply)
    return str(twilio_resp)

if __name__ == "__main__":
    print("🚀 Flask with GPT + MongoDB is running...")
    app.run(debug=True)
