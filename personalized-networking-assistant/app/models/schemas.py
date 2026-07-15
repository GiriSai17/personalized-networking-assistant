from pydantic import BaseModel
from typing import List, Optional


class EventRequest(BaseModel):
    bio: Optional[str] = ""
    event_description: str
    interests: List[str] = []


class FactRequest(BaseModel):
    query: str


class FeedbackRequest(BaseModel):
    event: str
    rating: int
    comments: Optional[str] = ""