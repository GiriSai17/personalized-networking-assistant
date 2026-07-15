from app.services.fact_checker import verify_fact


def test_fact_found():
    result = verify_fact(
        "Artificial intelligence"
    )

    assert result["status"] == "Verified"
    assert result["summary"] != ""


def test_fact_not_found():
    result = verify_fact(
        "xyzabcunknown123456"
    )

    assert result["status"] == "Not Found"