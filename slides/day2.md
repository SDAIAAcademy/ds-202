---
course: "Data Acquisition, Preparation and Quality"
code: "DS-202"
version: "2027.4.2"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-202/slides/day2.html"
---

# Data Acquisition, Preparation and Quality

## Day 2: Extract, parse and reconcile

A complete extract, forms parsed without a lost value, records matched without a key, one record per household

#### [day2#title] Extract, parse and reconcile

*SDAIA Academy · Data Acquisition, Preparation and Quality*

Day 2: A complete extract, forms parsed without a lost value, records matched without a key, one record per household

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-202

#### [day2#review-day-1] A count that nobody can check

*Review of Day 1*

**Question:** The inventory shows 210,000 log rows from 14 files; the logs state no total. What may you say?

- A. The logs are complete: 210,000 rows arrived
- B. 210,000 rows arrived; whether any are missing or doubled is unknown
- C. The logs are wrong: a round number is suspicious
- D. The logs cannot be used until the branches state totals

#### [day2#agenda] Extract, parse and reconcile

*Today*

- **Session 1 · Paging, retries and complete extracts**: Four checks prove a paged extract complete; retries have a limit, and a failure stops the build loudly
- **Session 2 · Parsing traps in forms and CSV files**: The separator, the quoting and the type of a key belong to the source: decide per system, test, count
- **Session 3 · Matching without a clean key**: Block, score and choose a threshold on labelled pairs: a false match costs most
- **Session 4 · Golden records and survivorship rules**: Source rank for what one source measures better, recency for what changes, and a source for every value

### Session 1: Paging, retries and complete extracts

#### [day2#s1] Paging, retries and complete extracts

*Session 1*

- Prove a paged extract complete with four checks
- Retry only what may pass, with backoff, a limit and Retry-After
- Split a window the service caps, and stop with an alert when retries run out

Course map: Day 2 of 4, session 1 of 4

#### [day2#cap-per-window] One request for the quarter returns 2,500 records of 6,893, and no error

*The stock-movements API*

```python
# file: Lab 2.1 · the fifth page
{"data": [... 500 records],
 "next": None,
 "total": 6893,
 "truncated": True}
```

- The service returns at most 2,500 records per window: five pages of 500
- The last page says `next` is null, so a loop ends cleanly
- Only the count fails: 2,500 distinct ids against a total of 6,893
- Split the window by month: 2,310 + 2,196 + 2,387 = 6,893, each under the cap

#### [day2#page-or-cursor] What happens to the pages when records arrive during the read?

*Reading a growing table*

- **Page numbers.** "Rows 401 to 600" of a table that grows. A new record shifts the rows after it: the next page repeats a row; a deletion skips one.
- **A marker in the answer.** The answer says "continue after this record": a cursor. New arrivals do not move what is left to read.

#### [day2#cursor-proof] Four checks prove a paged extract complete

*Proving the end*

1. **Chain:** every request sent the cursor the answer before returned
2. **End:** the last answer's next cursor is null
3. **Keys:** no id twice, or the repeats counted and dropped
4. **Count:** distinct ids equal the total the source states, or a count from a second route

#### [day2#paging-log] The stock-movements API reports 2,346 records: was the retrieval complete?

*Read the log, then decide*

| Request | Cursor sent | Records (ids) | Next cursor |
| --- | --- | --- | --- |
| 1 | none | 500 (1 to 500) | c1 |
| 2 | c1 | 500 (501 to 1,000) | c2 |
| 3 | c2 | 500 (1,001 to 1,500) | c3 |
| 4 | c4 | 346 (2,001 to 2,346) | null |

> **No.** The end check passes and the keys are unique, but request 4 sent `c4` where the answer before returned `c3`. Ids 1,501 to 2,000 were never asked for: 1,846 received of 2,346.

#### [day2#retry-backoff] Retry only what may pass next time, wait longer each time, and stop at a limit

*When the source is busy*

| Attempt | Answer | Wait before the next |
| --- | --- | --- |
| 1 | 503 busy | 1 s |
| 2 | 503 busy | 2 s |
| 3 | timeout | 4 s |
| 4 | 429 too many | 8 s, the cap |
| 5 | 503 busy | none: give up |

