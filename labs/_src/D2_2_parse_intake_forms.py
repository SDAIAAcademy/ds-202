# %% [markdown]
# # Lab 2.2 · 1,300 forms, every value accounted for
#
# Day 2 · Session 2 (Parsing traps in forms and CSV files) · 25 min.
#
# In October the network ran an intake drive: 1,300 households filled in a form, on three collection systems. The
# forms arrive as one file. Three traps sit in it, and each one runs without an error: a comma that splits a row,
# amounts written three ways, and keys whose leading zeros a number type throws away. You parse the file so that
# every row and every value is either read correctly or set aside with a reason.
#
# **AI-off** for the first attempt at `parse_sar`.
#
# **Reference state.** `data/raw/intake/intake_2026-10.csv` and `intake_slips.csv`, the paper slips of the drive.
#
# **Tasks**
# - [ ] 1 · Count the fields of every line; set aside the lines a comma broke (6')
# - [ ] 2 · Parse amounts: currency text, separators per system, Arabic-Indic digits (8')
# - [ ] 3 · Keys stay text: form numbers and phones keep their leading zeros (5')
# - [ ] 4 · The parse log: every row and every value accounted for (6')
# - [ ] ✱ Stretch · Repair the lines whose extra comma is in the note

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

import csv, json, re
import pandas as pd
import foodbank as G

PATH = G.RAW / "intake" / "intake_2026-10.csv"
HEADER = ["form_no", "system", "collected_on", "head_name", "phone", "district_id", "household_size",
          "monthly_income", "note"]
truth = {(t["system"], t["form_no"]): t for t in json.loads((G.REF / "intake_truth.json").read_text(encoding="utf-8"))}
try:
    pd.read_csv(PATH)
except Exception as e:
    print("pandas with its defaults:", str(e).strip())
quiet = pd.read_csv(PATH, on_bad_lines="skip")
print(f"pandas told to skip bad lines: {len(quiet):,} rows, no error, no count of what was skipped")

# %% [markdown]
# The default reader stops at line 30. Told to skip bad lines, it reads quietly and drops rows without a count:
# the worst of the three outcomes. Read the file yourself first, as text, and count.
#
# ## 1 · Count the fields of every line; set aside the lines a comma broke (6')
#
# A comma inside a field is safe only when the field is quoted. Systems A and B quote such a field; system C quotes
# nothing, so a note such as `rice, oil and dates` becomes two fields.
#
# ✏️ **Exercise** · Write `split_lines(path)`: read with the `csv` module (every value stays text), and return the
# rows with exactly 9 fields and the set-aside rows, each with its line number, its field count and a reason.

# %%
def split_lines(path):
    # BEGIN SOLUTION
    good, aside = [], []
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.reader(f)
        header = next(r)
        for line_no, row in enumerate(r, start=2):
            if len(row) == len(header):
                good.append(row)
            else:
                aside.append({"line": line_no, "fields": len(row), "system": row[1] if len(row) > 1 else "",
                              "reason": f"{len(row)} fields, expected {len(header)}: an unquoted comma", "raw": row})
    return good, aside
    # END SOLUTION


# %%
try:
    good, aside = split_lines(PATH)
except NotImplementedError:
    good, aside = [], []
print(pd.Series([a["system"] for a in aside]).value_counts().to_string() if aside else "nothing set aside")
G.check(len(good) == 1262 and len(aside) == 38 and len(good) + len(aside) == 1300,
        "1,300 lines read = 1,262 with 9 fields + 38 set aside with a reason, all from system C")
forms = pd.DataFrame(good, columns=HEADER) if good else pd.read_csv(PATH, dtype=str, keep_default_na=False,
                                                                       on_bad_lines="skip")

# %% [markdown]
# ## 2 · Parse amounts: currency text, separators per system, Arabic-Indic digits (8')
#
# Look at the shapes of `monthly_income` per system before writing any rule: every digit becomes 9 below.

# %%
def shape(s: str) -> str:
    return re.sub(r"[0-9]", "9", re.sub(r"[٠-٩]", "٩", s))


for system, part in forms.groupby("system"):
    print(system, part.monthly_income.map(shape).value_counts().head(6).to_dict())

