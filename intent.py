
def detect_intent(question):
    """
    Identify what kind of help the student is requesting.
    Returns the name of the appropriate tutoring function.
    """

    text = question.lower()

    if any(word in text for word in [
        "debug", "error", "fix", "broken", "wrong", "bug"
    ]):
        return "debug"

    elif any(word in text for word in [
        "exercise", "practice", "challenge", "quiz", "problem"
    ]):
        return "exercise"

    elif any(word in text for word in [
        "review", "feedback", "check my", "grade", "evaluate"
    ]):
        return "feedback"

    elif any(word in text for word in [
        "example", "show me", "demonstrate", "write code"
    ]):
        return "example"

    else:
        return "concept"
