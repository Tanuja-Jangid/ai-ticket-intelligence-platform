import re
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "sample_tickets.csv"

POSITIVE = {"thanks", "thank", "great", "good", "resolved", "happy", "excellent", "working", "appreciate"}
NEGATIVE = {"error", "failed", "fail", "angry", "urgent", "issue", "problem", "down", "not working", "crash", "blocked", "refund", "delay", "slow", "cannot"}
HIGH_WORDS = {"urgent", "down", "blocked", "payment failed", "security", "cannot login", "production", "refund"}

class TicketAI:
    def __init__(self):
        df = pd.read_csv(DATA_PATH)
        self.pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2))),
            ("clf", MultinomialNB())
        ])
        self.pipeline.fit((df["subject"] + " " + df["message"]).tolist(), df["category"].tolist())

    def predict_category(self, subject: str, message: str):
        text = subject + " " + message
        category = self.pipeline.predict([text])[0]
        probs = self.pipeline.predict_proba([text])[0]
        confidence = round(float(max(probs)), 2)
        return category, confidence

    def sentiment(self, text: str) -> str:
        t = text.lower()
        score = sum(1 for w in POSITIVE if w in t) - sum(1 for w in NEGATIVE if w in t)
        if score > 0:
            return "Positive"
        if score < 0:
            return "Negative"
        return "Neutral"

    def priority(self, text: str, sentiment: str) -> str:
        t = text.lower()
        if any(w in t for w in HIGH_WORDS) or sentiment == "Negative" and len(t) > 160:
            return "High"
        if sentiment == "Negative":
            return "Medium"
        return "Low"

    def summarize(self, subject: str, message: str) -> str:
        clean = re.sub(r"\s+", " ", message).strip()
        first = clean.split(".")[0]
        return f"{subject}: {first[:160]}"

    def reply(self, customer: str, category: str, priority: str) -> str:
        sla = "within 2 hours" if priority == "High" else "within 1 business day"
        return (
            f"Hi {customer}, thanks for reaching out. I understand this is related to {category.lower()}. "
            f"I have marked it as {priority.lower()} priority and our team will review it {sla}. "
            "Please share any screenshots or error messages if available."
        )
