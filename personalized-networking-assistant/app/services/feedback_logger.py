import json
import os
from datetime import datetime

FILE = "app/data/feedback.json"


def save_feedback(data):

    if not os.path.exists(FILE):
        with open(
            FILE,
            "w",
            encoding="utf-8"
        ) as f:
            json.dump([], f)

    try:
        with open(
            FILE,
            "r",
            encoding="utf-8"
        ) as f:
            feedback = json.load(f)
    except:
        feedback = []

    data["timestamp"] = datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )

    feedback.append(data)

    with open(
        FILE,
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            feedback,
            f,
            indent=4,
            ensure_ascii=False
        )