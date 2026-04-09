from fastapi import FastAPI, Form, Response
from twilio.twiml.messaging_response import MessagingResponse
from model import analyze_news
# We are not importing database here to avoid any delays

app = FastAPI()

@app.get("/")
def home():
    return {"status": "AI Bot is Online"}

@app.post("/whatsapp")
async def handle_whatsapp(From: str = Form(...), Body: str = Form(...)):
    # 1. AI Analysis (This is very fast)
    is_fake, confidence = analyze_news(Body)

    # 2. Create the Response
    if is_fake:
        reply = f"🚨 *VERDICT: FAKE / SCAM*\n\nConfidence: {confidence}%\n\nWarning: This looks like a scam."
    else:
        reply = f"✅ *VERDICT: REAL / SAFE*\n\nConfidence: {confidence}%\n\nThis message seems legitimate."

    # 3. Twilio XML (TwiML) - THIS MUST BE PERFECT
    twilio_resp = MessagingResponse()
    twilio_resp.message(reply)
    
    # 4. Return immediately!
    return Response(content=str(twilio_resp), media_type="application/xml")
