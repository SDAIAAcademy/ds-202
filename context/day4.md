---
course: "Data Acquisition, Preparation and Quality"
code: "DS-202"
version: "2027.4.2"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-202/slides/day4.html"
---

# Data Acquisition, Preparation and Quality

## Day 4: Validate, load and report

Rules that run on every rebuild, loads that can run twice, and a report that says what the dataset is good for

#### [day4#title] Validate, load and report

*SDAIA Academy · Data Acquisition, Preparation and Quality*

Day 4: Rules that run on every rebuild, loads that can run twice, and a report that says what the dataset is good for

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-202

#### [day4#review-day-3] One number, or a number with a range

*Review of Day 3*

**Question:** Complete cases give 1.985 parcels per eligible household per month; imputing within groups, 2.060; scenarios, 2.02 to 2.07. The standard is 2. What goes to the programmes director?

- A. 1.985: it uses only values that were recorded
- B. 2.060: it is the best estimate, so it is the answer
- C. 2.06, between 2.02 and 2.07, with the reason and the districts that stay below
- D. 2.02: the mean of the two methods, to be fair to both

#### [day4#agenda] Validate, load and report

*Today*

- **Session 1 · Quality dimensions as rules**: Completeness, validity, uniqueness and type, written from the data dictionary
- **Session 2 · Cross-field and cross-source checks**: Faults that show only between two fields or two sources, reported so a branch can act
- **Session 3 · Incremental loads and change capture**: Load only what is new, and make a second run change nothing
- **Session 4 · A data-quality report**: Row counts, rule results, what is missing, how far the estimate moves, what may leave

### Session 1: Quality dimensions as rules

#### [day4#s1] Quality dimensions as rules

*Session 1*

- Translate a data dictionary into column rules
- Name the quality dimension of each rule
- Run the suite on a build and read its failures

Course map: Day 4 of 4, session 1 of 4

#### [day4#repair-and-rule] A repair fixes this file. A rule protects every file after it

*Two different things*

- Day 2 parsed and reconciled what it found
- The next extract arrives with faults nobody has seen yet
- A **rule** states what must hold. A program checks it on every rebuild and says which rows break it

- **What you will show.** A set of rules, a rule suite, that passes on the clean build and fails, readably, on a corrupted batch.

#### [day4#dimensions] Each quality dimension, one question asked of the data, becomes a kind of rule

*Kinds of rule*

> **Recap.** The data dictionary gives each column's meaning, type and allowed values; the grain is what one row stands for.

| Dimension | The question | A rule for the joined table |
| --- | --- | --- |
| **Type** | Is it the kind of value the column holds? | `handout_date` is written YYYY-MM-DD |
| **Completeness** | Is a required value there? | `household_key` is never blank |
| **Validity** | Is it a value the dictionary allows? | `parcels` between 1 and 3 |
| **Uniqueness** | Does a key identify one row? | `log_id` never repeats |
| **Consistency** | Do fields and sources agree? | weight is 9 to 15 kg per parcel |

#### [day4#dictionary-to-rules] The data dictionary, written so that a program can check it

*Rules from the dictionary*

```python
# file: Lab 4.1 · Pandera
schema = pa.DataFrameSchema({
  "log_id": pa.Column(str, unique=True),
  "parcels": pa.Column(
      int, pa.Check.in_range(1, 3)),
  "weight_kg": pa.Column(
      float, pa.Check.in_range(5, 50),
      nullable=True),
  "handout_date": pa.Column(
      str, pa.Check.str_matches(ISO)),
}, strict=True)
schema.validate(df, lazy=True)
```

- "Required: yes" in the dictionary is `nullable=False`, the default: the completeness rule
- `strict=True`: a missing or an extra column fails
- `lazy=True`: every rule runs, and all failures come back together
- Dates stay text with a pattern: a date in another layout fails; it is not guessed

#### [day4#readable-failure] A failure that reads like a sentence

*Failures people can act on*