- **Retry:** 503, 429 and timeouts. **Never:** 400, 401, 404; asking again gives the same answer
- The wait doubles up to a cap, exponential backoff, plus random jitter so clients do not retry in step
- A 429 with `Retry-After: 4`: wait at least 4 s, whatever your own schedule says
- Five attempts and 15 seconds of waiting, then the run stops

#### [day2#retry-alert] A failed extract stops the build and tells a person; it never continues with what it has

*When retries run out*

- **What goes wrong.** The loop catches the last error, logs a warning and moves on. The build, the script that remakes the dataset, finishes green with a page missing.
- **The alert.** Source, request and cursor, attempts and the last answer, the time of the last good extract, and the owner to call, by role. The build keeps yesterday's extract and says so.

#### [day2#extraction-log] The extraction log: one line per window, with its four checks, retries and waits

*Evidence of a complete extract*

| Window | Pages | Records | Total | Four checks | Retries | Waited |
| --- | --- | --- | --- | --- | --- | --- |
| July | 5 | 2,310 | 2,310 | pass | 2 × 429 | 8.0 s |
| August | 5 | 2,196 | 2,196 | pass | 503, timeout, 503 | 2.3 s |
| September | 5 | 2,387 | 2,387 | pass | 2 × 503 | 1.4 s |
| Quarter | 15 | 6,893 | 6,893 | pass | 7 | 11.7 s |

On a night of outage, September answers 503 five times: the run stops, alerts the warehouse systems engineer and keeps the last good extract.

#### [day2#check-extract] Five pages, a null cursor, and a count that does not match

*Checkpoint*

**Question:** A quarter's extract returns five pages, the last with a null next cursor, no id twice: 2,500 records. The API states a total of 6,893. What do you do?

- A. Accept it: the chain and the end check pass
- B. Retry the same request with longer waits
- C. Split the window under the cap, and accept each part only when its count equals its total
- D. Ignore the total: the service reports it wrongly

#### [day2#lab-2-1] A complete extract, or a loud failure

Lab 2.1 · 25 min

Chain the cursors of a simulated stock-movements API and prove each window complete, write a retry policy with backoff, jitter and Retry-After, split a quarter that the service caps, and stop with an alert for a person when retries run out.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_1_page_api_complete.ipynb)

- [ ] Chain the cursors and run the four checks (6 min)
- [ ] A retry policy: what to retry, how long to wait, when to stop (7 min)
- [ ] Find the cap and split the window (6 min)
- [ ] The extraction log, and a night that must fail loudly (6 min)
- [ ] ✱ Stretch: Retry-After against your own wait

### Session 2: Parsing traps in forms and CSV files

#### [day2#s2] Parsing traps in forms and CSV files

*Session 2*

- Count the fields of every row and set aside rows a comma broke
- Parse amounts written with three conventions and Arabic-Indic digits, tested against known values
- Keep identifiers as text and test the cardinality of a join
- Write a parse log that adds up to the rows read

Course map: Day 2 of 4, session 2 of 4

#### [day2#three-states] Bytes first: the register extract mixes encodings, so it is decoded line by line

*The register's encodings*

| State of a line | Lines | Rule |
| --- | --- | --- |
| UTF-8, correct | 34,542 | keep |
| Windows-1256 bytes (B03, B11) | 5,458 | UTF-8 fails, so decode as Windows-1256 |
| UTF-8 decoded twice (B06) | 2,732 names | undo the wrong step |

> **What goes wrong.** Reading it all as Windows-1256 raises no error: every byte is a letter there. `G.registry_text()` decodes line by line and counts each state.

#### [day2#quoted-commas] A comma inside a field is safe only inside quotes

*1,300 intake forms from three collection systems*

> **Recap.** A CSV (comma-separated values) file holds one record per line, its fields separated by commas.

```
# file: intake_2026-10.csv
000192,A,…,D14,6,,"lives alone, cannot carry"
00008,C,…,D22,4,٣٬٤٥٠ ر.س,lives alone, cannot carry
```

