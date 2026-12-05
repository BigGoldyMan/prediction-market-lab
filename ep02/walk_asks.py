"""Episode 2: the price you see is not the price you pay.

The best ask only covers the shares sitting at that price. Buy more and
you walk up the order book, paying more for each level. A basket that
looks like a gap at the top of the book can disappear a few hundred
shares in.
"""


def walk_asks(levels, shares):
    """levels: (price, size) asks, best first. Returns the average price paid for `shares`."""
    remaining, cost = shares, 0.0
    for price, size in levels:
        take = min(size, remaining)
        cost += take * price
        remaining -= take
        if remaining <= 0:
            return round(cost / shares, 4)
    return None  # the book ran out


def basket_cost(books, shares):
    """Cost per basket of buying `shares` of every outcome."""
    prices = {name: walk_asks(levels, shares) for name, levels in books.items()}
    if None in prices.values():
        return {"shares": shares, "cost": None, "gap": None,
                "short": [n for n, p in prices.items() if p is None]}
    cost = round(sum(prices.values()), 4)
    return {"shares": shares, "cost": cost, "gap": round(1 - cost, 4)}


if __name__ == "__main__":
    # Same four-team event as Episode 1, now with real depth behind each price.
    books = {
        "Team A": [(0.41, 400), (0.42, 300), (0.45, 2000)],
        "Team B": [(0.27, 250), (0.28, 500), (0.31, 1500)],
        "Team C": [(0.19, 150), (0.21, 400), (0.24, 1000)],
        "Team D": [(0.11, 60), (0.13, 200), (0.16, 800)],
    }

    for n in (10, 60, 100, 200, 500):
        print(basket_cost(books, n))

    # Ask for more than the book holds:
    print(basket_cost(books, 3000))
