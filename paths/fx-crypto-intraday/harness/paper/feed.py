"""Bar feeds. A Bar is a CLOSED 1-minute candle; ts is the open time in ms since epoch (UTC)."""
import csv, json, time, urllib.parse, urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Bar:
    ts: int
    o: float
    h: float
    l: float
    c: float
    v: float = 0.0


def _ms(s: str) -> int:
    return int(datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc).timestamp() * 1000)


class ReplayFeed:
    """Replays a CSV with columns ts,open,high,low,close,volume (as in data/BTCUSDT_1m.csv). Missing bars are skipped, not filled."""

    def __init__(self, path, start=None, end=None, limit=None):
        self.path, self.start, self.end, self.limit = path, start, end, limit

    def __iter__(self):
        lo = _ms(self.start) if self.start else None
        hi = _ms(self.end) if self.end else None
        n = 0
        with open(self.path, newline="") as f:
            for r in csv.DictReader(f):
                t = _ms(r["ts"])
                if lo is not None and t < lo:
                    continue
                if hi is not None and t >= hi:
                    break
                yield Bar(t, float(r["open"]), float(r["high"]), float(r["low"]), float(r["close"]), float(r.get("volume", 0) or 0))
                n += 1
                if self.limit and n >= self.limit:
                    break


class LiveFeed:
    """Polls Binance public klines (no API key, read-only). Returns only bars whose close time has passed."""

    def __init__(self, symbol="BTCUSDT", base="https://data-api.binance.vision", timeout=10):
        self.symbol, self.base, self.timeout = symbol, base.rstrip("/"), timeout

    def fetch_closed(self, since_ms=None, limit=1000):
        q = {"symbol": self.symbol, "interval": "1m", "limit": limit}
        if since_ms is not None:
            q["startTime"] = int(since_ms)
        url = f"{self.base}/api/v3/klines?{urllib.parse.urlencode(q)}"
        last = None
        for attempt in range(3):
            try:
                with urllib.request.urlopen(url, timeout=self.timeout) as r:
                    rows = json.load(r)
                break
            except Exception as e:  # network error: retry, then give up with the error
                last = e
                time.sleep(1 + attempt)
        else:
            raise ConnectionError(f"klines fetch failed: {last}")
        now = int(time.time() * 1000)
        return [Bar(int(k[0]), float(k[1]), float(k[2]), float(k[3]), float(k[4]), float(k[5])) for k in rows if int(k[6]) < now]
