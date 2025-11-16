# Lightweight sentiment using transformers pipeline (replace with more robust model in prod)
from transformers import pipeline

_sentiment = None

def get_sentiment_pipeline():
    global _sentiment
    if _sentiment is None:
        _sentiment = pipeline("sentiment-analysis")
    return _sentiment

def analyze_text(text: str):
    pipe = get_sentiment_pipeline()
    out = pipe(text[:512])  # truncate to 512 tokens
    # transformers returns label like 'POSITIVE' with score
    label = out[0]['label'].lower()
    score = float(out[0]['score'])
    if 'positive' in label:
        lab = 'positive'
    elif 'negative' in label:
        lab = 'negative'
    else:
        lab = 'neutral'
    return {"label": lab, "score": score}