- A field holding a comma, a quote or a line break goes in quotes (RFC 4180). A and B quote; C does not: 38 rows have 10 fields
- pandas stops at line 30; told to skip bad lines it returns 1,262 rows and no count of the 38
- Read with the `csv` module, count the fields of every row, and set the 38 aside with a reason

#### [day2#separators] 2.400,50 and 2,400.50 are the same income: the separator belongs to the system

*One amount, three ways of writing it*

| System | Writes | Thousands · decimals |
| --- | --- | --- |
| A · tablet app, English settings | `SAR 2,400` · `2,400.50` · `2400` | comma · dot |
| B · spreadsheet, European settings | `2.400,50` · `3.650` | dot · comma |
| C · forms typed in Arabic | ٢٬٤٠٠ ر.س · `2٬400` | ٬ · ٫ |

Decide per system from its own rows: in B a comma is always followed by two digits and a dot by three, so the comma is the decimal mark.

#### [day2#currency-text] One line of code blanked 871 written amounts and created 109 incomes under 100 SAR

*What a quick conversion does*

```python
# file: the quick way
pd.to_numeric(forms.monthly_income,
              errors="coerce")
```

- `SAR 2,400` and every amount in Arabic-Indic digits become blank, with no count
- B's `3.650` becomes 3.65 SAR: plausible, and enough to make any household eligible
- The rule: remove the currency text, map digits and separators for the system, convert, and test against amounts you know

#### [day2#digits-hide] A number typed in Arabic-Indic digits is a different string until a rule maps it

*Digits are text too*

**39,851 → 39,820** distinct national IDs in the register, before and after the digit rule

- One branch typed 2,784 ID numbers as ١٠٩٠…: 31 households counted twice
- System C writes six amounts in ten, and some phones, in the same digits
- Map ٠ to ٩ to 0 to 9 in every key and amount before you compare or convert

#### [day2#leading-zeros] Read as a number, form 000123 and form 00123 become the same form

*Identifiers made of digits*

```python
# file: Lab 2.2 · keys
pd.read_csv(f)             # 930 distinct of 1,262
pd.read_csv(f, dtype=str)  # 1,262 distinct
forms.merge(slips, on="form_no",
            validate="one_to_one")
```

- System A numbers its forms 000001 onwards, system C 00001 onwards: as numbers they collide
- The join to the delivery slips then returns 1,964 rows for 1,262 forms
- An identifier made of digits is still text: form numbers, phones, national IDs

#### [day2#parse-log] The parse log: every form is on one line, with a reason

*The evidence of the session*

| System | Amount parsed | Blank on the form | Row set aside |
| --- | --- | --- | --- |
| A | 501 | 19 | 0 |
| B | 390 | 20 | 0 |
| C | 318 | 14 | 38: unquoted comma |
| All | 1,209 | 53 | 38 |

1,300 = 1,209 + 53 + 38. The build's join log closes the same way: 210,000 log rows = 380 copies + 811 set aside + 208,809 joined.

#### [day2#check-parse] A conversion without an error

*Checkpoint*

**Question:** System B writes amounts such as `2.400,50` and `3.650`. A loader runs `pd.to_numeric` on the column and reports no error. What did `3.650` become, and what is the fix?

- A. 3,650 SAR; nothing needs fixing
- B. 3.65 SAR; swap B's separators before converting, then test against known amounts
- C. Nothing: the loader would have stopped
- D. A blank; fill it with the median income

#### [day2#lab-2-2] 1,300 forms, every value accounted for

Lab 2.2 · 25 min

Read 1,300 intake forms from three collection systems, set aside the rows an unquoted comma broke, parse incomes written with different separators, currency text and Arabic-Indic digits, keep form numbers and phones as text, and write a parse log that adds up.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_2_parse_intake_forms.ipynb)

- [ ] Count the fields of every line; set aside the lines a comma broke (6 min)
- [ ] Parse amounts per system (8 min)
- [ ] Keys stay text (5 min)
- [ ] The parse log (6 min)
- [ ] ✱ Stretch: Repair the lines whose extra comma is in the note

### Session 3: Matching without a clean key

#### [day2#s3] Matching without a clean key

*Session 3*

- Block and score candidate pairs
- Measure false matches and missed matches on labelled pairs
- Choose a threshold and state its cost

