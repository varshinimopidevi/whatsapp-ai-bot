import os
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime

class Database:
    def __init__(self):
        # We are putting the link directly here to fix the localhost error
        self.url = "mongodb+srv://varshinimopidevi:%40Varshi04..@cluster0.k92xtzu.mongodb.net/?retryWrites=true&w=majority&tlsAllowInvalidCertificates=true"
        
        print("--- Attempting to connect to MongoDB Atlas ---")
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
        # This will now save to the cloud instead of localhost
        await self.logs.insert_one(document)
        print("✅ Data successfully saved to MongoDB Atlas!")

db = Database()