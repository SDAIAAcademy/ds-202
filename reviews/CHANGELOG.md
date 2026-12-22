# Changes

## 2027.6.0 (2026-12-22)

The course now states its marks. Text only: no lab, data, outcome, checkpoint key or practice question changed.

- The README, the capstone brief and the rubric slide say how the course is assessed: the capstone on its rubric counts for 75% and the live defence, with a rebuild from raw files, for 25%. Passing needs 70% overall and at least 60% on the capstone rubric.

## 2027.5.0 (2026-12-20)

The course text promises only what the course has. No lab computation, data file, practice question or answer key changed.

- Removed: the supervised entry quiz and exit check, which the course does not contain, from the README, the labs README, the pre-work notebook, the notes of day 1 and the agenda of the capstone day. The time of the exit check goes to questions.
- Kept: the pre-work notebook with its exercises and four self-check questions, now described as a self-check without marks, and the follow-up task. First attempts at joins and rules stay without an assistant.

## 2027.4.2 (2026-12-20)

Corrections after every figure was compared with the full run of the labs. No answer key, dataset or computation changes.

- Day 1: the notes of `lawful-basis` say that public availability is one of the cases the law lists (Article 10), to be confirmed by the data protection officer; they said it is not a basis. The notes of `api-total` say that the repeats belong to eight branches, not four, and those of `text-first` quote byte 0xdd. Option C of `check-provenance` gives 5.0 MB.
- Day 2: `threshold-trade`, `check-threshold` and Lab 2.3 say that the thresholds are counted on the 367 labelled pairs of the same district, out of 848. A phone is present in 78% of the walk-in records (`no-key`), and the call centre has a size for about a third of the households (`check-survivorship`). Lab 2.3 names the right source of the cleaned register.
- Day 3: `recorded-rates` names the register extract of 4 October, from which the strata were rebuilt. `three-mechanisms` no longer dates all three names to Rubin's paper of 1976, which defines missing at random. The stretch of Lab 3.1 and the notes of `audit-evidence` speak of close missing rates, not equal ones.
- Day 4: `pounds-inside-range` and Lab 4.2 say that most rows of two parcels in pounds fail the range rule, not all: 31 of 239 pass. The closing text of Lab 4.2 and the notes of `failure-report` say what the three new rules add to the seven that already failed. The solution of Lab 4.4 says that sizes were understated more often than overstated, and why the estimate still moves down.
- Practice questions: `q-lo4-pounds-batch` has 3,390 one-parcel rows, `q-lo6-population-period` has 1,668 registrations in the quarter, and `q-lo1-over-report` has 0.1 parcels a month.
- Capstone brief: the audit re-survey has 300 rows, and most of the faults, not all, are in other places than in the course.

## 2027.4.1 (2026-12-20)

- Trainer notes: two questions on day 2 no longer ask for what the slide, or the slide before, already shows (`retry-backoff`, `extraction-log`).
- Corrected: day 1 `over-100` quotes 173 fabricated households, the difference between 1,113 registered and the estimate of 940; it said 178.
- Corrected: day 4 `limits` splits the 811 log rows set aside into 732 that could not be tied to a household and 79 dated before the household registered, as in the join log of the build.
- Corrected: the sum on day 2 `parse-log` now includes the 79 handouts dated before the household registered: 210,000 log rows = 380 copies + 811 set aside + 208,809 joined, as day 4 `limits` says. The solution of Lab 4.4 no longer says that all 811 rows could not be tied to a household.

## 2027.4.0 (2026-12-16)

A teaching pass: the course stands alone and introduces each idea before its name. No topic, lab, dataset, outcome or checkpoint answer changes.

- Added: day 1 opens with a course map (`course-map`) and a slide of what the course assumes (`course-assumes`: personal data and the PDPL, APIs, encodings, joins), so no slide relies on an earlier course.
- Every technical term is introduced, with a line that says what it means, before a slide, heading or kicker names it. `course.json` lists these terms (`terms`) so the build checks the order. Ideas from the prerequisites (data minimisation, classification levels, CSV, bias, stratified samples, the data dictionary and grain, pseudonyms and keyed hashes) get a one-line recap where they are first used.
- Slides reveal their points in the order the trainer speaks, and the speaker notes say what each press shows. Slides that ask the room to predict put the question in the heading and the result last.
- Split: day 2 `cursor-proof` into `page-or-cursor` (page numbers against a cursor) and `cursor-proof` (the four checks of a complete extract).
- Kickers name the idea of the slide; references to lab steps moved to the speaker notes. Some headings now ask a question or state a plain claim.
- Changed text, where a lab used a term before the slides introduce it or cited another course: Lab 1.1 (a count to compare the register with), Lab 1.2 (the Windows Arabic encoding, Windows-1256; one record per household on Day 2), Lab 1.4 (an under-coverage question without later terms), Lab 3.1 (filling in a field) and Lab 4.1 (codes made with a secret key). Option D of the day 3 review question reads "blank by chance" (the answer is unchanged).

