from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import config

app = Flask(__name__)

def check_emergency(text):
    return any(word in text.lower() for word in config.EMERGENCY_KEYWORDS)

def get_next_available_slot():
    return "We can usually get you in same day or next day — what works for you?"

@app.route("/sms", methods=['POST'])
def sms_reply():
    incoming_msg = request.values.get('Body', '').strip()
    yelp_mode = request.values.get('Yelp', '').lower() == 'true'

    if config.TEST_MODE:
        print(f"[TEST MODE] Incoming message: {incoming_msg} (Yelp Mode: {yelp_mode})")

    if check_emergency(incoming_msg):
        reply = "Got it — let’s treat this as urgent. Can you send me a close-up of the equipment? I’ll bump you to the next available urgent slot."
    else:
        for service, price in config.PRICE_RANGES.items():
            if service in incoming_msg.lower():
                reply = f"Based on what you’ve shared, most {service} jobs run {price} depending on parts/labor. I can confirm onsite. {get_next_available_slot()}"
                break
        else:
            if len(incoming_msg.split()) < 3:
                reply = f"Hi, this is Jake with {config.BUSINESS_NAME}. What city are you in and what’s going on with your pool (repair, cleaning, inspection)? Photos help me quote and schedule."
            else:
                reply = get_next_available_slot()

    if yelp_mode:
        return reply

    resp = MessagingResponse()
    resp.message(reply)
    return str(resp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
