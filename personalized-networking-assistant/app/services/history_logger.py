import json
import os

FILE = "app/data/history.json"


def save_history(data):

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
            history = json.load(f)
    except:
        history = []

    history.append(data)

    with open(
        FILE,
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            history,
            f,
            indent=4,
            ensure_ascii=False
        )


def get_history():

    if not os.path.exists(FILE):
        return []

    try:
        with open(
            FILE,
            "r",
            encoding="utf-8"
        ) as f:
            return json.load(f)
    except:
        return []