Course map: Day 2 of 4, session 3 of 4

#### [day2#no-key] 300 handouts were written on paper, with a name and no id

*The problem*

- A satellite point of B04 and B05 in Ramadan: a name, a district, a phone for 78%
- 4,937 active households of the two branches to search
- Staff labelled 848 candidate pairs by hand: 255 true, 593 not

- **Two errors, two prices.** **Missed match:** a handout stays uncounted, and you can see it.
  **False match:** one family is credited with another's parcels, and it looks like a success.

#### [day2#block-score-decide] Matching a walk-in to a household takes three steps

*Without a key*

1. **1 · Block** compare only pairs that agree on a reliable field: the district
2. **2 · Score** how alike the two names are, from 0 to 100
3. **3 · Decide** accept, reject, or send to a person

Blocking: 311,703 candidate pairs instead of 1,481,100, and all 255 true pairs survive it.

#### [day2#threshold-trade] Raise the threshold on the name score: what happens to the two errors?

*On 367 labelled same-district pairs*

| Rule | Accepted | False | False-match rate | Missed of 255 |
| --- | --- | --- | --- | --- |
| name score ≥ 70 | 331 | 102 | 30.8% | 26 |
| name score ≥ 85 | 145 | 16 | 11.0% | 126 |
| name score ≥ 95 | 125 | 5 | 4.0% | 135 |

> **No threshold gives both.** Even at 95, five accepted pairs are the wrong household, and more than half of the true pairs are missed.

#### [day2#second-field] A second field breaks the trade

*Adding the phone*

**173 · 0** pairs accepted and false matches, when names are alike and phones agree on nine of ten digits

- Two fields that agree by accident are rare; one field that agrees by accident is common
- 82 true pairs are not accepted: mostly walk-ins who gave no phone
- They go to a **review queue** for a person, not through a lower threshold

#### [day2#three-outcomes] Accept, reject, or ask a person

*Reporting a match*

- **Accept automatically.** The rule that showed no false match on labelled pairs. 173 of 300 walk-ins.
- **Review.** Likely names without a phone, or several candidates. A person decides, and the decision is recorded.
- **Leave unmatched.** 45 walk-ins are new households. An unmatched record is an honest result.

> **Report it like a join:** 300 records in, so many matched by rule, so many by review, so many unmatched.

#### [day2#check-threshold] Which rule goes into the build?

*Checkpoint*

**Question:** A false match credits one family with another's parcels. On labelled same-district pairs: name ≥ 70 accepts 331 with 102 false; name ≥ 95 accepts 125 with 5 false; name and phone accepts 173 with 0 false. Which do you automate?

- A. Name ≥ 70: it finds the most matches
- B. Name ≥ 95: 4.0% false is good enough
- C. Name and phone, with the rest sent to review
- D. None: match all 300 by hand

#### [day2#lab-2-3] 300 records without a key

Lab 2.3 · 25 min

Match 300 walk-in records to the register of two branches by normalised name, measure false and missed matches on staff-labelled pairs at three thresholds, add the phone as a second field, and choose the rule to run.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_3_match_300_records.ipynb)

- [ ] Normalise and block (5 min)
- [ ] Score the candidate pairs (6 min)
- [ ] False matches at three thresholds (7 min)
- [ ] Add the phone, measure again, choose (7 min)
- [ ] ✱ Stretch: The review queue

### Session 4: Golden records and survivorship rules

#### [day2#s4] Golden records and survivorship rules

*Session 4*

- Stack sources with their source and date, and find the conflicts
- Choose source rank or recency field by field, with a tie-break
- Keep the source and date of every surviving value, and log what each source supplied

Course map: Day 2 of 4, session 4 of 4

#### [day2#golden-why] Three sources hold the same 900 households, and they disagree

*Before a home-delivery pilot*

| Source | What it holds | Rows |
| --- | --- | --- |
| register | what the household reported when it registered | 900 |
| call centre | updates of 2026: phone, district, sometimes a size | 662 |
| home visits | a size counted in the home, a district seen | 318 |

Linked by household id, they disagree on the phone for 202 households, the district for 79, the size for 109.

