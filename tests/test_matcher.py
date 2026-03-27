from matcher import calculate_score, filter_by_level, get_top_matches

def test_calculate_score():
    session = {"course": "Math", "level": "Beginner", "mode": "Online"}
    prefs = {"course": "Math", "level": "Beginner", "mode": "Online"}
    assert calculate_score(session, prefs) == 10

def test_filter_by_level():
    sessions = [{"level": "Beginner"}, {"level": "Advanced"}]
    result = filter_by_level(sessions, "Beginner")
    assert len(result) == 1

def test_get_top_matches():
    matches = [{"score": 1}, {"score": 5}, {"score": 3}]
    top = get_top_matches(matches, limit=2)
    assert top[0]["score"] == 5
    assert len(top) == 2
