import wikipedia
import json
import time


def verify_fact(query):
    try:
        for _ in range(3):
            try:
                summary = wikipedia.summary(
                    query,
                    sentences=3,
                    auto_suggest=False
                )

                page = wikipedia.page(
                    query,
                    auto_suggest=False
                )

                return {
                    "status": "Verified",
                    "summary": summary,
                    "url": page.url
                }

            except json.decoder.JSONDecodeError:
                time.sleep(1)

        return {
            "status": "Wikipedia Service Unavailable",
            "summary": "Wikipedia returned an invalid response. Please try again in a few seconds.",
            "url": ""
        }

    except wikipedia.exceptions.PageError:
        return {
            "status": "Not Found",
            "summary": "No Wikipedia page found.",
            "url": ""
        }

    except wikipedia.exceptions.DisambiguationError as e:
        return {
            "status": "Multiple Results Found",
            "summary": ", ".join(e.options[:5]),
            "url": ""
        }

    except Exception as e:
        return {
            "status": "Error",
            "summary": str(e),
            "url": ""
        }