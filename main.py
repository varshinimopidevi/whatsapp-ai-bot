from fastapi import FastAPI, Form, Response
from twilio.twiml.messaging_response import MessagingResponse
from model import analyze_news
from database import db

app = FastAPI()

@app.post("/whatsapp")
async def handle_whatsapp(From: str = Form(...), Body: str = Form(...)):
    print(f"\n--- Incoming Message from {From} ---")
    
    # 1. AI Analysis (This works without database)
    is_fake, confidence = analyze_news(Body)
    print(f"AI Result: {'FAKE' if is_fake else 'REAL'}")

    # 2. Save to Database (If this fails, we just print a warning and continue)
    try:
        await db.log_result(From, Body, "Fake" if is_fake else "Real", confidence)
        print("✅ Logged to MongoDB")
    except Exception as e:
        print(f"⚠️ Database Log Failed: {e}")

    # 3. Prepare the Reply
    if is_fake:
        reply = f"🚨 *VERDICT: FAKE / SCAM*\n\nConfidence: {confidence}%\n\nBe careful! This message looks suspicious."
    else:
        reply = f"✅ *VERDICT: REAL / SAFE*\n\nConfidence: {confidence}%\n\nThis message appears legitimate."

    # 4. Send back to Twilio
    twilio_resp = MessagingResponse()
    twilio_resp.message(reply)
    
    print("Sending reply to WhatsApp... ✅")
    return Response(content=str(twilio_resp), media_type="application/xml")