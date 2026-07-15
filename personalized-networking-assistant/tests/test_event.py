from app.services.event_analyzer import analyze_event


def test_ai_theme_detection():
    result = analyze_event(
        "AI and healthcare innovation conference"
    )

    assert isinstance(result, list)
    assert len(result) > 0

    # At least one theme should mention AI or healthcare
    assert any(
        "artificial" in x.lower()
        or "health" in x.lower()
        or "medical" in x.lower()
        for x in result
    )


def test_default_theme():
    result = analyze_event(
        "Future random meetup"
    )

    assert isinstance(result, list)
    assert len(result) > 0