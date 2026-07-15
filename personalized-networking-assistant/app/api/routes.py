from fastapi import APIRouter
from datetime import datetime
import json
import os


from app.models.schemas import (
    EventRequest,
    FactRequest,
    FeedbackRequest
)

from app.services.event_analyzer import analyze_event
from app.services.conversation_generator import generate_starters
from app.services.fact_checker import verify_fact
from app.services.history_logger import (
    save_history,
    get_history
)
from app.services.feedback_logger import (
    save_feedback
)

router = APIRouter()


@router.post("/analyze-event")
def analyze(req: EventRequest):
    return {
        "themes": analyze_event(
            req.event_description
        )
    }


@router.post("/generate-conversation")
def generate(req: EventRequest):

    themes = analyze_event(
        req.event_description
    )

    starters = generate_starters(
        themes,
        req.interests,
        req.bio
    )

    data = {
        "timestamp": datetime.now().strftime(
            "%d-%m-%Y %I:%M %p"
        ),
        "bio": req.bio,
        "interests": req.interests,
        "event": req.event_description,
        "themes": themes,
        "starters": starters
    }

    save_history(data)

    return data


@router.post("/fact-check")
def fact_check(req: FactRequest):
    return verify_fact(req.query)


@router.get("/history")
def history():
    return get_history()


@router.post("/feedback")
def feedback(data: FeedbackRequest):

    feedback_data = data.model_dump()

    feedback_data["timestamp"] = datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )

    save_feedback(feedback_data)

    return {
        "message": "Feedback saved successfully"
    }


@router.get("/feedback-history")
def feedback_history():

    file_path = "app/data/feedback.json"

    if not os.path.exists(file_path):
        return []

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as f:
        return json.load(f)