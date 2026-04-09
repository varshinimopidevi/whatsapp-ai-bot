# 🚨 AI-Powered WhatsApp Scam & Fake News Guard

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg)](https://fastapi.tiangolo.com/)
[![Render](https://img.shields.io/badge/Deployment-Render-430098.svg)](https://render.com/)

An end-to-end AI solution developed to protect users from the rising wave of misinformation and phishing scams on WhatsApp. This bot uses a **Fine-tuned BERT Transformer** model to analyze messages in real-time and provide instant credibility verdicts.

## 🚀 Live Demo
*Scan the Twilio Sandbox QR code and send a message!*
**Live Webhook URL:** `https://your-render-link-here.onrender.com/whatsapp`

---

## ✨ Key Features
- **Real-time AI Analysis:** Instantly classifies messages into "Real/Safe" or "Fake/Scam" using Natural Language Processing.
- **WhatsApp Integration:** Seamlessly connected via Twilio API for a familiar user experience.
- **Cloud-Native Architecture:** Deployed on **Render** with an automated CI/CD pipeline from GitHub.
- **NoSQL Data Persistence:** Every scan is logged in **MongoDB Atlas** for history and potential model retraining.
- **Secure Secret Management:** Implemented professional environment variable handling for API keys and database credentials.

## 🛠️ Tech Stack
- **Backend:** FastAPI (Python)
- **AI/ML:** Hugging Face Transformers (BERT-Tiny)
- **Database:** MongoDB Atlas (Async Motor Driver)
- **API Integration:** Twilio WhatsApp API
- **Tunneling:** Ngrok (for local testing)
- **Deployment:** Render (Cloud Hosting)

---

## 🏗️ Architecture & Workflow
1. **User** sends a forwarded message to the WhatsApp Bot.
2. **Twilio API** receives the message and triggers a Webhook (FastAPI).
3. **AI Model** (BERT) analyzes the text for scam patterns and misinformation.
4. **MongoDB** logs the sender's ID, message, and the AI's confidence score.
5. **Twilio** delivers the final verdict back to the user with an alert emoji.

---
