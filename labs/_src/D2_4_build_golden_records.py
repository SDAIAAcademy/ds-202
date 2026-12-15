# %% [markdown]
# # Lab 2.4 · One record per household, and the reason for every value
#
# Day 2 · Session 4 (Golden records and survivorship rules) · 25 min.
#
# Before a home-delivery pilot, the network needs one record per household of two branches: the phone to call, the
# district to drive to, the size that decides the parcels. Three sources hold values for the same 900 households,
# already linked by `household_id`: the register (what the household reported when it registered), the call
# centre (updates in 2026) and home visits (sizes counted, districts seen). They disagree. You write survivorship
# rules, field by field, and keep the source and date of every value that survives.
#
# **AI-off** for the first attempt at the rules.
#
# **Reference state.** `data/raw/golden/register.csv`, `calls.csv`, `visits.csv`. The data are synthetic, so the
# generator also knows the true current values (`data/reference/golden_truth.csv`): the lab uses them to score
# each rule, which no real project can do.
#
# **Tasks**
# - [ ] 1 · Stack the records, with source and date, and find the conflicts (5')
# - [ ] 2 · Two whole-row rules: the first registration and the newest record (5')
# - [ ] 3 · Field by field: source rank or recency (9')
# - [ ] 4 · Lineage, the survivorship log, and the same table twice (6')
# - [ ] ✱ Stretch · A phone too old to trust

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

import pandas as pd
import foodbank as G

GD = G.RAW / "golden"
read = lambda name: pd.read_csv(GD / f"{name}.csv", dtype=str, keep_default_na=False)
register, calls, visits = read("register"), read("calls"), read("visits")
truth = pd.read_csv(G.REF / "golden_truth.csv", dtype=str).set_index("household_id")
FIELDS = ["phone", "district_id", "household_size", "monthly_income_sar"]
print(f"register {len(register):,} rows · calls {len(calls):,} · visits {len(visits):,}")
print(register.head(3).to_string(index=False))

# %% [markdown]
# ## 1 · Stack the records, with source and date, and find the conflicts (5')
#
# One long table makes every rule easy to write: one row per household, source, date, field and value, blanks left
# out. A blank is not a value and must never win.
#
# ✏️ **Exercise** · Write `stack(register, calls, visits)` returning the columns `household_id`, `source`
# (`register`, `call`, `visit`), `recorded_on`, `field`, `value`, without blank values.

# %%
def stack(register, calls, visits) -> pd.DataFrame:
    # BEGIN SOLUTION
    parts = []
    for name, df in (("register", register), ("call", calls), ("visit", visits)):
        cols = [c for c in FIELDS if c in df.columns]
        long = df.melt(id_vars=["household_id", "recorded_on"], value_vars=cols, var_name="field", value_name="value")
        parts.append(long.assign(source=name))
    out = pd.concat(parts, ignore_index=True)
    out = out[out.value.str.strip() != ""]
    return out[["household_id", "source", "recorded_on", "field", "value"]].reset_index(drop=True)
    # END SOLUTION


# %%
try:
    long = stack(register, calls, visits)
    stack_done = True
except NotImplementedError:
    stack_done = False
    print("✏️ stack() is not written yet: a reference stack stands in, so the steps below still run")
    parts = [df.melt(id_vars=["household_id", "recorded_on"], value_vars=[c for c in FIELDS if c in df.columns],
                     var_name="field", value_name="value").assign(source=n)
             for n, df in (("register", register), ("call", calls), ("visit", visits))]
    long = pd.concat(parts, ignore_index=True).query("value != ''")
conflicts = long.groupby(["field", "household_id"]).value.nunique().gt(1).groupby("field").sum()
print(conflicts.to_string())
G.check(stack_done and long.value.ne("").all() and int(conflicts["phone"]) == 202 and int(conflicts["household_size"]) == 109,
        "values stacked without blanks; 202 households disagree on the phone, 79 on the district, 109 on the size")

# %% [markdown]
# ## 2 · Two whole-row rules: the first registration and the newest record (5')
#
# The quick answers keep one whole row per household. `score` compares a table with the true values and reports
# the share that is right per field, over all households and over the households whose sources disagree.

# %%
CONFLICT = {f: set(long[long.field == f].groupby("household_id").value.nunique().loc[lambda s: s > 1].index)
            for f in FIELDS}


