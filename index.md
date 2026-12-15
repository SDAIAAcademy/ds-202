---
course: "Data Acquisition, Preparation and Quality"
code: "DS-202"
version: "2027.3.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-202/index.html"
---

# Data Acquisition, Preparation and Quality

جمع البيانات وإعدادها وضمان جودتها

Data Science Track · 4 teaching days + capstone day · 26 hours · Level 200

Turn four raw sources into an analysis dataset that rebuilds with one command, with its provenance, its rules and an honest account of what is missing

Participants assemble an analysis dataset for a fictional food bank network from four sources: registrations with personal data, branch logs, a donations API and open population data. They record provenance, licences and the lawful basis of outside data, prove a paged extract complete, parse files written with different conventions, match records without a key and build golden records by survivorship rules, write validation rules that rerun on every build, load increments that can run twice, and measure how missing data and measurement error move a headline estimate. Personal data are minimised and pseudonymised, and the dataset rebuilds from raw sources with one command.

**Who it is for:** Practitioners. Graduates and early-career analysts who have completed the FN courses or passed the placement test, and analysts moving into data science.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**A charity food bank network.** The case organisation is a fictional charity food bank network (شبكة خيرية لبنوك الطعام) with 14 branches serving the 30 districts of a fictional city. Its programmes director asks how many parcels an eligible household received per month in each district in the third quarter of 2026; participants assemble the answer from 40,000 registrations with personal data, 210,000 branch log rows, a local donations API and an open district population table. Day 2 and day 4 add a stock API with a page cap, intake forms from three collection systems, call-centre and home-visit records, and weekly delivery files with a register change feed. All data is synthetic and generated with a fixed seed, with planted encoding faults, duplicate and mistyped keys, amounts written three ways, gaps, unit errors, repeated weekly files and missing household sizes that the labs find.

## The course

### Day 1: Find and document the sources

Slides: https://sdaiaacademy.github.io/ds-202/slides/day1.md

