"""The data of the four DS-202 labs added in version 2027.3.0 (case: a charity food bank network). Standard library only.

    uv run python prepare_extracts.py      # rewrites data/raw/stock, intake, golden, deliveries and their references

Lab 2.1  data/raw/stock/movements_q3.jsonl.gz       the records behind the stock-movements API (stock_api.py)
Lab 2.2  data/raw/intake/intake_2026-10.csv          intake forms from three collection systems, with parsing traps
         data/raw/intake/intake_slips.csv            the paper slips of the same drive (form number, parcels)
Lab 2.4  data/raw/golden/{register,calls,visits}.csv three records of the same households that disagree
         data/reference/golden_truth.csv            what only the generator knows: the true current values
Lab 4.3  data/raw/deliveries/<arrival date>/*.csv    weekly log deliveries of October, with a re-sent and a corrected week
         data/raw/deliveries/register_*.csv, register_changes*.jsonl   a register copy, its change feed, its snapshots

Everything is synthetic and deterministic: each data set has its own fixed seed, so the same bytes come out on every
run, and prepare_data.py (the generator of the original four sources) is not touched. Household ids are drawn so that
none is an id of the main register. Names are the placeholders of prepare_data.py; phone numbers are drawn at random.
"""

from __future__ import annotations

import csv
import datetime as dt
import gzip
import io
import json
import random
from pathlib import Path

from prepare_data import FAMILY, FIRST, INDIC, gz_write

LABS = Path(__file__).resolve().parent
RAW = LABS / "data" / "raw"
REF = LABS / "data" / "reference"
DISTRICTS = [f"D{i:02d}" for i in range(1, 29)]
BRANCHES = [f"B{i:02d}" for i in range(1, 15)]
CATEGORIES = ["dry goods", "rice", "dates", "canned food", "oil", "fresh produce", "infant food"]


def _register_ids() -> set[str]:
    with gzip.open(RAW / "registry" / "registrations_extract.csv.gz", "rb") as f:
        return {line.split(b",", 1)[0].decode("ascii") for line in f.read().split(b"\n")[1:] if line}


def _new_ids(rng: random.Random, n: int, taken: set[str]) -> list[str]:
    out: list[str] = []
    while len(out) < n:
        h = f"H{rng.randrange(100000, 1000000)}"
        if h not in taken:
            taken.add(h)
            out.append(h)
    return out


def _phone(rng: random.Random) -> str:
    return "05" + "".join(str(rng.randrange(10)) for _ in range(8))


def _write_csv(path: Path, header: list[str], rows: list[list], quoting=csv.QUOTE_MINIMAL) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n", quoting=quoting)
    w.writerow(header)
    w.writerows(rows)
    path.write_text(buf.getvalue(), encoding="utf-8", newline="\n")


# ---- Lab 2.1: stock movements behind the API ---------------------------------------------------------------------