def score(table: pd.DataFrame, name: str) -> dict:
    t = table.set_index("household_id").reindex(truth.index)
    row = {"rule": name}
    for f in FIELDS[:3]:
        right = t[f].fillna("") == truth[f]
        c = list(CONFLICT[f])
        row[f] = f"{right.mean():.1%} · {right.loc[c].mean():.1%}"
    row["blank sizes"] = int((t["household_size"].fillna("") == "").sum())
    return row


first = register[["household_id"] + FIELDS]

# %% [markdown]
# ✏️ **Exercise** · Write `newest_row(register, calls, visits)`: for each household, the whole record with the
# latest `recorded_on`, whatever its source, with its blanks.

# %%
def newest_row(register, calls, visits) -> pd.DataFrame:
    # BEGIN SOLUTION
    allr = pd.concat([register.assign(source="register"), calls.assign(source="call"),
                      visits.assign(source="visit")], ignore_index=True).fillna("")
    allr = allr.sort_values(["household_id", "recorded_on", "source"])
    return allr.groupby("household_id").tail(1)[["household_id"] + FIELDS].reset_index(drop=True)
    # END SOLUTION


# %%
try:
    newest = newest_row(register, calls, visits)
except NotImplementedError:
    newest = first.copy()
whole = pd.DataFrame([score(first, "first registration"), score(newest, "newest record")])
print("right · all households · households whose sources disagree")
print(whole.to_string(index=False))
G.check(int(whole.loc[1, "blank sizes"]) > 200, "the newest record leaves the size blank for more than 200 households")

# %% [markdown]
# The first registration keeps old phones: right for almost no household whose phone changed. The newest record
# fixes phones but takes its blanks with it, and its sizes are the call centre's, where relatives who stay for a
# while are often counted. Neither rule fits every field.
#
# ## 3 · Field by field: source rank or recency (9')
#
# Two kinds of rule. **Recency**: the most recent non-blank value wins; right for values that change, such as a
# phone. **Source rank**: the most trusted source that has a value wins, whatever its date; right for values one
# source measures better, such as a size counted at a visit. Write the rules as data, so that the owner of each
# field can read and agree them.
#
# ✏️ **Exercise** · Write `survive(long, rules)`. `rules[field]` is `("recency", None)` or `("rank", [sources in
# order])`. Return one row per household with, for each field, the value, `<field>_source` and `<field>_date`. Break
# any tie by the later date, then by the source name, so the result never depends on the order of the input.

# %%
def survive(long: pd.DataFrame, rules: dict) -> pd.DataFrame:
    # BEGIN SOLUTION
    out = pd.DataFrame({"household_id": sorted(long.household_id.unique())})
    for f, (kind, order) in rules.items():
        x = long[long.field == f].copy()
        if kind == "rank":
            x = x[x.source.isin(order)]
            x["r"] = x.source.map({s: i for i, s in enumerate(order)})
            x = x.sort_values(["household_id", "r", "recorded_on", "source", "value"],
                              ascending=[True, True, False, True, True])
        else:
            x = x.sort_values(["household_id", "recorded_on", "source", "value"], ascending=[True, False, True, True])
        win = x.groupby("household_id").head(1).set_index("household_id")
        out[f] = out.household_id.map(win.value)
        out[f + "_source"] = out.household_id.map(win.source)
        out[f + "_date"] = out.household_id.map(win.recorded_on)
    return out
    # END SOLUTION


# %%
RECENCY_ALL = {f: ("recency", None) for f in FIELDS}
RANK_ALL = {f: ("rank", ["visit", "register", "call"]) for f in FIELDS}
try:
    trials = pd.DataFrame([score(survive(long, RECENCY_ALL), "recency, every field"),
                           score(survive(long, RANK_ALL), "rank visit > register > call, every field")])
except NotImplementedError:
    trials = pd.DataFrame()
print(trials.to_string(index=False))

# %% [markdown]
# Read the two lines field by field, on the households whose sources disagree. Then write the network's rules:
# one rule per field, chosen for the way that field is obtained and how it changes.
#
# ✏️ **Exercise** · Write `network_rules()`: one rule per field of `FIELDS`.