- **Session 1: Start from the question, not the files**
  - Take a question apart into unit, population, period and groups
  - List the fields a question needs, with a source for each
  - Name the fields left out and the gaps no source fills
  - [Lab 1.1: The question before the files (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_1_list_variables_question.ipynb)
- **Session 2: Files, APIs and databases**
  - Load files as text whatever their encoding
  - Page through an API and reconcile with its total
  - Query a register in SQL and build a source inventory
  - [Lab 1.2: Three ways in (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_2_load_logs_page.ipynb)
- **Session 3: Provenance and sharing basis**
  - Write a provenance record with its six fields and a classification level
  - State the sharing basis, licence or lawful basis, and its purpose
  - Pass and apply a reviewer checklist
  - [Lab 1.3: Two provenance records (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_3_write_provenance_records.ipynb)
- **Session 4: Coverage and sampling frames**
  - Compare a register with an outside frame by district
  - Account for rows that match on one side only
  - Flag under-covered districts and word the caveat
  - [Lab 1.4: Who is not in the register (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_4_compare_registrations_open.ipynb)

### Day 2: Extract, parse and reconcile

Slides: https://sdaiaacademy.github.io/ds-202/slides/day2.md

- **Session 1: Paging, retries and complete extracts**
  - Prove a paged extract complete with four checks
  - Retry only what may pass, with backoff, a limit and Retry-After
  - Split a window the service caps, and stop with an alert when retries run out
  - [Lab 2.1: A complete extract, or a loud failure (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_1_page_api_complete.ipynb)
- **Session 2: Parsing traps in forms and CSV files**
  - Count the fields of every row and set aside rows a comma broke
  - Parse amounts written with three conventions and Arabic-Indic digits, tested against known values
  - Keep identifiers as text and test the cardinality of a join
  - Write a parse log that adds up to the rows read
  - [Lab 2.2: 1,300 forms, every value accounted for (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_2_parse_intake_forms.ipynb)
- **Session 3: Matching without a clean key**
  - Block and score candidate pairs
  - Measure false matches and missed matches on labelled pairs
  - Choose a threshold and state its cost
  - [Lab 2.3: 300 records without a key (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_3_match_300_records.ipynb)
- **Session 4: Golden records and survivorship rules**
  - Stack sources with their source and date, and find the conflicts
  - Choose source rank or recency field by field, with a tie-break
  - Keep the source and date of every surviving value, and log what each source supplied
  - [Lab 2.4: One record per household, and the reason for every value (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D2_4_build_golden_records.ipynb)

### Day 3: Missing data and measurement

Slides: https://sdaiaacademy.github.io/ds-202/slides/day3.md

- **Session 1: Why data go missing**
  - Tabulate missingness against observed fields
  - Tell the three mechanisms apart with evidence
  - Give the direction of bias each one causes
  - Estimate from a stratified sample with its recorded rates
  - [Lab 3.1: Six gaps, six mechanisms (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_1_classify_six_missingness.ipynb)
- **Session 2: Imputation and its cost**
  - Compute a complete-case estimate and say what it assumes
  - Impute a single value and a value within groups
  - Compare the estimates overall and by district
  - [Lab 3.2: Three estimates of one number (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_2_estimate_parcels_per.ipynb)
- **Session 3: Sensitivity ranges**
  - Compute the logical bounds of an estimate
  - Build a plausible range by shifting the imputed values
  - Recommend one estimate with its range and its reason
  - [Lab 3.3: How far could it move? (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_3_bound_estimate_under.ipynb)
- **Session 4: Measurement error and proxies**
  - Measure reporting error against an audit
  - Simulate random and one-directional error
  - Say what a proxy measures and what it does not
  - Harmonise a measurement across a calibration change, or report the break
  - [Lab 3.4: When the answer itself is wrong (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_4_simulate_self_report.ipynb)

### Day 4: Validate, load and report

Slides: https://sdaiaacademy.github.io/ds-202/slides/day4.md

- **Session 1: Quality dimensions as rules**
  - Translate a data dictionary into column rules
  - Name the quality dimension of each rule
  - Run the suite on a build and read its failures
  - [Lab 4.1: Rules for the joined table (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_1_write_type_range.ipynb)
- **Session 2: Cross-field and cross-source checks**
  - Write rules across two fields
  - Write a rule across two sources
  - Produce a failure report a data owner can act on
  - [Lab 4.2: Three rules across fields and sources (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_2_add_three_consistency.ipynb)
- **Session 3: Incremental loads and change capture**
  - Show why an append load is not safe to re-run
  - Overwrite a partition so that a re-run changes nothing
  - Apply a change feed in order from a watermark, deletes included
  - [Lab 4.3: Load it twice, get the same table (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_3_load_batches_idempotent.ipynb)
- **Session 4: A data-quality report**
  - Rebuild a dataset from raw sources with one command
  - Draft a data-quality report from the build outputs
  - Classify outputs and choose a capstone question
  - [Lab 4.4: The quality report (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D4_4_draft_quality_report.ipynb)

### Capstone: Capstone project presentations

Slides: https://sdaiaacademy.github.io/ds-202/slides/capstone.md

## Capstone

A rebuildable dataset for one of three synthetic questions, in a public repository whose README reports row counts per step, rule results and the estimate's sensitivity to missing data; eight-minute defence with a rebuild from raw files

**What you submit:** A public GitHub repository link. The repository rebuilds the analysis dataset from the raw files of the capstone extract with one command, and holds the provenance file, the rule suite and the set-aside rows (log id, branch and reason, without the household key as typed); its README reports row counts per step, rule results and the sensitivity of the estimate to missing data. No raw personal field is committed, synthetic or not. Then an eight-minute defence with a live rebuild, in which the assessor corrupts one input file and you show which rule fails and why, and four minutes of questions.

**Rubric:**

- Provenance: 15%
- Joins and reconciliation: 25%
- Cleaning and validation: 25%
- Missing data and sensitivity: 20%
- Personal data and reproducibility: 15%

## Outcomes

- **LO1** Describe missing-data mechanisms, including values missing because of their own size, and kinds of measurement error, including a change of instrument, and the bias each can introduce, given six scenarios from the case (Awareness) Evidence: mechanism and bias direction for each, at least five of six correct
- **LO2** Prepare a provenance record per source covering origin, owner, coverage, sharing basis or licence, refresh date and limits, given the four sources and their documentation (Applied) Evidence: a provenance file that passes a reviewer's checklist
- **LO3** Reconcile sources so that no row is silently lost or duplicated: a paged extract proven complete, records matched without a clean key, and golden records built by survivorship rules, with counts at every step, given an API, records without a shared key and sources that disagree (Applied) Evidence: an extraction log, a match threshold table and golden records with the source of every value, each with counts per step
- **LO4** Configure parsing and validation rules for types, separators, ranges, uniqueness, completeness and cross-field consistency that run on every rebuild, given raw files and the data dictionary (Applied) Evidence: a parse log that adds up, and a rule suite that passes on the clean build and fails readably on a corrupted batch
- **LO5** Analyse how complete-case analysis, imputation and a sensitivity range change a headline estimate, given parcels per eligible household by district, with 18% of household sizes missing (Applied) Evidence: a comparison table and a recommended estimate with its reason
- **LO6** Build a rebuildable analysis dataset from raw sources, loaded incrementally so that a re-run gives the same table, with personal data minimised and pseudonymised, given a question set by the food bank and the four raw sources (Performance) Evidence: a repository that rebuilds with one command, with provenance, rules and quality report, defended live

## Tools

- **Analysis environment and notebooks:** Python with uv and JupyterLab or marimo, R with Quarto
- **Dataframes and analytical SQL engine:** DuckDB, Polars, pandas
- **Data validation rules:** Pandera, Great Expectations, SQL assertions
- **Record matching:** Splink, RapidFuzz, rules written in SQL
- **Incremental loads:** partition overwrite in SQL or a table format, change data capture from the database log, SQL MERGE

## Prerequisites

- FN-101 Python for Data and AI Work
- FN-104 SQL and Data Wrangling
- FN-106 Responsible Data and AI Practice in the Kingdom
- Writes SQL joins and group-by queries without assistance
- Setup: a laptop CPU with uv, or Google Colab. No key, account or model is needed. Run 00_setup_check and the two-hour pre-work notebook before Day 1; see labs/README.md.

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

---

SDAIA Academy · Data Science Track · Data Acquisition, Preparation and Quality

Course version 2027.3.0 · engine 1.0.4 · built 2026-12-15 · commit be899e6