| Rule | Column | Rows | Examples |
| --- | --- | --- | --- |
| uniqueness: no value repeats | log_id | 2 | B01-0007639 |
| completeness: no value is missing | household_key | 3 |  |
| validity: parcels between 1 and 3 | parcels | 4 | 9 |
| validity: district_id is one of the 30 districts | district_id | 2 | D99 |
| type: handout_date is a date written YYYY-MM-DD | handout_date | 5 | 03/07/2026 |

2,000 rows of the clean build, broken on purpose in five places.

#### [day4#never-failed] A suite that has never failed has never been tested

*Testing the test*

- The suite passes on all 73,264 rows of the clean build. That proves little
- A mistyped pattern, or a range too wide, passes every build for ever
- Break a copy on purpose, one fault per rule, and watch each rule fail
- Decide in advance, per rule: does a failure **stop** the build, or **warn**?

> **What goes wrong.** A suite written from the cleaned data, so that it passes, describes this file and protects nothing.

#### [day4#valid-not-true] Valid is not the same as true

*The limit of a rule*

**0** rows of the clean build fail "household_size between 1 and 20"

- Day 3: the audit found recorded sizes that differ from verified ones
- Every one of those sizes is a whole number between 1 and 20
- A rule tests what a value **may be**. Whether it **is** so needs a second measurement

#### [day4#check-dimension] Which rule, and which dimension?

*Checkpoint*

**Question:** In the joined table, one row is one handout, and a household has many handouts. A week of one branch is uploaded twice. Which rule catches it?

- A. Uniqueness of `household_key`
- B. Uniqueness of `log_id`
- C. Completeness of `log_id`
- D. Validity of `handout_date`

#### [day4#lab-4-1] Rules for the joined table

Lab 4.1 · 25 min

Write type, range, uniqueness and completeness rules for the joined table from its data dictionary, run them on the clean build, and watch each fail on a copy you break.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_1_write_type_range.ipynb)

- [ ] Types and completeness from the dictionary (7 min)
- [ ] Range and validity rules (6 min)
- [ ] Uniqueness (4 min)
- [ ] Run on the clean build and on a broken copy (8 min)
- [ ] ✱ Stretch: Which rules stop the build and which only warn?

### Session 2: Cross-field and cross-source checks

#### [day4#s2] Cross-field and cross-source checks

*Session 2*

- Write rules across two fields
- Write a rule across two sources
- Produce a failure report a data owner can act on

Course map: Day 4 of 4, session 2 of 4

#### [day4#october-batch] A new batch arrives, and seven column rules fail

*The first week of October*

| Rule that fails | Rows |
| --- | --- |
| validity: weight_kg between 5 and 50 | 278 |
| completeness: household_key | 60 |
| uniqueness: log_id | 50 |
| validity: parcels between 1 and 3 | 40 |
| validity: district_id | 20 |
| type: handout_date | 15 |
| validity: household_size | 12 |

- 4,180 rows, built as the quarter was
- Each line names what somebody can fix
- Look again at the first line: 278 handouts above 50 kg. Is that all that is wrong with those rows?

#### [day4#pounds-inside-range] What else is wrong at B05?

*What a column rule cannot see*

**278 · 377** rows of B05 caught by "5 to 50 kg", and rows of B05 that are wrong

- B05 sent pounds: a parcel of about 12 kg is about 26 pounds
- One parcel in pounds: 26, **inside** 5 to 50. Passes
- Two or three parcels: 53 or 79. Most fail
- The value is fine on its own. It is wrong **for its number of parcels**

#### [day4#cross-field] Two rules across fields

*Consistency*

```python
# file: Lab 4.2
def not_per_parcel(df):
    ok = df.parcels.between(1, 3)
    per = df.weight_kg / df.parcels.where(ok)
    return df[per.notna()
              & ~per.between(9, 15)]

def before_registration(df):
    return df[date(df.handout_date)
              < date(df.registered_on)]
```