def stock() -> dict:
    rng = random.Random(20270301)
    per_month = {7: 2310, 8: 2196, 9: 2387}            # each month fits under the API's cap of 2,500 per query
    recs, n = [], 0
    for m, k in per_month.items():
        days = (dt.date(2026, m + 1, 1) - dt.date(2026, m, 1)).days if m < 12 else 31
        for _ in range(k):
            n += 1
            d = dt.date(2026, m, 1 + rng.randrange(days))
            recs.append({"movement_id": f"M{n:06d}", "moved_on": d.isoformat(), "branch_id": rng.choice(BRANCHES),
                         "category": rng.choice(CATEGORIES), "direction": rng.choice(["in", "in", "out"]),
                         "kg": round(rng.uniform(20, 900), 1)})
    recs.sort(key=lambda r: (r["moved_on"], r["movement_id"]))
    gz_write(RAW / "stock" / "movements_q3.jsonl.gz",
             "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs).encode("utf-8"))
    return {"records": len(recs), "per_month": per_month}


# ---- Lab 2.2: intake forms with parsing traps --------------------------------------------------------------------

NOTES_PLAIN = ["", "", "", "", "", "", "family card shown", "needs home delivery", "new to the city",
               "referred by a branch", "يحتاج توصيل", "مستأجر جديد"]
NOTES_COMMA = ["rice, oil and dates", "two children, one elderly parent", "no fridge, dry goods only",
               "lives alone, cannot carry", "تمر، أرز، زيت", "moved from D12, phone changed"]


def _amount_text(rng: random.Random, sar: int, cents: int, system: str) -> tuple[str, float]:
    """How each collection system writes an amount of money, and the amount it means."""
    whole = f"{sar:,}"
    if system == "A":                         # tablet app, English settings; whole riyals unless the form has cents
        r = rng.random()
        if r < .35:
            return f"SAR {whole}", float(sar)
        if r < .65:
            return whole + (f".{cents:02d}" if cents else ".00"), sar + cents / 100
        return str(sar), float(sar)
    if system == "B":                         # spreadsheet with European settings: dot for thousands, comma for decimals
        w = whole.replace(",", ".")
        return w + (f",{cents:02d}" if cents or rng.random() < .5 else ""), sar + cents / 100
    # system C: Arabic tablet settings; Arabic-Indic digits for some, Arabic separators, the currency after the number
    w = whole.replace(",", "٬")
    if cents:
        w += "٫" + f"{cents:02d}"
    if rng.random() < .6:
        w = w.translate(INDIC)
    return w + (" ر.س" if rng.random() < .7 else ""), sar + cents / 100


def intake(taken: set[str]) -> dict:
    rng = random.Random(20270302)
    systems = [("A", 520), ("B", 410), ("C", 370)]
    rows, truth, slips = [], [], []
    broken = {"note": 0, "income": 0}
    n_c = 0
    for system, k in systems:
        for i in range(1, k + 1):
            form_no = f"{i:06d}" if system != "C" else f"{i:05d}"
            if system == "B":
                form_no = f"{600 + i:06d}"
            name = " ".join([rng.choice(FIRST)[0], rng.choice(FIRST)[0], rng.choice(FAMILY)[0]])
            phone = _phone(rng)
            phone_txt = phone.translate(INDIC) if system == "C" and rng.random() < .45 else phone
            size = rng.choice([1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 8, 9, 10])
            sar = int(rng.choice([350, 600, 800, 950, 1200, 1500, 1800, 2100, 2400, 2750, 3200, 3600, 4100, 4800,
                                  5500, 6200, 7400, 8800, 9600, 12500])) + rng.choice([0, 0, 0, 50, 150, 250])
            cents = rng.choice([0, 0, 0, 0, 50, 25]) if system != "C" else rng.choice([0, 0, 0, 0, 50])
            amount, value = ("", None) if rng.random() < .03 else _amount_text(rng, sar, cents, system)
            note = rng.choice(NOTES_COMMA) if rng.random() < .11 else rng.choice(NOTES_PLAIN)
            day = dt.date(2026, 10, 1 + rng.randrange(20)).isoformat()
            rec = [form_no, system, day, name, phone_txt, rng.choice(DISTRICTS), str(size), amount, note]
            rows.append(rec)
            truth.append({"form_no": form_no, "system": system, "income_sar": value,
                          "phone": phone})
            if system == "C":
                n_c += 1
            slips.append([form_no, str(rng.choice([1, 1, 2, 2, 3]))])
    rng.shuffle(rows)
    # Write by hand: systems A and B quote a field that holds a comma; system C quotes nothing.
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["form_no", "system", "collected_on", "head_name", "phone", "district_id", "household_size",
                "monthly_income", "note"])
    for r in rows:
        if r[1] == "C":
            if "," in r[8]:
                broken["note"] += 1
            out.write(",".join(r) + "\n")
        else:
            w.writerow(r)
    (RAW / "intake").mkdir(parents=True, exist_ok=True)
    (RAW / "intake" / "intake_2026-10.csv").write_text(out.getvalue(), encoding="utf-8", newline="\n")
    slips.sort()
    _write_csv(RAW / "intake" / "intake_slips.csv", ["form_no", "parcels"], slips)
    truth.sort(key=lambda t: (t["system"], t["form_no"]))
    REF.mkdir(parents=True, exist_ok=True)
    (REF / "intake_truth.json").write_text(json.dumps(truth, ensure_ascii=False) + "\n", encoding="utf-8",
                                           newline="\n")
    return {"rows": len(rows), "broken_by_comma_in_note": broken["note"]}


# ---- Lab 2.4: three records of the same households ---------------------------------------------------------------