## 2027.3.1 (2026-12-15)

- Prerequisite: DS-201 Statistical Inference by Simulation is added, because day 3 relies on its weighting by the inverse of the sampling rate. Day 3, session 1: the notes of `audit-strata` open with one recall line citing DS-201 for that weighting; the slide is unchanged.

## 2027.3.0 (2026-12-15)

Day 2 and day 4 session 3 are rebuilt around extraction, parsing, golden records and incremental loads. Encodings, keys and cardinality, and pseudonymisation are taught in the prerequisites (FN-104 and FN-106) and recalled here.

- Replaced: day 2, session 1 "Encodings and Arabic text" by "Paging, retries and complete extracts", with Lab 2.1 "A complete extract, or a loud failure" (`labs/stock_api.py`, a simulated stock API with a page cap, rate limits and outages). Slides `cap-per-window`, `extraction-log` and `check-extract` are new; `cursor-proof`, `paging-log`, `retry-backoff` and `retry-alert` move here from day 1, session 2, with their ids.
- Replaced: day 2, session 2 "Keys and cardinality" by "Parsing traps in forms and CSV files", which takes the parsing part of the former session 4 "Types, units and dates", with Lab 2.2 "1,300 forms, every value accounted for". Slides `quoted-commas`, `separators`, `currency-text`, `leading-zeros`, `parse-log` and `check-parse` are new; `three-states` and `digits-hide` stay and are rewritten for parsing.
- Replaced: day 2, session 4 "Types, units and dates" by "Golden records and survivorship rules" (source rank against recency, field by field), with Lab 2.4 "One record per household, and the reason for every value". Slides `golden-why`, `whole-row-fails`, `rank-vs-recency`, `survivorship-log` and `check-survivorship` are new; `master-record-rules` and `master-record-example` move here from session 3. Parsing comes before matching, and golden records follow matching.
- Replaced: day 4, session 3 "Minimise and pseudonymise" by "Incremental loads and change capture", with Lab 4.3 "Load it twice, get the same table" (appending against overwriting partitions, a change feed with a watermark, and the deletes an updated-since extract misses). Slides `weekly-deliveries`, `append-twice`, `partition-overwrite`, `cdc-feed`, `updated-since-misses` and `check-load` are new; `keyed-hash` moves to session 4 as a recall of FN-106.
- Added: the licence of external data and the lawful basis of personal data, `licence` and `lawful-basis` (day 1, session 3).
- Added: estimating from a stratified sample with its recorded sampling rates, `audit-strata` and `recorded-rates` (day 3, session 1); values missing because of their own size are named in LO1.
- Changed: `instrument-change` and `comparability-break` (day 3, session 4) now harmonise a weight series across a scale calibration change; the figures are computed by `calibration_change()` in `labs/_tools/practice_figures.py`.
- Removed slides: `line-by-line`, `decoded-twice`, `letters-and-keys`, `repair-log`, `check-encoding`, `three-silent-failures`, `key-repair`, `cardinality-test`, `set-aside`, `join-log`, `check-join`, `value-has-no-evidence`, `layout-per-source`, `guessing-cost`, `units-evidence`, `blanks-stay`, `change-log`, `check-date` (day 2); `limits-feed-later` (day 1); `unit-nonresponse`, `nonresponse-weights`, `answerable-question`, `synthetic-reveal` (day 3); `minimise-first`, `pseudonymised-or-anonymised`, `plain-hash-falls`, `quasi-identifiers`, `what-travels`, `check-pseudonym`, `reject-or-quarantine` (day 4). Their ids are not reused.
- Removed labs: D2_1_repair_mixed_encodings, D2_2_join_logs_registrations, D2_4_standardise_three_date and D4_3_replace_national_id, with the reference files `d2_1_log.json`, `d2_2_join_log.json`, `d2_4_change_log.json`, `d2_4_layouts.json` and `d4_3_uniqueness.json`. The reference build still applies the date layouts and units.
- Added data: `labs/prepare_extracts.py` writes the stock movements, the intake forms and slips, the three golden-record sources and the weekly deliveries with the register change feed under `labs/data/raw/`, and their truth under `labs/data/reference/`. `labs/foodbank.py` gains `stock_api()`, `fingerprint()` and `survive_reference()`.
- Changed: outcomes LO1, LO2, LO3, LO4 and LO6 and their session outcomes; day 2 "Join and clean" is now "Extract, parse and reconcile", and day 4 "Validate and protect" is now "Validate, load and report". Shorter slides on every day: words per teaching day are now 2,592, 2,586, 2,593 and 2,584.
- Sources added: the CC BY 4.0 legal code, Lohr's Sampling: Design and Analysis (chapter 3), RFC 4180, RFC 9110, RFC 6585, the Python csv module, pandas read_csv, and PostgreSQL's logical decoding concepts.
- Practice questions: 21 new scenario, artifact and case questions, one or more for each of the 16 sessions; removed `q-lo6-plain-hash`, `q-lo6-keyed`, `q-lo6-date-layout`, `q-lo3-key-repair` and `q-lo5-two-phase`; `q-lo6-retry-which` is now `q-lo3-retry-which` (day 2, session 1), and `q-lo3-paging-proof`, `q-lo3-survivorship` and `q-lo6-still-personal` move with their sessions. Option lengths of older questions are balanced so the key is not the longest option by habit.
- Changed: the case organisation is described, not named: a charity food bank network («شبكة خيرية لبنوك الطعام»), "the food bank network" after the first mention; the case city and the capstone's second city are no longer named, and the open district table names each district by its code (District D01 to D28). The helper module is now `labs/foodbank.py` and the settings are `DS202_QUICK`, `DS202_WRITE_REF` and `DS202_KEY`; the teaching key changed, so the pseudonyms in the Day 4 batches and in the reference state are new.
- Review: the placeholder names of the generator write their ordinal words as digits («علان-4», not «علان-رابع»); only the name columns of the branch logs, the register extract, the intake forms and the walk-in file changed. Lab 2.3's threshold table moved by one to four pairs (`threshold-trade`, `check-threshold`, `d2_3_table.json`).
- Review: `text-first`, `three-states` and `quoted-commas` recall FN-101 (text, bytes and encodings; the csv module), not FN-104.
- Review: the starters of Labs 2.2, 2.4 and 4.3 fail their first check until the exercise is written, and say that a reference stands in.
- Review: a practice question on CSV quoting, `q-lo4-csv-quoting`; 17 older questions reworded nearer the exam register or made unambiguous, among them `q-lo1-over-report` (figures corrected).