- 9 to 15 kg per parcel: all **377** rows of B05, and no row of any other branch
- Handout before registration: **30** rows in 12 branches: a wrong key or a wrong date
- Each rule skips rows that another rule already reports, so one fault gives one line

#### [day4#cross-source] A branch cannot hand out more food than it received

*Rules across sources*

| Item | Value |
| --- | --- |
| B05 · received in the week | 9,574 kg |
| B05 · handed out, as recorded | 20,005 kg |

- The logs say what went out; the donations source says what came in. No single table holds both
- Compare in one unit, per week, one row per branch
- It catches a whole class of faults that leave every row plausible

#### [day4#failure-report] A failure report says whose rows, and what to look at

*Reporting failures*

| Rule | Rows | Whose | What to look at |
| --- | --- | --- | --- |
| consistency: 9 to 15 kg per parcel | 377 | B05: 377 | median 26.4 per parcel: pounds entered as kilograms? |
| consistency: handout on or after registration | 30 | 12 branches | the household id or the date of these handouts |
| consistency across sources: handed out no more than received | 1 | B05 | handed 20,005 kg, received 9,574 kg |

> **Ten lines:** seven from column rules, three from yours. A line that names the branch gets fixed.

#### [day4#check-cross-field] Which rule finds it?

*Checkpoint*

**Question:** From 7 to 9 August a branch writes dates as month/day/year; the build reads that branch as day/month/year. Every date parses, and every one falls inside the quarter. Which rule is most likely to show the fault?

- A. Type: the date matches the pattern of the file
- B. Completeness: no date is missing
- C. Validity: the date is inside the quarter
- D. Consistency: rows per branch per day against that branch's usual pattern

#### [day4#lab-4-2] Three rules across fields and sources

Lab 4.2 · 25 min

Run the column rules on a corrupted October batch, add two cross-field rules and one cross-source rule that catch what they miss, and write a failure report that says which branch must fix what.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_2_add_three_consistency.ipynb)

- [ ] Run the column rules on the corrupted batch (5 min)
- [ ] Two rules across fields (8 min)
- [ ] One rule across sources (7 min)
- [ ] A failure report a branch can act on (5 min)
- [ ] ✱ Stretch: Reject the batch or quarantine the rows?

### Session 3: Incremental loads and change capture

#### [day4#s3] Incremental loads and change capture

*Session 3*

- Show why an append load is not safe to re-run
- Overwrite a partition so that a re-run changes nothing
- Apply a change feed in order from a watermark, deletes included

Course map: Day 4 of 4, session 3 of 4

#### [day4#weekly-deliveries] Load only what is new, and make a second run change nothing

*From October, every week*

- Branches now send their logs every week; the register is copied every night
- Loading only what is new, an incremental load, is fast, and easy to get wrong
- A file arrives twice, a week comes back corrected, a scheduler re-runs a load after a time-out

- **Safe to re-run.** A load is idempotent when running it twice gives the same table as once: the only safe kind for a scheduler that retries.

#### [day4#append-twice] An append load adds whatever it is given, and no error appears anywhere

*Appending*

**6,947 · 7,238 · 8,976** rows of October: right; appended once; appended again after a re-run

- Once: B07's week 2 arrived twice and B11's week 3 sits beside its correction
- After the re-run: 3,907 rows carry a log id that appears more than once
- Every October count is too high, by an amount the scheduler decides

#### [day4#partition-overwrite] Delete the branch and week, then insert the file

*Replacing, not adding*

```python
# file: Lab 4.3 · overwrite
def overwrite_partition(table, path):
    branch, week = partition_of(path)
    keep = table[~((table.branch_id == branch)
                   & (table.week == week))]
    return pd.concat([keep, read(path)])
```

- The unit the source delivers, here a branch and week, is a partition: a second arrival replaces the first
- Loaded once, twice, or with one day re-run: the same table, 6,947 rows in 56 partitions
- B11's corrected week has 147 rows; updating rows by log id would keep the 3 rows the branch removed

