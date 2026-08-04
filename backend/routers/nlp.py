from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db, NlpAnalysis
from models.schemas import NlpInput, NlpResult, NlpHistory
from typing import List
from textblob import TextBlob
import re

router = APIRouter(prefix="/nlp", tags=["nlp"])

SPAM_SIGNALS = ["win", "free", "click here", "limited offer", "act now", "earn money",
                "100%", "guarantee", "urgent", "buy now", "subscribe", "prize", "congratulations"]

STOP_WORDS = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
              "is", "was", "are", "were", "be", "been", "has", "have", "had", "do",
              "does", "did", "it", "its", "of", "that", "this", "with", "from",
              "by", "as", "i", "you", "he", "she", "they", "we", "my", "your", "our"}


def classify_text(text: str, sentiment_score: float, subjectivity: float) -> str:
    lower = text.lower()
    spam_hits = sum(1 for s in SPAM_SIGNALS if s in lower)
    if spam_hits >= 2:
        return "Spam"
    if sentiment_score <= -0.3:
        return "Negative Review"
    if sentiment_score >= 0.3:
        return "Positive Review"
    if "?" in text:
        return "Question"
    if subjectivity > 0.6:
        return "Opinion"
    return "Neutral"


def extract_keywords(text: str) -> List[str]:
    words = re.findall(r'\b[a-z]{4,}\b', text.lower())
    freq: dict = {}
    for w in words:
        if w not in STOP_WORDS:
            freq[w] = freq.get(w, 0) + 1
    sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    return [w for w, _ in sorted_words[:8]]


@router.post("/analyze", response_model=NlpResult)
def analyze_text(data: NlpInput, db: Session = Depends(get_db)):
    blob = TextBlob(data.text)
    sentiment_score = round(float(blob.sentiment.polarity), 3)
    subjectivity = round(float(blob.sentiment.subjectivity), 3)

    if sentiment_score > 0.1:
        sentiment = "Positive"
    elif sentiment_score < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    classification = classify_text(data.text, sentiment_score, subjectivity)
    keywords = extract_keywords(data.text)

    record = NlpAnalysis(
        text=data.text,
        sentiment=sentiment,
        sentiment_score=sentiment_score,
        subjectivity=subjectivity,
        classification=classification,
        keywords=keywords,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return NlpResult(
        id=record.id, sentiment=sentiment, sentiment_score=sentiment_score,
        subjectivity=subjectivity, classification=classification, keywords=keywords
    )


@router.get("/history", response_model=List[NlpHistory])
def get_nlp_history(db: Session = Depends(get_db)):
    return db.query(NlpAnalysis).order_by(NlpAnalysis.created_at.desc()).limit(50).all()
