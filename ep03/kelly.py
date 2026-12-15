"""Episode 3: Kelly wasn't wrong. My inputs were.

Toy numbers only. Run: python ep03/kelly.py
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ep02"))
from walk_asks import basket_cost  # noqa: E402

books = {
    "Team A": [(0.41, 400), (0.42, 300), (0.45, 2000)],
    "Team B": [(0.27, 250), (0.28, 500), (0.31, 1500)],
    "Team C": [(0.19, 150), (0.21, 400), (0.24, 1000)],
    "Team D": [(0.11, 60),  (0.13, 200), (0.16, 800)],
}


def kelly_fraction(b, p):
    """b: profit margin per $1. p: chance the whole basket fills."""
    if b <= 0:
        return 0.0
    p = min(p, 0.99)
    q = 1 - p
    return max(0.0, (b * p - q) / b * math.sqrt(p))


def kelly_b_equals_one(p):
    """My March 4th 'fix'. It ignores the trade entirely."""
    return max(0.0, 2 * p - 1)


if __name__ == "__main__":
    print("Kelly at three sizes (p = 0.99):")
    for n in (60, 100, 150):
        r = basket_cost(books, n)
        b = r["gap"] / r["cost"]
        print(n, round(b, 4), round(kelly_fraction(b, 0.99), 3))

    print("\nb = 1.0 at p = 0.95:", round(kelly_b_equals_one(0.95), 3))

    print("\nThe loop (half-Kelly, $1,000 bankroll):")
    shares = 60
    for _ in range(4):
        r = basket_cost(books, shares)
        b = r["gap"] / r["cost"]
        f = kelly_fraction(b, 0.99)
        dollars = 0.5 * f * 1000
        print(shares, round(b, 4), round(f, 3), int(dollars / r["cost"]))
        shares = max(int(dollars / r["cost"]), 1)
