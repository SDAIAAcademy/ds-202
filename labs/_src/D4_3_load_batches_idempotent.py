# %% [markdown]
# # Lab 4.3 · Load it twice, get the same table
#
# Day 4 · Session 3 (Incremental loads and change capture) · 25 min.
#
# From October the branches send their logs every week instead of once a quarter, and the register is copied
# every night. Rebuilding everything each time is slow; loading only what is new is fast, and easy to get wrong.
# Branch files arrive twice, one branch sends a corrected week, a scheduler re-runs a load, and households that
# withdraw their consent are deleted at the source. You build loads that give the same table however often they
# run, and copy the register from its change feed.
#
# **AI-tutor**, hinting only.
#
# **Reference state.** `data/raw/deliveries/`: one folder per arrival day with the files that arrived, the
# register copy of 30 September, its change feed in two files, and the register of 31 October for checking.
#
# **Tasks**
# - [ ] 1 · An append load, run twice (4')
# - [ ] 2 · Overwrite by partition: branch and week (8')
# - [ ] 3 · Apply the change feed in order, with a watermark (8')
# - [ ] 4 · The load log, and what an "updated since" copy misses (5')
# - [ ] ✱ Stretch · Merge on the key instead of overwriting the partition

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
    while not Path("foodbank.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import json
import pandas as pd
import foodbank as G

DEL = G.RAW / "deliveries"
ARRIVALS = sorted(p for p in DEL.iterdir() if p.is_dir())
read = lambda p: pd.read_csv(p, dtype=str, keep_default_na=False)
for day in ARRIVALS:
    print(day.name, ", ".join(f.stem.replace("_2026-10-", " ") for f in sorted(day.glob("*.csv"))))

# %% [markdown]
# Five arrival days. On 22 October B07's week 2 arrives a second time, unchanged. On 29 October B11 sends its
# week 3 again, corrected, and B12's week 4 is late. Each file is one **partition**: one branch, one week.
#
# ## 1 · An append load, run twice (4')
#
# The simplest load adds every file it is given. Run it on all arrivals, then once more on the last day, as a
# scheduler does after a time-out.

# %%
def append_load(table: pd.DataFrame, files: list) -> pd.DataFrame:
    return pd.concat([table] + [read(f) for f in files], ignore_index=True)


logs = pd.DataFrame()
for day in ARRIVALS:
    logs = append_load(logs, sorted(day.glob("*.csv")))
after_once = len(logs)
logs = append_load(logs, sorted(ARRIVALS[-2].glob("*.csv")))
print(f"after every arrival: {after_once:,} rows; after the re-run of 29 October: {len(logs):,} rows")

# %% [markdown]
# ✏️ **Exercise** · Write `doubled(logs)`: the number of rows whose `log_id` appears more than once.

# %%
def doubled(logs: pd.DataFrame) -> int:
    # BEGIN SOLUTION
    return int(logs.log_id.duplicated(keep=False).sum())
    # END SOLUTION


# %%
try:
    n_doubled = doubled(logs)
    doubled_done = True
except NotImplementedError:
    n_doubled = int(logs.log_id.duplicated(keep=False).sum())
    doubled_done = False
    print("✏️ doubled() is not written yet: a reference count stands in, so the steps below still run")
print(f"rows whose log_id appears more than once: {n_doubled:,}")
G.check(doubled_done and n_doubled > 0 and len(logs) > after_once, "an append load run again adds rows, with no error anywhere")

# %% [markdown]
# Nothing failed. Every count of parcels for October is now too high, and the excess depends on how often the
# scheduler retried. A load is **idempotent** when running it twice gives the same table as running it once.
#
# ## 2 · Overwrite by partition: branch and week (8')
#
# Delete-and-write per partition: before writing a file, delete every row of its branch and week, then insert the
# file. A second arrival of the same partition replaces the first; it never adds to it.
#
# ✏️ **Exercise** · Write `overwrite_partition(table, path)`. The partition is in the file name, `B07_2026-10-w2.csv`:
# keep the columns `branch_id` and `week` in the table so that the delete can find the rows.

# %%
def partition_of(path: Path) -> tuple[str, str]:
    branch, rest = path.stem.split("_", 1)
    return branch, rest.rsplit("-", 1)[1]


def overwrite_partition(table: pd.DataFrame, path: Path) -> pd.DataFrame:
    # BEGIN SOLUTION
    branch, week = partition_of(path)
    new = read(path).assign(branch_id=branch, week=week)
    keep = table if table.empty else table[~((table.branch_id == branch) & (table.week == week))]
    return pd.concat([keep, new], ignore_index=True)
    # END SOLUTION


def load_all(table: pd.DataFrame, days) -> pd.DataFrame:
    for day in days:
        for f in sorted(day.glob("*.csv")):
            table = overwrite_partition(table, f)
    return table


# %%
try:
    once = load_all(pd.DataFrame(), ARRIVALS)
    twice = load_all(once, ARRIVALS)
    again = load_all(twice, ARRIVALS[-2:-1])
    fp = [G.fingerprint(t) for t in (once, twice, again)]
except NotImplementedError:
    once, fp = pd.DataFrame(), ["", "x", "y"]
print("fingerprints: loaded once", fp[0], "· everything again", fp[1], "· 29 October again", fp[2])
if len(once):
    b11 = once[(once.branch_id == "B11") & (once.week == "w3")]
    print(f"{len(once):,} rows in {once.groupby(['branch_id', 'week']).ngroups} partitions; B11 week 3: {len(b11)} rows")
G.check(len(set(fp)) == 1 and len(once) and not once.log_id.duplicated().any(),
        "loaded once, twice, or with a day re-run: the same table, and no log_id twice")
G.check(len(once) and len(once[(once.branch_id == "B11") & (once.week == "w3")]) == 147,
        "B11's corrected week 3 replaced the first version: 147 rows")

# %% [markdown]
# ## 3 · Apply the change feed in order, with a watermark (8')
#
# The register sends its changes as events: `insert`, `update`, `delete`, each with a sequence number `seq`. This is
# **change data capture** (CDC): you copy what changed, deletes included, instead of the whole register. The feed
# came in two files, and the second repeats the last 40 events of the first, as feeds that deliver "at least once"
# do. The **watermark** is the last `seq` you applied; an event at or below it is skipped.
#
# ✏️ **Exercise** · Write `apply_changes(table, events, watermark)`: apply the events in `seq` order, skip any with
# `seq <= watermark`, and return the new table (indexed by `household_id`) and the new watermark.

# %%
COLS = ["household_id", "district_id", "household_size", "status", "updated_at"]
start = read(DEL / "register_2026-09-30.csv").set_index("household_id")
end = read(DEL / "register_2026-10-31.csv")
feed = lambda n: [json.loads(l) for l in (DEL / f"register_changes_{n}.jsonl").read_text(encoding="utf-8").splitlines()]
part1, part2 = feed(1), feed(2)
print(f"30 September: {len(start):,} households · feed: {len(part1)} + {len(part2)} events, seq {part1[0]['seq']} to "
      f"{part2[-1]['seq']} · 31 October: {len(end):,} households")


def apply_changes(table: pd.DataFrame, events: list, watermark: int):
    # BEGIN SOLUTION
    t = table.copy()
    for e in sorted(events, key=lambda e: e["seq"]):
        if e["seq"] <= watermark:
            continue
        if e["op"] == "delete":
            t = t.drop(index=e["household_id"], errors="ignore")
        else:
            row = {k: v for k, v in e["row"].items() if k != "household_id"}
            t.loc[e["household_id"]] = pd.Series(row)
        watermark = e["seq"]
    return t, watermark
    # END SOLUTION


# %%
try:
    copy, wm = apply_changes(start, part1, 0)
    copy, wm = apply_changes(copy, part2, wm)
    again, wm2 = apply_changes(copy, part2, wm)
    result = copy.reset_index()[COLS]
except NotImplementedError:
    result, wm, wm2, again, copy = start.reset_index(), 0, 0, start, start
print("watermark after both files:", wm, "· the copy:", G.fingerprint(result), "· the register of 31 October:",
      G.fingerprint(end[COLS]))
G.check(G.fingerprint(result) == G.fingerprint(end[COLS]) and wm == wm2 and G.fingerprint(again.reset_index()[COLS])
        == G.fingerprint(result), "the copy equals the register of 31 October, and a repeated file changes nothing")

# %% [markdown]
# ## 4 · The load log, and what an "updated since" copy misses (5')
#
# Many sources offer no change feed, only "rows updated since a date". Copy the register that way: take the
# September copy and overwrite it with every row updated after 30 September.
#
# ✏️ **Exercise** · Write `missed_deletes(start, updated, end)`: apply `updated` to `start` by key, then return the
# household ids that are in your copy and not in the register of 31 October.

# %%
updated = read(DEL / "register_updated_since_2026-09-30.csv")


def missed_deletes(start: pd.DataFrame, updated: pd.DataFrame, end: pd.DataFrame) -> list:
    # BEGIN SOLUTION
    copy = start.copy()
    for _, r in updated.set_index("household_id").iterrows():
        copy.loc[r.name] = r
    return sorted(set(copy.index) - set(end.household_id))
    # END SOLUTION


# %%
try:
    ghosts = missed_deletes(start, updated, end)
except NotImplementedError:
    ghosts = []
deletes = sum(1 for e in {e["seq"]: e for e in part1 + part2}.values() if e["op"] == "delete")
print(f"households deleted at the source in October: {deletes}; still in an 'updated since' copy: {len(ghosts)}")
load_log = pd.DataFrame([
    {"table": "branch logs", "method": "overwrite per branch and week", "rows": len(once),
     "state": f"{once.groupby(['branch_id', 'week']).ngroups if len(once) else 0} partitions, last arrival 2026-11-02"},
    {"table": "register", "method": "change feed, in seq order", "rows": len(result), "state": f"watermark {wm}"}])
print(load_log.to_string(index=False))
out = G.lab_dir("D4_3")
load_log.to_csv(out / "load_log.csv", index=False)
G.check(len(ghosts) == deletes == 36, "an 'updated since' copy keeps all 36 deleted households; the change feed removed them")
_ = G.keep("d4_3_load_log", load_log.to_dict("records"))

# %% [markdown]
# 🔍 The 36 households withdrew their consent, and the source destroyed their records. What does a copy that
# still holds them mean for the network's duties, and for the parcels-per-household figure?

# %% [markdown]
# ## ✱ Stretch · Merge on the key instead of overwriting the partition
#
# Load B11's two versions of week 3 by merging on `log_id` (update what matches, insert what is new) instead of
# overwriting the partition. Count the rows the merge keeps that B11 removed in its correction.

# %%
def merge_keeps():
    # BEGIN SOLUTION
    first = read(DEL / "2026-10-22" / "B11_2026-10-w3.csv").set_index("log_id")
    second = read(DEL / "2026-10-29" / "B11_2026-10-w3.csv").set_index("log_id")
    merged = first.copy()
    for k, r in second.iterrows():
        merged.loc[k] = r
    return len(set(merged.index) - set(second.index))
    # END SOLUTION


try:
    print("rows the merge keeps that the branch removed:", merge_keeps())
except NotImplementedError:
    print("✱ Stretch not attempted")

# %% [markdown]
# ## Verification note
#
# The last step of every lab: what this run verified, and what the lab did not verify. The cell writes
# `artifacts/D4_3/verification.md`. Read the last line and add one of your own.

# %%
note = G.verification_note("D4_3", "that each file holds what its branch handed out: a load can be idempotent and still load wrong rows (Sessions 1 and 2)")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does overwriting a partition make a re-run harmless, while appending does not?
#    <details><summary>Answer</summary>Overwriting first deletes everything of that branch and week, so the second
#    run replaces the first. Appending adds the same rows again.</details>
# 2. What does the watermark protect against?
#    <details><summary>Answer</summary>Events applied twice, when a feed repeats them or a run restarts: anything at or
#    below the last applied `seq` is skipped.</details>
# 3. Why did the "updated since" copy keep 36 households?
#    <details><summary>Answer</summary>A deleted row has no "updated" row to send. Only a change feed with delete
#    events, or a full reload, removes it.</details>
#
# **Carry forward.** `artifacts/D4_3/load_log.csv`: a section of the quality report.