def golden(taken: set[str]) -> dict:
    rng = random.Random(20270304)
    ids = sorted(_new_ids(rng, 900, taken))
    reg_rows, call_rows, visit_rows, truth = [], [], [], []
    for h in ids:
        income = rng.choice([400, 700, 900, 1200, 1600, 2000, 2500, 3100, 3800, 4500, 5200, 6400, 7900])
        size = rng.choice([1, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 9, 10, 11])
        reg_on = dt.date(2022, 1, 1) + dt.timedelta(days=rng.randrange(1300))
        phone_old = _phone(rng)
        changed_phone = rng.random() < .38
        phone_now = _phone(rng) if changed_phone else phone_old
        d_old = rng.choice(DISTRICTS)
        moved = rng.random() < .14
        d_now = rng.choice([d for d in DISTRICTS if d != d_old]) if moved else d_old
        move_on = reg_on + dt.timedelta(days=rng.randrange(60, max(61, (dt.date(2026, 9, 1) - reg_on).days)))
        # the register: what the household reported when it registered; a few sizes are inflated
        rep = size + (rng.choice([1, 1, 2]) if rng.random() < .08 else 0)
        reg_rows.append([h, phone_old, d_old, str(rep), str(income), reg_on.isoformat()])
        # call-centre updates in 2026: the household says its new phone and new district; sizes are reported again
        if rng.random() < .58:
            for _ in range(rng.choice([1, 1, 2])):
                call_on = dt.date(2026, 1, 1) + dt.timedelta(days=rng.randrange(260))
                ph = phone_now if (not changed_phone or rng.random() < .93) else phone_old
                if rng.random() < .03:
                    ph = ph[:6] + ph[7] + ph[6] + ph[8:]           # two digits swapped by the agent
                dist = d_now if call_on >= move_on else d_old
                csize = ""
                if rng.random() < .55:   # on the telephone, relatives who stay for a while are often counted
                    csize = str(size + (rng.choice([1, 1, 2]) if rng.random() < .30 else 0))
                call_rows.append([h, ph, dist, csize, call_on.isoformat()])
        # home visits in 2025 and 2026: the size is counted and the district is where the visitor stood
        if rng.random() < .36:
            visit_on = dt.date(2025, 3, 1) + dt.timedelta(days=rng.randrange(540))
            dist = d_now if visit_on >= move_on else d_old
            visit_rows.append([h, dist, str(size), visit_on.isoformat()])
        truth.append([h, phone_now, d_now, str(size), str(income)])
    call_rows.sort(key=lambda r: (r[4], r[0]))
    visit_rows.sort(key=lambda r: (r[3], r[0]))
    _write_csv(RAW / "golden" / "register.csv",
               ["household_id", "phone", "district_id", "household_size", "monthly_income_sar", "recorded_on"],
               reg_rows)
    _write_csv(RAW / "golden" / "calls.csv", ["household_id", "phone", "district_id", "household_size", "recorded_on"],
               call_rows)
    _write_csv(RAW / "golden" / "visits.csv", ["household_id", "district_id", "household_size", "recorded_on"],
               visit_rows)
    _write_csv(REF / "golden_truth.csv", ["household_id", "phone", "district_id", "household_size",
                                          "monthly_income_sar"], truth)
    return {"households": len(ids), "calls": len(call_rows), "visits": len(visit_rows)}


# ---- Lab 4.3: weekly deliveries and a register change feed -------------------------------------------------------

WEEKS = {"w1": (dt.date(2026, 10, 1), dt.date(2026, 10, 7)), "w2": (dt.date(2026, 10, 8), dt.date(2026, 10, 14)),
         "w3": (dt.date(2026, 10, 15), dt.date(2026, 10, 21)), "w4": (dt.date(2026, 10, 22), dt.date(2026, 10, 31))}