One record per household, built from all three, is its golden record, or master record.

#### [day2#master-record-rules] A survivorship rule decides, field by field, which value survives, and why

*Three sources, one record*

| Field | Rule | Because |
| --- | --- | --- |
| phone | recency | it changes; the latest is best |
| district | recency | households move |
| size | rank: visit, register, call | counted at a visit, reported on a call |
| income | rank: register | nothing else asks |

- **Source rank:** the most trusted source with a value wins, whatever its date
- **Recency:** the most recent value wins
- A blank never wins; a tie goes to the later date, or to review
- Every surviving value keeps its source and date: its lineage

#### [day2#master-record-example] Which value survives in each field?

*One household, three records*

| Field | Register, 2023 | Walk-in form, March 2026 | Home visit, Sept. 2026 |
| --- | --- | --- | --- |
| phone | ending 870 | ending 225 | blank |
| district | D11 | D12 | D12 |
| size | 5 | 7 | 6 |
| income | 4,800 | blank | blank |

The register alone says 5 members in D11 on an old phone. The master record says 6 members in D12 on the phone ending 225, and names the source of each value.

#### [day2#whole-row-fails] Keep one whole row per household: the first, or the newest?

*A simpler rule*

| Rule, on households whose sources disagree | Phone right | District right | Size right |
| --- | --- | --- | --- |
| the first registration | 5.9% | 0.0% | 66.1% |
| the newest record, whatever its source | 87.1% | 100% | 39.4% |

Neither suits every field. The newest record also leaves the size blank for 228 households: its call did not ask. A blank must never win over a value.

#### [day2#rank-vs-recency] Recency or source rank, field by field

*One rule per field*

| Field, on households whose sources disagree | Recency | Rank: visit, register, call |
| --- | --- | --- |
| phone | **93.6%** | 5.9% |
| district | **100%** | 38.0% |
| size | 42.2% | **89.0%** |

> **The network's rules:** phone and district by recency, size by rank. Over all 900 households: 79.9%, 94.3% and 95.7% right. One phone in five is still wrong, because no source holds the new number.

#### [day2#survivorship-log] The survivorship log counts what each source supplied

*Lineage*

| Field | Rule | Values by source |
| --- | --- | --- |
| phone | recency | call 506 · register 394 |
| district | recency | call 476 · register 256 · visit 168 |
| size | rank | register 582 · visit 318 |
| income | rank | register 900 |

- Each field adds up to 900: every household has a value and its source
- Ties go to the later date, then the source name, so shuffled input gives the same table

#### [day2#check-survivorship] Which rule for the household size?

*Checkpoint*

**Question:** The register has a size for every household; the call centre for about a third, newer and often counting relatives who stay for a while; home visits for a third, counted in the home. Which rule do you write for the size?

- A. Visit first, then register, then call centre, whatever the dates
- B. The most recent value wins
- C. The register's value: it is complete
- D. The average of the sources that have a value

#### [day2#lab-2-4] One record per household, and the reason for every value

Lab 2.4 · 25 min

Stack the register, call-centre updates and home visits of 900 households, measure two whole-row rules, write survivorship rules field by field, and keep the source and date of every value in a survivorship log that does not depend on the order of the input.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_4_build_golden_records.ipynb)

- [ ] Stack the records and find the conflicts (5 min)
- [ ] Two whole-row rules (5 min)
- [ ] Field by field: source rank or recency (9 min)
- [ ] Lineage, the survivorship log, and the same table twice (6 min)
- [ ] ✱ Stretch: A phone too old to trust

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Complete, or a loud failure.** Four checks per window. A cap, a busy answer or an outage never becomes a quiet partial extract.
- **Every row on one line of a log.** 1,300 forms = 1,209 parsed + 53 blank + 38 set aside. A conversion without a count is a guess.
- **A rule per field, with its source.** Recency for the phone, rank for the size, and a source and date beside every value.

#### [day2#next] Missing data and measurement: how far can the headline move?

*Next · Day 3*

- Household size is blank for 18% of the population of the question
- Three reasons for a blank, and an audit drawn at two rates
- Three estimates of one number, then a range you can defend
- Sizes that are recorded and wrong, and a scale that was replaced
