# quote-streamer

A small terminal tool that watches a live stock quote on TradingView and prints each price tick to the console — green when it moves up, red when it moves down.

Originally written in 2021 to keep an eye on the S&P 500 (SPX) without a browser tab open, then revived and fixed in 2026 after a computer migration and a few years of TradingView/Chrome/Selenium changes.

## How it works

- Launches a Chrome window (via Selenium) to `https://www.tradingview.com/symbols/SPX/`.
- Polls the page once a second for the element carrying the current price (`span.js-symbol-last` — a TradingView-maintained hook class, chosen because it's more likely to survive their frequent redesigns than an auto-generated CSS class).
- Whenever the price changes, prints it with a timestamp, colored green if it went up or red if it went down since the last printed tick.

## Requirements

- Python 3.9+
- Google Chrome installed
- `pip install -r requirements.txt`

Selenium 4's built-in Selenium Manager automatically downloads a `chromedriver` matching your installed Chrome version — no manual driver setup needed.

## Usage

```bash
python main_streamer.py
```

A Chrome window opens and the terminal starts printing quotes as they change. Stop with Ctrl+C.

To track a different symbol, change the URL passed to `browser.get(...)` — any TradingView symbol page (e.g. `.../symbols/AAPL/`) works the same way.

## Project structure

| File | Purpose |
|---|---|
| `main_streamer.py` | The working entry point. |
| `no_error_streamer.py` | An earlier draft kept for reference. It wraps the polling loop in a bare `try/except: pass`, so it fails silently rather than crashing — useful context for why `main_streamer.py` doesn't do the same, but not something you should actually run (it still targets a page element that no longer exists after TradingView's redesign). |
| `requirements.txt` | The two runtime dependencies: Selenium and Colorama. |

## Known limitations

- **Scraping is inherently fragile.** This relies on TradingView's current page structure. If they redesign the page again, the selector may need updating.
- **No error handling or reconnect logic.** If the page fails to load or the element genuinely disappears, `main_streamer.py` will raise and exit rather than retry.
- This is a personal read-only monitoring tool, not a trading system — it only watches and prints, it never places any orders.
