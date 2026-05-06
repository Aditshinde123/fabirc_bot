from flask import Flask, request
import requests
from pyngrok import ngrok

app = Flask(__name__)

ACCESS_TOKEN = "EAAYAu1I8T2QBRRc82N1lOwXtQ4GTyHPSWZCfraD1ByJuymj2Lf4ovEnTZANSoZBJKXNcq6kP9sWC2q4TlAvyfx4y7vgt9td4eSA69aWxZBTgVRWF4r5OzWZAh5fpLfvhdIkZABG4InGasXfzsYFG8IXmxTsO8wAvTJSzZBSux54KyhL4KQpOPLmBtuQSqZB97BKFVWyUzbZCBi9GNeZAa5nabOM4Oz2CgN9C72pv22BXxKOQoCgQKQKDEfnSwZANLkZBZAEiSWHcBYh9Mr4tovFp4vGJJ"
PHONE_NUMBER_ID = "1113066695222946"
VERIFY_TOKEN = "mytoken123"

# =========================
# GLOBAL PDF MEDIA ID
# =========================
PDF_MEDIA_ID = "973236461863206"


# =========================
# WEBHOOK VERIFY (GET)
# =========================
@app.route("/webhook", methods=["GET"])
def verify():
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if token == VERIFY_TOKEN:
        return challenge
    return "Verification failed", 403


# =========================
# RECEIVE MESSAGES (POST)
# =========================
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    try:
        value = data["entry"][0]["changes"][0]["value"]

        messages = value.get("messages")

        if not messages:
            print("📌 Status update ignored")
            return "ok", 200

        message = messages[0]
        text = message.get("text", {}).get("body", "").strip()
        sender = message["from"]

        print("Received:", text)

        # =========================
        # BOT LOGIC
        # =========================
        if text == "Hi" or text == "hi":
          send_message(sender, 
    "Hi 👋 How are you?\n\n"
    "How can I help you today?\n\n"
    "👉 Press *1* to get today's report 📄"
)
            
        elif text == "1":
          send_pdf(sender, PDF_MEDIA_ID)
        else:
          send_message(sender, 
    "Hi 👋 How are you?\n\n"
    "How can I help you today?\n\n"
    "👉 Press *1* to get today's report 📄"
)

    except Exception as e:
        print("Error:", e)

    return "ok", 200


# =========================
# SEND TEXT MESSAGE
# =========================
def send_message(to, msg):
    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": msg}
    }

    requests.post(url, headers=headers, json=payload)


# =========================
# SEND PDF USING MEDIA ID
# =========================
def send_pdf(to, media_id):
    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "document",
        "document": {
            "id": media_id,
            "filename": "Report.pdf",
            "caption": "📄 Here is your requested PDF"
        }
    }

    requests.post(url, headers=headers, json=payload)


# =========================
# START SERVER + NGROK
# =========================
if __name__ == "__main__":
    public_url = ngrok.connect(5000)
    print(" Public URL:", public_url)
    print(" Server running...")

    app.run(port=5000)