# %% [markdown]
# - **A** writes `SAR 2,400`, `2,400.50` or `2400`: comma for thousands, dot for decimals.
# - **B** writes `2.400,50` and `3.650`: dot for thousands, comma for decimals. A dot in B is **always** followed by
#   three digits; that is the evidence that it is not a decimal point. `float("3.650")` gives 3.65 SAR.
# - **C** writes Arabic-Indic digits for some forms, `٬` (U+066C) for thousands, `٫` (U+066B) for decimals and the
#   currency after the number, `ر.س`.
#
# ✏️ **Exercise** · Write `parse_sar(text, system)`: return `(value, "")` for an amount, `(None, reason)` otherwise.
# Remove the currency text; map Arabic-Indic digits to 0 to 9; apply the separators of the system; then `float`.

# %%
DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def parse_sar(text: str, system: str):
    # BEGIN SOLUTION
    s = text.strip()
    if not s:
        return None, "blank"
    s = s.replace("SAR", "").replace("ر.س", "").strip().translate(DIGITS)
    s = s.replace("٬", "").replace("٫", ".")
    if system == "B":
        s = s.replace(".", "").replace(",", ".")
    else:
        s = s.replace(",", "")
    try:
        return float(s), ""
    except ValueError:
        return None, f"not an amount: {text!r}"
    # END SOLUTION


# %%
tests = [("SAR 2,400", "A", 2400.0), ("2,400.50", "A", 2400.5), ("3.650", "B", 3650.0), ("12.550,00", "B", 12550.0),
         ("750,00", "B", 750.0), ("٢٬٤٠٠ ر.س", "C", 2400.0), ("5٬750 ر.س", "C", 5750.0), ("", "C", None)]
try:
    ok = all(parse_sar(t, s)[0] == v for t, s, v in tests)
    parsed = [parse_sar(t, s) for t, s in zip(forms.monthly_income, forms.system)]
except NotImplementedError:
    ok, parsed = False, [(None, "not parsed")] * len(forms)
forms["income_sar"] = [v for v, _ in parsed]
forms["income_reason"] = [why for _, why in parsed]
right = sum(1 for (_, r) in forms.iterrows()
            if r.income_sar is not None and abs(r.income_sar - (truth[(r.system, r.form_no)]["income_sar"] or -1)) < 1e-9)
print(f"amounts equal to what the household wrote: {right:,} of {int(forms.income_sar.notna().sum()):,} parsed")
naive = pd.to_numeric(forms.monthly_income, errors="coerce")
written = forms.monthly_income.str.strip() != ""
print(f"pd.to_numeric(errors='coerce'): {int((naive.isna() & written).sum()):,} written amounts made blank, silently; "
      f"{int((naive < 100).sum()):,} incomes below 100 SAR")
G.check(ok and right == int(forms.income_sar.notna().sum()) and right > 0,
        "every parsed amount equals the amount on the form, in all three systems")

# %% [markdown]
# `errors="coerce"` turns what it cannot read into a blank, with no count, and reads B's `3.650` as 3.65 SAR: an
# income that makes any household eligible. A rule per source, tested against values you know, does neither.
#
# ## 3 · Keys stay text: form numbers and phones keep their leading zeros (5')

# %%
as_numbers = pd.read_csv(PATH, on_bad_lines="skip")
slips_n = pd.read_csv(G.RAW / "intake" / "intake_slips.csv")
print(f"form_no read as a number: {as_numbers.form_no.nunique():,} distinct of {len(as_numbers):,} forms")
print(f"forms joined to slips on the number: {len(as_numbers.merge(slips_n, on='form_no')):,} rows")

# %% [markdown]
# System A numbers its forms `000279`, system C `00279`. As text these are two forms; as numbers both are 279, and
# the join to the paper slips gives each of them both slips. Phones lose their leading `0` the same way, and some
# forms of C wrote them in Arabic-Indic digits, which no comparison with the register would match.
#
# ✏️ **Exercise** · Write `keys(forms)`: return the forms with `form_no` unchanged (text) and a column `phone_key`:
# the phone with Arabic-Indic digits mapped to 0 to 9, still text, still starting with `05`.