# %%
def network_rules() -> dict:
    # BEGIN SOLUTION
    return {"phone": ("recency", None),
            "district_id": ("recency", None),
            "household_size": ("rank", ["visit", "register", "call"]),
            "monthly_income_sar": ("rank", ["register"])}
    # END SOLUTION


# %%
try:
    RULES = network_rules()
except NotImplementedError:
    RULES = {f: ("recency", None) for f in FIELDS}
try:
    golden = survive(long, RULES)
except NotImplementedError:
    golden = G.survive_reference(long, RULES)
best = score(golden, "the network's rules")
print(pd.DataFrame([best]).to_string(index=False))
right = {f: (golden.set_index("household_id")[f] == truth[f]).mean() for f in FIELDS[:3]}
G.check(right["phone"] > .79 and right["household_size"] > .95 and right["district_id"] > .94,
        "field rules beat both whole-row rules: phones by recency, sizes by source rank")

# %% [markdown]
# ## 4 · Lineage, the survivorship log, and the same table twice (6')
#
# Every value in the golden record says where it came from and from which day. The survivorship log counts, per
# field, how many values each source supplied. And the build must give the same table on every run, whatever the
# order in which the records arrived.
#
# ✏️ **Exercise** · Write `survivorship_log(golden)`: one row per field and source, with the count of values it
# supplied.

# %%
def survivorship_log(golden: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for f in RULES:
        for src, n in golden[f + "_source"].value_counts().items():
            rows.append({"field": f, "rule": RULES[f][0], "source": src, "values": int(n)})
    return pd.DataFrame(rows)
    # END SOLUTION


# %%
try:
    slog = survivorship_log(golden)
except NotImplementedError:
    slog = pd.DataFrame(columns=["field", "rule", "source", "values"])
print(slog.to_string(index=False))
shuffled = long.sample(frac=1, random_state=11)
try:
    again = survive(shuffled, RULES)
except NotImplementedError:
    again = G.survive_reference(shuffled, RULES)
print("fingerprint, first run:", G.fingerprint(golden), "· records shuffled:", G.fingerprint(again))
out = G.lab_dir("D2_4")
golden.to_csv(out / "golden_records.csv", index=False)
slog.to_csv(out / "survivorship_log.csv", index=False)
G.check(len(slog) and int(slog.groupby("field")["values"].sum().min()) == 900 and
        G.fingerprint(golden) == G.fingerprint(again),
        "every field has a value with its source for all 900 households, and shuffled input gives the same table")
_ = G.keep("d2_4_survivorship_log", slog.to_dict("records"))

# %% [markdown]
# 🔍 About one household in five keeps a phone that is wrong even under the best rule. Which source would you need
# to fix those, and what should the delivery pilot do until then?

# %% [markdown]
# ## ✱ Stretch · A phone too old to trust
#
# Recency picks the latest phone, however old it is. For the pilot, the network treats a phone last confirmed
# before 2025 as unknown and asks the branch to call at the next handout. How many households is that, and which
# source supplied their phone?

# %%
def stale_phones():
    # BEGIN SOLUTION
    old = golden[golden.phone_date < "2025-01-01"]
    return len(old), old.phone_source.value_counts().to_dict()
    # END SOLUTION


try:
    print(stale_phones())
except NotImplementedError:
    print("✱ Stretch not attempted")

# %% [markdown]
# ## Verification note
#
# The last step of every lab: what this run verified, and what the lab did not verify. The cell writes
# `artifacts/D2_4/verification.md`. Read the last line and add one of your own.

# %%
note = G.verification_note("D2_4", "that the three sources were linked to the right household: the rules assume the match of Session 3 was correct")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does recency suit the phone and source rank suit the size?
#    <details><summary>Answer</summary>A phone changes and the latest value is the best guess; a size is measured
#    better at a visit than reported on the phone, so the visit wins even when it is older.</details>
# 2. What does "a blank never wins" protect against?
#    <details><summary>Answer</summary>A newer record that did not ask the question (a call with no size) erasing a
#    value an older source had.</details>
# 3. Why do the golden records carry a source and a date for every field?
#    <details><summary>Answer</summary>So that a reviewer can check a value, the owner can correct the rule, and a
#    later source can replace a value only when the rule says so.</details>
#
# **Carry forward.** `artifacts/D2_4/golden_records.csv` and `survivorship_log.csv`: evidence for LO3.