def deliveries(taken: set[str]) -> dict:
    rng = random.Random(20270403)
    homes = sorted(_new_ids(rng, 3000, taken))
    by_branch = {b: homes[i::14] for i, b in enumerate(BRANCHES)}
    files: dict[tuple[str, str], list[list]] = {}
    n = 0
    for w, (a, z) in WEEKS.items():
        for b in BRANCHES:
            rows = []
            for _ in range(rng.randrange(95, 150)):
                n += 1
                d = a + dt.timedelta(days=rng.randrange((z - a).days + 1))
                p = rng.choice([1, 1, 2, 2, 2, 3])
                rows.append([f"L{n:06d}", rng.choice(by_branch[b]), d.isoformat(), str(p), f"{p * 12.0:.1f}"])
            rows.sort(key=lambda r: (r[2], r[0]))
            files[(b, w)] = rows
    header = ["log_id", "household_id", "handout_date", "parcels", "weight_kg"]
    arrivals = {"2026-10-08": [(b, "w1") for b in BRANCHES], "2026-10-15": [(b, "w2") for b in BRANCHES],
                "2026-10-22": [(b, "w3") for b in BRANCHES] + [("B07", "w2")],
                "2026-10-29": [(b, "w4") for b in BRANCHES if b != "B12"] + [("B11", "w3")],
                "2026-11-02": [("B12", "w4")]}
    root = RAW / "deliveries"
    corrected = None
    for day, items in arrivals.items():
        for b, w in items:
            rows = files[(b, w)]
            if day == "2026-10-29" and (b, w) == ("B11", "w3"):         # the branch corrects its week 3
                rows = [r[:] for r in rows]
                for r in rows[5:11]:
                    r[3] = str(int(r[3]) + 1)
                    r[4] = f"{int(r[3]) * 12.0:.1f}"
                del rows[20:23]
                for _ in range(2):
                    n += 1
                    rows.append([f"L{n:06d}", rng.choice(by_branch[b]), "2026-10-21", "1", "12.0"])
                rows.sort(key=lambda r: (r[2], r[0]))
                files[(b, w)] = corrected = rows
            _write_csv(root / day / f"{b}_2026-10-{w}.csv", header, rows)
    # the register of the October pilot: a copy at the end of September, its change feed, a copy at the end of October
    reg = {}
    for h in homes:
        reg[h] = {"household_id": h, "district_id": rng.choice(DISTRICTS), "household_size": str(rng.randrange(1, 11)),
                  "status": "active", "updated_at": (dt.datetime(2025, 1, 1) + dt.timedelta(
                      minutes=rng.randrange(0, 600 * 24 * 60))).isoformat(timespec="seconds")}
    cols = ["household_id", "district_id", "household_size", "status", "updated_at"]
    _write_csv(root / "register_2026-09-30.csv", cols, [[reg[h][c] for c in cols] for h in sorted(reg)])
    events, seq = [], 1000
    t0 = dt.datetime(2026, 10, 1, 8)
    new_ids = sorted(_new_ids(rng, 140, taken))
    ops = ["I"] * 140 + ["U"] * 300 + ["D"] * 36
    rng.shuffle(ops)
    alive = sorted(reg)
    ins = iter(new_ids)
    for op in ops:
        seq += 1
        t0 += dt.timedelta(minutes=rng.randrange(20, 120))
        ts = t0.isoformat(timespec="seconds")
        if op == "I":
            h = next(ins)
            row = {"household_id": h, "district_id": rng.choice(DISTRICTS),
                   "household_size": str(rng.randrange(1, 11)), "status": "active", "updated_at": ts}
            reg[h] = row
            alive.append(h)
            events.append({"seq": seq, "op": "insert", "household_id": h, "row": row})
        elif op == "U":
            h = rng.choice(alive)
            row = dict(reg[h])
            if rng.random() < .5:
                row["district_id"] = rng.choice(DISTRICTS)
            else:
                row["household_size"] = str(max(1, int(row["household_size"]) + rng.choice([-1, 1])))
            if rng.random() < .15:
                row["status"] = "closed"
            row["updated_at"] = ts
            reg[h] = row
            events.append({"seq": seq, "op": "update", "household_id": h, "row": row})
        else:   # consent withdrawn: the record is destroyed at the source, so the row disappears
            h = rng.choice(alive)
            alive.remove(h)
            del reg[h]
            events.append({"seq": seq, "op": "delete", "household_id": h, "row": None, "at": ts})
    part1, part2 = events[:300], events[260:]          # the second file repeats the last 40 events of the first
    for name, evs in (("register_changes_1.jsonl", part1), ("register_changes_2.jsonl", part2)):
        (root / name).write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in evs), encoding="utf-8",
                                 newline="\n")
    _write_csv(root / "register_2026-10-31.csv", cols, [[reg[h][c] for c in cols] for h in sorted(reg)])
    since = [[reg[h][c] for c in cols] for h in sorted(reg) if reg[h]["updated_at"] > "2026-09-30T23:59:59"]
    _write_csv(root / "register_updated_since_2026-09-30.csv", cols, since)
    return {"log_files": sum(len(v) for v in arrivals.values()), "events": len(events),
            "deletes": ops.count("D"), "inserts": ops.count("I"), "updates": ops.count("U"),
            "corrected_rows": len(corrected or [])}


def build() -> dict:
    taken = _register_ids()
    summary = {"stock": stock(), "intake": intake(taken), "golden": golden(taken), "deliveries": deliveries(taken)}
    return summary


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
