from transformers import pipeline

# This will download the model (~200MB) the very first time you run it
print("Loading AI Model... Please wait.")
classifier = pipeline("text-classification", model="mrm8488/bert-tiny-finetuned-fake-news-detection")

def analyze_news(text: str):
    # The model processes the text
    result = classifier(text[:512])[0]
    
    # LABEL_0 is Real, LABEL_1 is Fake
    is_fake = True if result['label'] == 'LABEL_1' else False
    confidence = round(result['score'] * 100, 2)
    
    return is_fake, confidence