<!-- academy:title -->
# Data Acquisition, Preparation and Quality

جمع البيانات وإعدادها وضمان جودتها

Data Science Track · SDAIA Academy · DS-202 · Level 200

Turn four raw sources into an analysis dataset that rebuilds with one command, with its provenance, its rules and an honest account of what is missing

Participants assemble an analysis dataset for a fictional food bank network from four sources: registrations with personal data, branch logs, a donations API and open population data. They record provenance, licences and the lawful basis of outside data, prove a paged extract complete, parse files written with different conventions, match records without a key and build golden records by survivorship rules, write validation rules that rerun on every build, load increments that can run twice, and measure how missing data and measurement error move a headline estimate. Personal data are minimised and pseudonymised, and the dataset rebuilds from raw sources with one command.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ds-202/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Describe missing-data mechanisms, including values missing because of their own size, and kinds of measurement error, including a change of instrument, and the bias each can introduce, given six scenarios from the case | Awareness | mechanism and bias direction for each, at least five of six correct |
| LO2 | Prepare a provenance record per source covering origin, owner, coverage, sharing basis or licence, refresh date and limits, given the four sources and their documentation | Applied | a provenance file that passes a reviewer's checklist |
| LO3 | Reconcile sources so that no row is silently lost or duplicated: a paged extract proven complete, records matched without a clean key, and golden records built by survivorship rules, with counts at every step, given an API, records without a shared key and sources that disagree | Applied | an extraction log, a match threshold table and golden records with the source of every value, each with counts per step |
| LO4 | Configure parsing and validation rules for types, separators, ranges, uniqueness, completeness and cross-field consistency that run on every rebuild, given raw files and the data dictionary | Applied | a parse log that adds up, and a rule suite that passes on the clean build and fails readably on a corrupted batch |
| LO5 | Analyse how complete-case analysis, imputation and a sensitivity range change a headline estimate, given parcels per eligible household by district, with 18% of household sizes missing | Applied | a comparison table and a recommended estimate with its reason |
| LO6 | Build a rebuildable analysis dataset from raw sources, loaded incrementally so that a re-run gives the same table, with personal data minimised and pseudonymised, given a question set by the food bank and the four raw sources | Performance | a repository that rebuilds with one command, with provenance, rules and quality report, defended live |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Find and document the sources | Start from the question, not the files; Files, APIs and databases; Provenance and sharing basis; Coverage and sampling frames | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Extract, parse and reconcile | Paging, retries and complete extracts; Parsing traps in forms and CSV files; Matching without a clean key; Golden records and survivorship rules | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Missing data and measurement | Why data go missing; Imputation and its cost; Sensitivity ranges; Measurement error and proxies | [`slides/day3.html`](slides/day3.html) |
| Day 4 | Validate, load and report | Quality dimensions as rules; Cross-field and cross-source checks; Incremental loads and change capture; A data-quality report | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone project presentations |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**A charity food bank network.** The case organisation is a fictional charity food bank network (شبكة خيرية لبنوك الطعام) with 14 branches serving the 30 districts of a fictional city. Its programmes director asks how many parcels an eligible household received per month in each district in the third quarter of 2026; participants assemble the answer from 40,000 registrations with personal data, 210,000 branch log rows, a local donations API and an open district population table. Day 2 and day 4 add a stock API with a page cap, intake forms from three collection systems, call-centre and home-visit records, and weekly delivery files with a register change feed. All data is synthetic and generated with a fixed seed, with planted encoding faults, duplicate and mistyped keys, amounts written three ways, gaps, unit errors, repeated weekly files and missing household sizes that the labs find.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | The question before the files | [`D1_1_list_variables_question.ipynb`](labs/D1_1_list_variables_question.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_1_list_variables_question.ipynb) |
| 1.2 | Day 1 · Session 2 | Three ways in | [`D1_2_load_logs_page.ipynb`](labs/D1_2_load_logs_page.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_2_load_logs_page.ipynb) |
| 1.3 | Day 1 · Session 3 | Two provenance records | [`D1_3_write_provenance_records.ipynb`](labs/D1_3_write_provenance_records.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_3_write_provenance_records.ipynb) |
| 1.4 | Day 1 · Session 4 | Who is not in the register | [`D1_4_compare_registrations_open.ipynb`](labs/D1_4_compare_registrations_open.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_4_compare_registrations_open.ipynb) |
| 2.1 | Day 2 · Session 1 | A complete extract, or a loud failure | [`D2_1_page_api_complete.ipynb`](labs/D2_1_page_api_complete.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_1_page_api_complete.ipynb) |
| 2.2 | Day 2 · Session 2 | 1,300 forms, every value accounted for | [`D2_2_parse_intake_forms.ipynb`](labs/D2_2_parse_intake_forms.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_2_parse_intake_forms.ipynb) |
| 2.3 | Day 2 · Session 3 | 300 records without a key | [`D2_3_match_300_records.ipynb`](labs/D2_3_match_300_records.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_3_match_300_records.ipynb) |
| 2.4 | Day 2 · Session 4 | One record per household, and the reason for every value | [`D2_4_build_golden_records.ipynb`](labs/D2_4_build_golden_records.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_4_build_golden_records.ipynb) |
| 3.1 | Day 3 · Session 1 | Six gaps, six mechanisms | [`D3_1_classify_six_missingness.ipynb`](labs/D3_1_classify_six_missingness.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_1_classify_six_missingness.ipynb) |
| 3.2 | Day 3 · Session 2 | Three estimates of one number | [`D3_2_estimate_parcels_per.ipynb`](labs/D3_2_estimate_parcels_per.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_2_estimate_parcels_per.ipynb) |
| 3.3 | Day 3 · Session 3 | How far could it move? | [`D3_3_bound_estimate_under.ipynb`](labs/D3_3_bound_estimate_under.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_3_bound_estimate_under.ipynb) |
| 3.4 | Day 3 · Session 4 | When the answer itself is wrong | [`D3_4_simulate_self_report.ipynb`](labs/D3_4_simulate_self_report.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_4_simulate_self_report.ipynb) |
| 4.1 | Day 4 · Session 1 | Rules for the joined table | [`D4_1_write_type_range.ipynb`](labs/D4_1_write_type_range.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_1_write_type_range.ipynb) |
| 4.2 | Day 4 · Session 2 | Three rules across fields and sources | [`D4_2_add_three_consistency.ipynb`](labs/D4_2_add_three_consistency.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_2_add_three_consistency.ipynb) |
| 4.3 | Day 4 · Session 3 | Load it twice, get the same table | [`D4_3_load_batches_idempotent.ipynb`](labs/D4_3_load_batches_idempotent.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_3_load_batches_idempotent.ipynb) |
| 4.4 | Day 4 · Session 4 | The quality report | [`D4_4_draft_quality_report.ipynb`](labs/D4_4_draft_quality_report.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_4_draft_quality_report.ipynb) |
<!-- /academy:labs -->

