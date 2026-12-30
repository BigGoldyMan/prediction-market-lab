# prediction-market-lab

Small, runnable examples from my build log on prediction markets: one folder per episode.

I'm building a bot that trades prediction-market arbitrage on Kalshi and Polymarket US, and I'm writing up every step as it happens: what worked, what broke, what it cost. These are the toy versions of the ideas in each episode. They are small enough to read in a minute and change in five.

- **Read the series:** [BigGoldyMan on Medium](https://medium.com/@biggoldyman)
- **Get each episode a week early:** [biggoldyman.kit.com](https://biggoldyman.kit.com)

## Episodes

| Folder | Episode | What it shows |
|---|---|---|
| [`ep01/`](ep01/) | The Polymarket Arbitrage Paper Was Right. It Just Wasn't Enough. | Add up every outcome of an event and check for a gap |
| [`ep02/`](ep02/) | The price you see is not the price you pay | Walk the order book and watch the gap shrink as size grows |
| [`ep03/`](ep03/) | Kelly wasn't wrong. My inputs were. | Size with Kelly, watch a hard-coded input ignore the trade, and see the size loop |
| [`ep04/`](ep04/) | The fake arbitrage trap | Check whether "every outcome" is really every outcome: a three-rule safe / review / unsafe classifier |

## Running the examples

Python 3.9 or newer. No packages to install.

```bash
python ep01/check_basket.py
python ep02/walk_asks.py
```

Then change the numbers and run it again. That's the point.

## Not financial advice

These are teaching toys, not a trading system. They ignore fees, order-book depth, partial fills and plenty more. The episodes are about finding out what each simplification costs. Trading prediction markets involves substantial risk.

## License

[MIT](LICENSE)
