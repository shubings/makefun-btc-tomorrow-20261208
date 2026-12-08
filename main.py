"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.
Competition: u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94
The program writes tomorrow's BTC call into entry.txt.
"""

from os import environ
from pathlib import Path

# A committed call: a price, the catalyst behind it, and an exact
# invalidation band where the call is dead.
ENTRY_TEXT = "BTC tomorrow closes near $108,750: steady ETF inflows bid every dip while US desks fade the first pump, so the close lands mid-range with volatility asleep. Invalidation: a 4-hour close above $112,000 or below $104,500 kills the call.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
