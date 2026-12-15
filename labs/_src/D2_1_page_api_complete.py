# %% [markdown]
# # Lab 2.1 · A complete extract, or a loud failure
#
# Day 2 · Session 1 (Paginated APIs, retries and complete extracts) · 25 min.
#
# The network's warehouse system lends its stock movements through an API: pages of 500 records, chained by a
# cursor. The service is busy at times, it limits how fast you may ask, and it returns at most 2,500 records for
# one query. You read the third quarter of 2026 from it and prove the extract is complete, or stop the run and
# tell a person. Nothing is sent over a network: the API is simulated in `stock_api.py`, and waiting is simulated
# too, so a retry costs no real time.
#
# **AI-off** for the first attempt at the retry function.
#
# **Reference state.** `G.stock_api()`: a fresh API. `G.stock_api(outage=True)`: the same API on a bad night.
#
# **Tasks**
# - [ ] 1 · Chain the cursors and run the four checks (6')
# - [ ] 2 · A retry policy: what to retry, how long to wait, when to stop (7')
# - [ ] 3 · The quarter comes back short: find the cap and split the window (6')
# - [ ] 4 · The extraction log, and a night that must fail loudly (6')
# - [ ] ✱ Stretch · Retry-After against your own wait

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-202.git"
    if not Path("/content/ds-202").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-202"], check=True)
    os.chdir("/content/ds-202/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("ghilal.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import json, random
import pandas as pd
import ghilal as G

api = G.stock_api()
r = api.get("2026-07-01", "2026-07-31")
print(r.status, {k: (v if k != "data" else f"[{len(v)} records]") for k, v in r.body.items()})
print(r.body["data"][0])

# %% [markdown]
# The first answer of July is a full page: 500 records, a cursor in `next`, and `total`, the service's claim about
# the whole window. The address of the next page is the cursor the answer gave; you never compute it.
#
# ## 1 · Chain the cursors and run the four checks (6')
#
# A retrieval is complete when four checks pass: **chain** (each request sent the cursor the answer before
# returned), **end** (the last `next` is null), **keys** (no `movement_id` twice), **count** (distinct ids equal
# `total`). The function `call` below is a first, naive version: it asks once, and fails on anything but 200.
#
# ✏️ **Exercise** · Write `fetch_window(api, start, end, call)`: follow `next` until it is null, keep the cursor
# sent and the cursor received for every page, and return the records and a dict with the four checks.

# %%
class ExtractFailed(Exception):
    """The extract could not be proved complete: the run stops and a person is told."""


def call_once(api, start, end, cursor=None):
    r = api.get(start, end, cursor)
    if r.status != 200:
        raise ExtractFailed(f"{start}..{end} cursor={cursor}: answer {r.status}")
    return r.body


def fetch_window(api, start, end, call=call_once):
    # BEGIN SOLUTION
    records, chain, sent, total, nxt = [], [], None, None, None
    while True:
        body = call(api, start, end, sent)
        chain.append((sent, body["next"]))
        records += body["data"]
        total, nxt = body["total"], body["next"]
        if nxt is None:
            break
        sent = nxt
    ids = [x["movement_id"] for x in records]
    checks = {"chain": all(chain[i][0] == chain[i - 1][1] for i in range(1, len(chain))),
              "end": nxt is None,
              "keys": len(ids) == len(set(ids)),
              "count": len(set(ids)) == total}
    return records, {"window": f"{start}..{end}", "pages": len(chain), "records": len(records), "total": total,
                     **checks}
    # END SOLUTION


# %%
# Check, with a safety net: a quiet window (no fault on its pages) and the naive call
try:
    recs, chk = fetch_window(G.stock_api(), "2026-07-01", "2026-07-10")
    ok = chk["records"] == chk["total"] and all(chk[k] for k in ("chain", "end", "keys", "count"))
except NotImplementedError:
    ok, chk = False, {}
print(chk)
G.check(ok, "a quiet window: every page chained, the end reached, no id twice, the count equals the total")
try:
    fetch_window(G.stock_api(), "2026-07-01", "2026-07-31")
    print("July read with the naive call")
except ExtractFailed as e:
    print("the naive call stops at the first busy answer:", e)
except NotImplementedError:
    pass

# %% [markdown]
# ## 2 · A retry policy: what to retry, how long to wait, when to stop (7')
#
# Retry only what may pass next time: **503** (busy), **429** (too many requests) and a **timeout**. Never retry
# **400**: the same question gets the same answer. Wait longer each time: 1 s, then 2, 4, 8 at most, with jitter so
# that many clients do not ask in step. When the answer carries `Retry-After`, wait at least that long. Stop after
# 5 attempts and raise `ExtractFailed`.
#
# ✏️ **Exercise** · Write `call_with_retry(api, start, end, cursor=None)`. Use `api.sleep(seconds)` to wait (it is
# simulated) and `JITTER.uniform(...)` for the random part, and append one line per failed attempt to `RETRY_LOG`.

# %%
RETRYABLE, BASE, FACTOR, CAP_S, ATTEMPTS = {429, 503}, 1.0, 2.0, 8.0, 5
JITTER = random.Random(2027)          # fixed, so everyone's log shows the same waits
RETRY_LOG: list[dict] = []


def call_with_retry(api, start, end, cursor=None):
    # BEGIN SOLUTION
    for attempt in range(1, ATTEMPTS + 1):
        retry_after = None
        try:
            r = api.get(start, end, cursor)
        except TimeoutError:
            answer = "timeout"
        else:
            if r.status == 200:
                return r.body
            if r.status not in RETRYABLE:
                raise ExtractFailed(f"{start}..{end} cursor={cursor}: answer {r.status}, not retried")
            answer, retry_after = r.status, r.headers.get("Retry-After")
        if attempt == ATTEMPTS:
            RETRY_LOG.append({"window": f"{start}..{end}", "cursor": cursor, "attempt": attempt, "answer": answer,
                              "wait_s": None})
            raise ExtractFailed(f"{start}..{end} cursor={cursor}: {ATTEMPTS} attempts, last answer {answer}")
        wait = min(CAP_S, BASE * FACTOR ** (attempt - 1))
        wait = JITTER.uniform(wait / 2, wait)
        if retry_after is not None:
            wait = max(wait, float(retry_after))
        RETRY_LOG.append({"window": f"{start}..{end}", "cursor": cursor, "attempt": attempt, "answer": answer,
                          "wait_s": round(wait, 2)})
        api.sleep(wait)
    # END SOLUTION


# %%
# Check: a 400 is not retried; July and August come back whole through the faults
probe = G.stock_api()
try:
    try:
        call_with_retry(probe, "2026-09-31", "2026-09-30")
        no_retry_400 = False
    except ExtractFailed as e:
        no_retry_400 = len(probe.calls) == 1
        print("a malformed date:", e)
    api = G.stock_api()
    RETRY_LOG.clear()
    months = {m: fetch_window(api, a, z, call_with_retry)
              for m, (a, z) in {"2026-07": ("2026-07-01", "2026-07-31"),
                                "2026-08": ("2026-08-01", "2026-08-31")}.items()}
    retried = pd.DataFrame(RETRY_LOG)
    ok = no_retry_400 and all(c["count"] and c["keys"] for _, c in months.values())
except NotImplementedError:
    ok, retried = False, pd.DataFrame()
G.check(ok, "a 400 is asked once; July and August are complete in spite of 503, 429 and a timeout")
print(retried.to_string(index=False) if len(retried) else "no retry log")

# %% [markdown]
# Read the retry log. The 429 page waited the 4 seconds the service asked for, not the 1 or 2 of the backoff. The
# timeout cost 10 seconds before the client even knew. Each retried page still came back, and the count check
# proves that nothing was lost on the way.
#
# ## 3 · The quarter comes back short: find the cap and split the window (6')
#
# Asking for the whole quarter in one window looks simpler. Run it and read the four checks.

# %%
api = G.stock_api()
try:
    q_recs, q_chk = fetch_window(api, "2026-07-01", "2026-09-30", call_with_retry)
except NotImplementedError:
    q_recs, q_chk = [], {}
print(q_chk)

# %% [markdown]
# The chain is intact, the end is reached and no key repeats, yet 2,500 records arrived of 6,893. The service
# stopped at its cap and said `next = null`. Only the **count** check sees it. The cure is to ask in windows small
# enough to stay under the cap, here one month each, and to reconcile every window with its own total.
#
# ✏️ **Exercise** · Write `fetch_quarter(api)`: one window per month of the third quarter, each with its checks;
# return all records and the list of check dicts.

# %%
MONTHS = [("2026-07-01", "2026-07-31"), ("2026-08-01", "2026-08-31"), ("2026-09-01", "2026-09-30")]


def fetch_quarter(api):
    # BEGIN SOLUTION
    records, checks = [], []
    for a, z in MONTHS:
        recs, chk = fetch_window(api, a, z, call_with_retry)
        records += recs
        checks.append(chk)
    return records, checks
    # END SOLUTION


# %%
api = G.stock_api()
RETRY_LOG.clear()
try:
    recs, checks = fetch_quarter(api)
    ok = all(c["count"] and c["chain"] and c["end"] and c["keys"] for c in checks) and \
        len({x["movement_id"] for x in recs}) == 6893
except NotImplementedError:
    recs, checks, ok = [], [], False
G.check(ok, "three monthly windows, each complete by the four checks: 6,893 distinct movements")
print(pd.DataFrame(checks).to_string(index=False))

# %% [markdown]
# ## 4 · The extraction log, and a night that must fail loudly (6')
#
# The extraction log is one line per window: pages, records, the total, the four checks, and how many retries and
# seconds of waiting it cost. It goes into the quality report. Then run the same extract on a bad night, when one
# page of September never answers.
#
# ✏️ **Exercise** · Write `run_extract(api)`: call `fetch_quarter`; if it raises `ExtractFailed`, return
# `("failed", alert)` where `alert` is a dict a person can act on (source, the error, attempts, the last good
# extract, and the owner by role), and write **no** extract; else return `("complete", records)`.

# %%
LAST_GOOD = "2026-09-30"     # the date of the last extract that passed the four checks


def run_extract(api):
    # BEGIN SOLUTION
    try:
        records, _ = fetch_quarter(api)
    except ExtractFailed as e:
        return "failed", {"source": "stock-movements API", "error": str(e), "attempts": ATTEMPTS,
                          "last_good_extract": LAST_GOOD, "action": "the build keeps the last good extract",
                          "owner": "warehouse systems engineer"}
    return "complete", records
    # END SOLUTION


# %%
out = G.lab_dir("D2_1")
log = pd.DataFrame(checks)
if len(log):
    waits = pd.DataFrame(RETRY_LOG)
    log["retries"] = [int((waits.window == w).sum()) if len(waits) else 0 for w in log.window]
    log["wait_s"] = [round(waits[waits.window == w].wait_s.fillna(0).sum(), 1) if len(waits) else 0 for w in log.window]
    print(log.to_string(index=False))
    log.to_csv(out / "extraction_log.csv", index=False)
RETRY_LOG.clear()
try:
    status, payload = run_extract(G.stock_api(outage=True))
except NotImplementedError:
    status, payload = "not attempted", {}
print(status, json.dumps(payload, ensure_ascii=False, indent=1) if isinstance(payload, dict) else len(payload))
if status == "failed":
    (out / "alert.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
G.check(status == "failed" and "owner" in payload and not (out / "movements_q3.csv").exists(),
        "the bad night stops with an alert for a person, and no partial extract is written")
_ = G.keep("d2_1_extraction_log", log.to_dict("records"))

# %% [markdown]
# 🔍 The bad night still read July and August completely. Why is it still right to write nothing, rather than the
# two good months and a note?

# %% [markdown]
# ## ✱ Stretch · Retry-After against your own wait
#
# The 429 page asked for 4 seconds. What would your backoff alone have waited on its two retries, and what happens
# to a service that is told "too many requests" by thousands of clients who each come back after 1 second?

# %%
def stretch_waits():
    # BEGIN SOLUTION
    own = [round(min(CAP_S, BASE * FACTOR ** (k - 1)), 1) for k in (1, 2)]
    return {"backoff alone, before jitter": own, "with Retry-After": [max(w, 4.0) for w in own]}
    # END SOLUTION


try:
    print(stretch_waits())
except NotImplementedError:
    print("✱ Stretch not attempted")

# %% [markdown]
# ## Verification note
#
# The last step of every lab: what this run verified, and what the lab did not verify. The cell writes
# `artifacts/D2_1/verification.md`. Read the last line and add one of your own.

# %%
note = G.verification_note("D2_1", "that the records the service holds are themselves right: a complete extract of wrong records passes all four checks")

# %% [markdown]
# ## Checkpoint
#
# 1. The quarter's chain was intact and its last `next` was null. Which check showed that records were missing?
#    <details><summary>Answer</summary>The count: 2,500 distinct ids against a total of 6,893. The service stopped
#    at its cap; only a comparison with the source's own total sees that.</details>
# 2. Why is a 400 never retried, while a 503 is?
#    <details><summary>Answer</summary>A 400 says the question is wrong; asking it again gives the same answer. A 503
#    says the service is busy now, which may be over in a few seconds.</details>
# 3. Why does the bad night write no extract at all?
#    <details><summary>Answer</summary>A partial extract that looks like a complete one is the worst outcome: every
#    later count reconciles against the wrong number. The build keeps the last good extract and says so.</details>
#
# **Carry forward.** `artifacts/D2_1/extraction_log.csv` and `alert.json`: evidence for LO3.