#### [day4#cdc-feed] Change data capture (CDC): copy the changes, deletes included, in order

*The register, every night*

| seq | op | row |
| --- | --- | --- |
| 1001 | delete | none: consent withdrawn |
| 1002 | update | D23, size 1, active |
| 1003 | update | D17, size 6, closed |
| 1004 | insert | a new household |
| … | … | … |

- The change feed numbers every insert, update and delete. October: 476 events, 140 inserts, 300 updates, 36 deletes
- Apply in `seq` order; the last seq applied is the watermark, and anything at or below it is skipped
- The second file repeated 40 events, as an "at least once" feed may: skipped
- The copy equals the register of 31 October: 3,104 households

#### [day4#updated-since-misses] A copy of the rows "updated since" cannot see a deleted row

*Copying what changed*

**36 of 36** households deleted at the source in October that stay in the copy

- A deleted row has no "updated" row to send
- These households withdrew their consent: keeping them breaks a promise and inflates every count
- Use a change feed with deletes, a delete flag at the source, or a periodic full reload compared by key

#### [day4#check-load] Which change makes the load safe to re-run?

*Checkpoint*

**Question:** A nightly job appends each branch's weekly file to the logs table. The scheduler re-ran Monday's job after a time-out, and B11 re-sent week 3 corrected, under the same file name. Which change makes the load safe?

- A. Drop exact duplicate rows after each load
- B. Delete the branch and week, then insert the file
- C. Load only file names not seen before
- D. Stop the scheduler from retrying

#### [day4#lab-4-3] Load it twice, get the same table

Lab 4.3 · 25 min

Load weekly branch files by appending and by overwriting each branch-week partition, compare fingerprints across re-runs, apply the register's change feed in order from a watermark, and show what a copy of the rows updated since a date misses.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_3_load_batches_idempotent.ipynb)

- [ ] An append load, run twice (4 min)
- [ ] Overwrite by partition: branch and week (8 min)
- [ ] Apply the change feed in order, with a watermark (8 min)
- [ ] The load log, and what an "updated since" copy misses (5 min)
- [ ] ✱ Stretch: Merge on the key instead of overwriting the partition

### Session 4: A data-quality report

#### [day4#s4] A data-quality report

*Session 4*

- Rebuild a dataset from raw sources with one command
- Draft a data-quality report from the build outputs
- Classify outputs and choose a capstone question

Course map: Day 4 of 4, session 4 of 4

#### [day4#one-command] One command: raw files in, the dataset and its evidence out

*Rebuildable*

1. **1 · Read** the raw sources, exactly as they arrived
2. **2 · Clean and join** each step counts its rows; rows without a household are set aside
3. **3 · Check** every rule runs on the result
4. **4 · Write** tables without names, the join log, the rule results, the report

- `uv run python build_dataset.py`: under a minute on a laptop for 40,000 registrations and 210,000 log rows
- Nothing is edited by hand between raw files and outputs
- Each rebuild is compared with the last: same rows, same content

#### [day4#keyed-hash] Minimise, replace identifiers, generalise what travels

*Personal data in the build*

> **Recap.** A pseudonym replaces an identifier with a code; a keyed hash makes the code with a secret key, so only its holder can link them.

- **Minimise.** Name, phone and ID number serve matching, then leave. The dataset keeps a household key.
- **Replace.** HMAC (hash-based message authentication code), its key outside the repository. A plain hash falls to a list of known ID numbers.
- **Generalise.** Exact date, district and size single out most households; the year and a size band, almost none.

Pseudonymised data is still personal data: a household table travels only under an agreement.

#### [day4#report-parts] The quality report: six parts, read before any number is used

*One page*

| Part | Says | Comes from |
| --- | --- | --- |
| 1 · Headline | the estimate, its range, the standard | Day 3 |
| 2 · Question and population | who is counted, for which period | Lab 1.1 |
| 3 · Sources | owner, refresh date, classification | the provenance records |
| 4 · Row counts per step | what went in, what was set aside and why | the join log |
| 5 · Rules | how many ran, which failed | the rule results |
| 6 · Limits | what the dataset cannot support | you |

