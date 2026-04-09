import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

class Database:
    def __init__(self):
        # Professional way: Get the link from an environment variable
        self.url = os.getenv("MONGO_URL")
        
        if not self.url:
            print("⚠️ WARNING: MONGO_URL not found. Using localhost (Local development only).")
            self.url = "mongodb://localhost:27017"

        self.client = AsyncIOMotorClient(self.url)
        self.db = self.client.detector_db
        self.logs = self.db.scan_logs

    async def log_result(self, phone: str, message: str, verdict: str, score: float):
        document = {
            "phone": phone,
            "message": message,
            "verdict": verdict,
            "confidence": f"{score}%",
            "timestamp": datetime.now()
        }
        try:
            await self.logs.insert_one(document)
            print("✅ Logged to MongoDB")
        except Exception as e:
            print(f"⚠️ Database Error: {e}")

db = Database()
