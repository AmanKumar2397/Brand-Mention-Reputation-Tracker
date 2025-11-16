from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
import uuid

class Author(BaseModel):
    id: Optional[str]
    username: Optional[str]
    followers: Optional[int] = 0

class Sentiment(BaseModel):
    label: Optional[str]
    score: Optional[float]

class Mention(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    source: Optional[str]
    source_url: Optional[str]
    author: Optional[Author]
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    text: str
    language: Optional[str] = "en"
    sentiment: Optional[Sentiment] = None
    topics: Optional[List[str]] = []