## Capstone

A rebuildable dataset for one of three synthetic questions, in a public repository whose README reports row counts per step, rule results and the estimate's sensitivity to missing data; eight-minute defence with a rebuild from raw files

**Submission:** A public GitHub repository link. The repository rebuilds the analysis dataset from the raw files of the capstone extract with one command, and holds the provenance file, the rule suite and the set-aside rows (log id, branch and reason, without the household key as typed); its README reports row counts per step, rule results and the sensitivity of the estimate to missing data. No raw personal field is committed, synthetic or not. Then an eight-minute defence with a live rebuild, in which the assessor corrupts one input file and you show which rule fails and why, and four minutes of questions.

The brief, the three questions and the rubric are in [`labs/capstone/README.md`](labs/capstone/README.md). The capstone extract is a second, smaller set of raw files with most of its faults in other places; each participant generates it with `uv run python prepare_data.py --capstone`.

## Prerequisites

- FN-101 Python for Data and AI Work
- FN-104 SQL and Data Wrangling
- FN-106 Responsible Data and AI Practice in the Kingdom
- DS-201 Statistical Inference by Simulation
- Writes SQL joins and group-by queries without assistance
- Setup: a laptop CPU with uv, or Google Colab. No key, account or model is needed. Run 00_setup_check and the two-hour pre-work notebook before Day 1; see labs/README.md.

## Before and after the teaching days

