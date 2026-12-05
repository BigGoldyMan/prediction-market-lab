"""Episode 1: add up every outcome of an event and look for a gap.

If exactly one outcome of an event wins, one YES share of every outcome
pays exactly $1. If buying the whole basket costs less than $1, the
difference is profit, no forecasting needed.

This is the simplest possible version. It assumes a lot. Episode 1's
exercise is to write down everything it assumes.
"""


def check_basket(asks):
    """asks: best ask price for YES on every outcome of one event."""
    cost = sum(asks.values())
    gap = 1.0 - cost
    return {"cost": round(cost, 4), "gap": round(gap, 4), "arb": gap > 0}


if __name__ == "__main__":
    event = {"Team A": 0.41, "Team B": 0.27, "Team C": 0.19, "Team D": 0.11}
    print(check_basket(event))
    # {'cost': 0.98, 'gap': 0.02, 'arb': True}

    # Now move one price by three cents:
    event["Team D"] = 0.14
    print(check_basket(event))
    # {'cost': 1.01, 'gap': -0.01, 'arb': False}

    # Your turn: nudge each price up or down by a cent or two,
    # rerun, and watch the verdict flip.
