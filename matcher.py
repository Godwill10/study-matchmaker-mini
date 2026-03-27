def calculate_score(session, preferences):
    score = 0

    if session["course"].lower() == preferences["course"].lower():
        score += 5

    if session["level"] == preferences["level"]:
        score += 3

    if session["mode"] == preferences["mode"]:
        score += 2

    return score


def filter_by_level(sessions, level):
    return [s for s in sessions if s["level"] == level]


def filter_by_mode(sessions, mode):
    return [s for s in sessions if s["mode"] == mode]


def match_sessions(sessions, preferences):
    results = []

    for session in sessions:
        score = calculate_score(session, preferences)
        if score > 0:
            results.append({
                "session": session,
                "score": score
            })

    return results


def get_top_matches(matches, limit=3):
    return sorted(matches, key=lambda x: x["score"], reverse=True)[:limit]
