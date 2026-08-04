from sqlalchemy import create_engine, Column, Integer, String, Float, JSON, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

DATABASE_URL = "sqlite:///./ai_dashboard.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    model_type = Column(String, nullable=False)
    prediction = Column(String, nullable=False)
    probability = Column(Float, nullable=False)
    confidence = Column(String, nullable=False)
    input_data = Column(JSON, nullable=True)
    feature_scores = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class NlpAnalysis(Base):
    __tablename__ = "nlp_analysis"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    sentiment = Column(String, nullable=False)
    sentiment_score = Column(Float, nullable=False)
    subjectivity = Column(Float, nullable=False, default=0.0)
    classification = Column(String, nullable=False)
    keywords = Column(JSON, nullable=False, default=[])
    created_at = Column(DateTime, default=datetime.utcnow)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    Base.metadata.create_all(bind=engine)