#### [day4#no-typed-number] No number in the report is typed by hand

*Numbers from the build*

```python
# file: Lab 4.4
def headline(facts):
    lo, hi = facts["range"]
    return (f"an estimated "
            f"{facts['recommended']} parcels "
            f"per eligible household per month "
            f"(plausible range {lo} to {hi}; "
            f"standard {facts['standard']})")
```

- A typed number stays when the next rebuild changes the data
- The lab checks it: every number in your headline must occur in the facts the build wrote
- An AI-assistant may improve the wording after your draft exists. The numbers still come from the build

#### [day4#limits] Limits: what this dataset cannot support

*Part 6*

- Household size is missing for **18.1%** of the 35,665 households, and more often for large ones
- For D09, D17 and D24 the verdict against the standard depends on the assumption: **undecided**
- B12 sent no rows for 10 to 18 August: its districts look less served than they were
- 811 log rows are set aside, not counted: 732 match no household, 79 are dated before registration
- D29 and D30 have no row in the open table of 2022: coverage of need cannot be stated there
- Sizes are reported by households and not verified

#### [day4#what-may-leave] Before a file is committed or attached, a program looks at it

*What may leave*

| Build output | Grain | Decision |
| --- | --- | --- |
| join_log.csv, rule_results.csv, the report | counts and totals | may leave |
| households.csv, handouts_q3.csv | household, pseudonymised | only under an agreement, generalised |
| set_aside.csv | log row, keys as typed | stays inside |

- Set-aside rows keep each key as typed, so the branch can repair it: useful inside, unfit to travel
- A scan for identifier patterns in every output is one more rule of the build

#### [day4#capstone-questions] A second city, the same four kinds of source, other faults

*The capstone*

- **Question A.** Parcels per eligible household per month, by district, in the second quarter of 2026.
- **Question B.** Kilograms handed out per household member, by branch, against kilograms received.
- **Question C.** Share of eligible households that received no parcel in the quarter, by registration channel.

- You deliver a public repository that rebuilds with one command, and defend it in eight minutes
- During the defence the assessor corrupts one input file; you show which rule fails and why
- No raw personal field is committed, synthetic or not

#### [day4#check-report] Which sentence belongs in the report?

*Checkpoint*

**Question:** The build ran, every rule passed, and the estimate is 2.06 with a range of 2.02 to 2.07. Which sentence should open the limits section?

- A. All rules passed, so the data is correct
- B. The data has some quality issues that should be kept in mind
- C. Size is missing for 18.1% of households; three districts are undecided
- D. The network delivers 2.060 parcels, above the standard

#### [day4#lab-4-4] The quality report

Lab 4.4 · 25 min

Run the reference build with one command, draft the quality report from its outputs and from the findings of the four days, decide which outputs may leave the analysis environment, and choose your capstone question.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_4_draft_quality_report.ipynb)

- [ ] Rebuild from the raw sources with one command (5 min)
- [ ] Draft the report from the build outputs (10 min)
- [ ] What may leave the analysis environment (5 min)
- [ ] Choose your capstone question (5 min)
- [ ] ✱ Stretch: Corrupt one input file and rebuild

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Rules run every time.** Written from the dictionary, named by dimension, tested on a broken copy. Some faults show only between two fields or two sources.
- **Load twice, same table.** Overwrite a partition; apply a change feed in order from a watermark. An "updated since" copy cannot see a delete.
- **The report is built, the limits are written.** Numbers from the build. Limits from you: the fault, its size, what it does to the decision.

#### [day4#next] Your repository, rebuilt live

*Next · Capstone*

- Choose question A, B or C and build from the raw files of the second city
- One command; a provenance file; a rule suite; a README with row counts, rule results and the range of your estimate
- Eight minutes of defence, four of questions, and one input file corrupted by the assessor
