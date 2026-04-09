from transformers import pipeline

# This model is very small (only 15MB) and great for detecting scams
print("Loading Tiny AI Model... This will be much faster.")
classifier = pipeline("text-classification", model="mrm8488/bert-tiny-finetuned-sms-spam-detection")

def analyze_news(text: str):
    result = classifier(text[:512])[0]
    
    # LABEL_1 is usually 'spam/scam', LABEL_0 is 'ham/real'
    is_fake = True if result['label'] == 'LABEL_1' else False
    confidence = round(result['score'] * 100, 2)
    
    return is_fake, confidence
