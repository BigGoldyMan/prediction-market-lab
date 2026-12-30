"""Episode 4: is "every outcome" really every outcome?

A toy safety check. Three rules, three labels: safe, review, unsafe.
These are simple examples, not a complete rulebook.
"""

PLACEHOLDER_NAMES = ("outcome ", "show ", "other slot")


def is_placeholder(name):
    return name.lower().startswith(PLACEHOLDER_NAMES)


def classify(event):
    """Return (label, reason) for one event."""
    question = event["question"].lower()
    real = [o for o in event["outcomes"] if not is_placeholder(o["name"])]

    # Rule 1: open-ended questions have no complete list.
    if any(w in question for w in ("next", "who will", "which company")):
        return "unsafe", "open-ended question: the list can't be complete"

    # Rule 2: a ranking decided in the future can be won by something
    # that isn't listed yet (a song not released, a show not out).
    if event.get("ranking_ends_in_days", 0) > 0 and not event.get("has_other"):
        return "review", "future ranking with no 'Other' outcome"

    # Rule 3: deadline ladders ("by July", "by December") overlap.
    if sum("by " in o["name"].lower() for o in real) > 1:
        return "unsafe", "outcomes overlap: one result can win several"

    return "safe", f"{len(real)} real outcomes, list looks complete"


def basket(event):
    real = [o for o in event["outcomes"] if not is_placeholder(o["name"])]
    return sum(o["ask"] for o in event["outcomes"]), sum(o["ask"] for o in real)


events = [
    {
        "question": "Most-streamed song on Spotify this year?",
        "ranking_ends_in_days": 120,
        "outcomes": [{"name": "Song A", "ask": 0.48},
                     {"name": "Song B", "ask": 0.27},
                     {"name": "Song C", "ask": 0.15}],
    },
    {
        "question": "Who wins the election?",
        "outcomes": [{"name": "Candidate X", "ask": 0.55},
                     {"name": "Candidate Y", "ask": 0.43},
                     {"name": "Outcome 3", "ask": 0.001},
                     {"name": "Outcome 4", "ask": 0.001}],
    },
    {
        "question": "When does the bill pass?",
        "outcomes": [{"name": "By July", "ask": 0.30},
                     {"name": "By December", "ask": 0.55}],
    },
]

if __name__ == "__main__":
    for e in events:
        label, reason = classify(e)
        listed, real = basket(e)
        print(f"{e['question']}")
        print(f"  basket {listed:.3f} (real outcomes {real:.2f})  ->  {label}: {reason}")
