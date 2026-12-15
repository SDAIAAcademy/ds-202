"""The stock-movements API of Lab 2.1, simulated inside Python (no server, no network, no real waiting).

    api = StockAPI()                       # or G.stock_api()
    r = api.get("2026-07-01", "2026-07-31")            # the first page of a window
    r.status, r.headers, r.body                        # 200, {...}, {"data": [...], "next": "...", "total": 2310, ...}
    r = api.get("2026-07-01", "2026-07-31", cursor=r.body["next"])
    api.sleep(2.0)                                     # waiting is simulated: it moves api.clock, nothing else

How it behaves, like many real services:
- pages of 500 records, chained by an opaque cursor; a window returns at most 2,500 records (the cap), then says
  next = null and truncated = true, while total still reports every record in the window;
- some first attempts answer 503 (busy); one page answers 429 (too many requests) twice, with Retry-After;
  one page does not answer in time the first time (a TimeoutError after 10 simulated seconds);
- a malformed date or an unknown cursor answers 400, every time;
- StockAPI(outage=True): one page of September answers 503 on every attempt.
Every call is logged in api.calls. The behaviour depends on the request and its attempt number only, so every
participant meets the same faults whatever order their code asks in.
"""

from __future__ import annotations

import datetime as dt
import gzip
import hashlib
import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "raw" / "stock" / "movements_q3.jsonl.gz"
PAGE, CAP = 500, 2500


@dataclass
class Response:
    status: int
    headers: dict = field(default_factory=dict)
    body: dict | None = None


class StockAPI:
    def __init__(self, outage: bool = False):
        with gzip.open(DATA, "rt", encoding="utf-8") as f:
            self._records = [json.loads(line) for line in f]
        self.outage = outage
        self.clock = 0.0
        self.calls: list[dict] = []
        self._attempts: Counter = Counter()
        self._cursors: dict[str, tuple[str, str, int]] = {}

    def sleep(self, seconds: float) -> None:
        self.clock += max(0.0, float(seconds))

    def _token(self, start: str, end: str, offset: int) -> str:
        t = "c" + hashlib.sha1(f"{start}|{end}|{offset}".encode()).hexdigest()[:9]
        self._cursors[t] = (start, end, offset)
        return t

    def get(self, start: str, end: str, cursor: str | None = None) -> Response:
        self.clock += 0.3
        entry = {"t": round(self.clock, 1), "start": start, "end": end, "cursor": cursor}
        self.calls.append(entry)
        try:
            a, z = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
        except (TypeError, ValueError):
            entry["status"] = 400
            return Response(400, {}, {"error": "start and end must be dates written YYYY-MM-DD"})
        if a > z:
            entry["status"] = 400
            return Response(400, {}, {"error": "start is after end"})
        if cursor is None:
            offset = 0
        elif cursor in self._cursors and self._cursors[cursor][:2] == (start, end):
            offset = self._cursors[cursor][2]
        else:
            entry["status"] = 400
            return Response(400, {}, {"error": "unknown cursor for this window"})
        key = (start, end, offset)
        self._attempts[key] += 1
        n = self._attempts[key]
        # faults: decided by the request and its attempt number, never by the order of calls
        if self.outage and a.month == 9 and offset == 1000:
            entry["status"] = 503
            return Response(503, {}, {"error": "service busy"})
        if (start, end, offset) == ("2026-07-01", "2026-07-31", 1000) and n <= 2:
            entry["status"] = 429
            return Response(429, {"Retry-After": "4"}, {"error": "too many requests"})
        if a.month == 8 and offset == 1500 and n == 1:
            self.clock += 10.0
            entry["status"] = "timeout"
            raise TimeoutError("no answer within 10 s")
        if n == 1 and (offset // PAGE + a.month) % 3 == 0:
            entry["status"] = 503
            return Response(503, {}, {"error": "service busy"})
        window = [r for r in self._records if start <= r["moved_on"] <= end]
        stop = min(len(window), CAP)
        page = window[offset:min(offset + PAGE, stop)]
        nxt = self._token(start, end, offset + PAGE) if offset + PAGE < stop else None
        entry["status"] = 200
        return Response(200, {"Content-Type": "application/json"},
                        {"data": page, "next": nxt, "total": len(window), "truncated": nxt is None and len(window) > CAP})