- **Pre-work, about two hours:** [`labs/00_prework.ipynb`](labs/00_prework.ipynb), eight exercises on joins and dataframes with checks, then four self-check questions. Work without an assistant; there are no marks. Run [`labs/00_setup_check.ipynb`](labs/00_setup_check.ipynb) first.
- **Follow-up task:** a provenance file and a rule suite for one dataset from the participant's work, or one open dataset. The brief and the five checks it is reviewed against are in [`labs/follow_up.md`](labs/follow_up.md).

## Assessment and AI use

- The capstone repository, scored on the rubric of the brief (75%): provenance 15, joins and reconciliation 25, cleaning and validation 25, missing data and sensitivity 20, personal data and reproducibility 15. The live defence with a rebuild from raw files (25%).
- Passing needs 70% overall and at least 60% on the capstone rubric.
- [`assessments/bank.json`](assessments/bank.json) holds practice questions for every outcome, a self-check without marks.
- In the labs: AI-off for the first attempt at each join and rule; an AI-tutor, hinting only, for regular expressions and rule syntax. In the capstone, AI assistance is allowed in full, but no personal data, synthetic or real, goes to an external assistant, and every rule is defended live.
- No lab calls a model. Everything runs on a laptop CPU or a Colab CPU runtime, without a key or an account.

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Analysis environment and notebooks:** Python with uv and JupyterLab or marimo, R with Quarto
- **Dataframes and analytical SQL engine:** DuckDB, Polars, pandas
- **Data validation rules:** Pandera, Great Expectations, SQL assertions
- **Record matching:** Splink, RapidFuzz, rules written in SQL
- **Incremental loads:** partition overwrite in SQL or a table format, change data capture from the database log, SQL MERGE
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### National references

- [Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [Personal Data Destruction, Anonymization and Pseudonymisation Guideline](https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf)
- [Data Classification Policy](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [Data Sharing Policy](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataSharingPolicyEN.pdf)
- [Open Data Policy](https://sdaia.gov.sa/en/SDAIA/about/Documents/OpenDataPolicy.pdf)
- [Creative Commons Attribution 4.0 International, legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en)

### Missing data and documentation

- [Stef van Buuren, Flexible Imputation of Missing Data, second edition (online book)](https://stefvanbuuren.name/fimd/)
- [Donald B. Rubin, Inference and missing data, Biometrika 63(3), 1976](https://www.jstor.org/stable/2335739)
- [Gebru and others, Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
- [Sharon L. Lohr, Sampling: Design and Analysis, third edition, chapter 3 (stratified sampling)](https://www.routledge.com/Sampling-Design-and-Analysis/Lohr/p/book/9780367279509)

### Tools and standards

- [Pandera documentation](https://pandera.readthedocs.io/en/stable/)
- [Great Expectations documentation](https://docs.greatexpectations.io/docs/home/)
- [DuckDB documentation: CSV import](https://duckdb.org/docs/stable/data/csv/overview)
- [pandas documentation: DataFrame.merge and its validate argument](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html)
- [RapidFuzz documentation](https://rapidfuzz.github.io/RapidFuzz/)
- [Splink documentation](https://moj-analytical-services.github.io/splink/)
- [Python documentation: codecs, standard encodings](https://docs.python.org/3/library/codecs.html)
- [Python documentation: unicodedata](https://docs.python.org/3/library/unicodedata.html)
- [Unicode Standard Annex 15: Unicode Normalization Forms](https://unicode.org/reports/tr15/)
- [Python documentation: hmac](https://docs.python.org/3/library/hmac.html)
- [RFC 2104: HMAC, Keyed-Hashing for Message Authentication](https://datatracker.ietf.org/doc/html/rfc2104)
- [RFC 4180: Common Format and MIME Type for Comma-Separated Values (CSV) Files](https://www.rfc-editor.org/rfc/rfc4180)
- [RFC 9110: HTTP Semantics (503 and Retry-After)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585: Additional HTTP Status Codes (429 Too Many Requests)](https://www.rfc-editor.org/rfc/rfc6585)
- [Python documentation: csv](https://docs.python.org/3/library/csv.html)
- [pandas documentation: read_csv, dtype and on_bad_lines](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [PostgreSQL documentation: logical decoding concepts (change data capture from the write-ahead log)](https://www.postgresql.org/docs/current/logicaldecoding-explanation.html)
<!-- /academy:sources -->