## 2027.2.0 (2026-11-24)

- Added: paging with a cursor and the four checks that prove a retrieval complete, `cursor-proof` and `paging-log` (day 1, session 2).
- Added: retrying a failed ingestion with a bounded, growing wait and raising an alert when it still fails, `retry-backoff` and `retry-alert` (day 1, session 2); a second stretch in Lab 1.2, "A retry that gives up and raises an alert", with its solution and checks.
- Added: building a master record field by field from records that disagree, with source precedence and survivorship rules, `master-record-rules` and `master-record-example` (day 2, session 3).
- Added: following up a sample of survey nonrespondents and weighting for nonresponse, `unit-nonresponse` and `nonresponse-weights` (day 3, session 2).
- Added: linking a series across a changed question with an overlap period, and when a change breaks comparability, `instrument-change` and `comparability-break` (day 3, session 4).
- Added: five practice questions, one for each of these topics.
- Added: one session outcome each to day 1 session 2, day 2 session 3, day 3 session 2 and day 3 session 4.
- Changed: shorter `paging`, `three-doors`, `text-first` and `api-total` (day 1), `no-key` and `block-score-decide` (day 2), `no-neutral-option`, `median-cost`, `recorded-and-wrong` and `proxies` (day 3); the detail moved to the speaker notes, and the retry policy to its own slide.
- The figures of the new examples are computed by `labs/_tools/practice_figures.py`.