# %%
def keys(forms: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    out = forms.copy()
    out["phone_key"] = out.phone.str.strip().str.translate(DIGITS)
    return out
    # END SOLUTION


# %%
slips = pd.read_csv(G.RAW / "intake" / "intake_slips.csv", dtype=str, keep_default_na=False)
try:
    forms = keys(forms)
    keys_done = True
except NotImplementedError:
    forms["phone_key"] = forms.phone.str.translate(DIGITS)
    keys_done = False
    print("✏️ keys() is not written yet: a reference phone key stands in, so the steps below still run")
joined = forms.merge(slips, on="form_no", how="left", validate="one_to_one", indicator=True)
print(f"form_no as text: {forms.form_no.nunique():,} distinct of {len(forms):,}; joined to slips: {len(joined):,} rows")
G.check(keys_done and forms.form_no.is_unique and len(joined) == len(forms) and forms.phone_key.str.fullmatch(r"05\d{8}").all(),
        "form numbers stay unique as text; one slip per form; every phone key is 05 and eight digits")

# %% [markdown]
# ## 4 · The parse log: every row and every value accounted for (6')
#
# ✏️ **Exercise** · Write `parse_log(forms, aside)`: one line per system and outcome (rows set aside, amounts
# parsed, amounts blank, amounts rejected), with its count. The lines must add up to the 1,300 forms.

# %%
def parse_log(forms: pd.DataFrame, aside: list) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = [{"system": a["system"], "outcome": "row set aside: unquoted comma", "rows": 1} for a in aside]
    for _, r in forms.iterrows():
        outcome = "amount parsed" if r.income_reason == "" else (
            "amount blank" if r.income_reason == "blank" else "amount rejected")
        rows.append({"system": r.system, "outcome": outcome, "rows": 1})
    return pd.DataFrame(rows).groupby(["system", "outcome"], as_index=False)["rows"].sum()
    # END SOLUTION


# %%
try:
    log = parse_log(forms, aside)
except NotImplementedError:
    log = pd.DataFrame(columns=["system", "outcome", "rows"])
print(log.to_string(index=False))
out = G.lab_dir("D2_2")
log.to_csv(out / "parse_log.csv", index=False)
forms.drop(columns=["head_name", "phone"]).to_csv(out / "intake_parsed.csv", index=False)
G.check(int(log.rows.sum()) == 1300, f"the parse log adds up to the 1,300 forms: {int(log.rows.sum()) if len(log) else 0:,}")
_ = G.keep("d2_2_parse_log", log.to_dict("records"))

# %% [markdown]
# 🔍 The parsed file drops the name and the phone as typed and keeps `phone_key`. Which question of the programmes
# director needs the phone at all?

# %% [markdown]
# ## ✱ Stretch · Repair the lines whose extra comma is in the note
#
# In system C an amount never holds an ASCII comma, and the note is the last column. So a line with 10 fields whose
# first 8 pass their own checks can be repaired: join the trailing fields back into the note. Repair those, and
# count the ones you still set aside.

# %%
def repair(aside: list):
    # BEGIN SOLUTION
    fixed, still = [], []
    for a in aside:
        r = a["raw"]
        head = r[:8]
        ok = (re.fullmatch(r"\d{5,6}", head[0]) and head[1] in "ABC" and re.fullmatch(r"\d{4}-\d\d-\d\d", head[2])
              and parse_sar(head[7], head[1])[1] in ("", "blank"))
        (fixed if ok else still).append(head + [",".join(r[8:])] if ok else a)
    return fixed, still
    # END SOLUTION


try:
    fixed, still = repair(aside)
    print(f"repaired {len(fixed)}, still set aside {len(still)}; for example: {fixed[0][8]!r}" if fixed else "none")
except NotImplementedError:
    print("✱ Stretch not attempted")

# %% [markdown]
# ## Verification note
#
# The last step of every lab: what this run verified, and what the lab did not verify. The cell writes
# `artifacts/D2_2/verification.md`. Read the last line and add one of your own.

# %%
note = G.verification_note("D2_2", "that the household wrote its true income: a value parsed exactly can still be wrong (Day 3)")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is `on_bad_lines="skip"` worse than the error it avoids?
#    <details><summary>Answer</summary>The error stops you and names a line. Skipping drops 38 forms with no count,
#    and every later total is short by an amount nobody knows.</details>
# 2. How do you know that `3.650` from system B is three thousand six hundred and fifty?
#    <details><summary>Answer</summary>From the source, not the value: in B a dot is always followed by three digits,
#    and decimals come after a comma (`750,00`).</details>
# 3. What does reading `form_no` as a number do to the join with the slips?
#    <details><summary>Answer</summary>`000279` and `00279` become the same 279, so two forms share two slips and the
#    join returns four rows where there should be two.</details>
#
# **Carry forward.** `artifacts/D2_2/parse_log.csv`: evidence for LO4.
