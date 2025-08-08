# Orange County Pool Services Bot

An AI-assisted SMS & Yelp auto-response bot for Orange County Pool Services.

## Features
- Responds to SMS (via Twilio) and Yelp messages (via Zapier)
- Price ranges and emergency detection
- Test mode for safe testing before going live

## Setup Steps

### 1. GitHub
1. Create a new **public** repo named `orange-county-pool-services-bot`.
2. Upload all files from this package.

### 2. Render (Hosting)
1. Go to [Render](https://render.com) → Sign up → New Web Service.
2. Connect your GitHub account and select this repo.
3. **Start Command:** `gunicorn app:app`
4. Deploy — copy your Render URL (example: `https://ocps-bot.onrender.com`).

### 3. Twilio (SMS)
1. Buy a number on [Twilio](https://twilio.com) with SMS enabled.
2. In your Twilio number settings, under **Messaging → A Message Comes In**, paste your Render URL + `/sms`.

### 4. Zapier (Yelp)
1. Create a Zap: **Yelp for Business → New Message**.
2. Action: **Webhooks by Zapier → POST** to your Render URL + `/sms` with:
   - `Body` = Yelp message text
   - `Yelp` = `true`
3. Action: **Yelp for Business → Send Message Reply** with the text from the bot.

### 5. Test Mode
- In `config.py`, set `TEST_MODE = True` to test without affecting real customers.
- Change to `False` when ready to go live.

## Sample Test Conversation
**Customer:** "My pump is broken"  
**Bot:** "Based on what you’ve shared, most pump jobs run $2,000–$4,000 depending on parts/labor. I can confirm onsite. We can usually get you in same day or next day — what works for you?"
