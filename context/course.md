---
course: "Data Acquisition, Preparation and Quality"
code: "DS-202"
version: "2027.6.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-202/"
---

# Data Acquisition, Preparation and Quality

Turn four raw sources into an analysis dataset that rebuilds with one command, with its provenance, its rules and an honest account of what is missing

Participants assemble an analysis dataset for a fictional food bank network from four sources: registrations with personal data, branch logs, a donations API and open population data. They record provenance, licences and the lawful basis of outside data, prove a paged extract complete, parse files written with different conventions, match records without a key and build golden records by survivorship rules, write validation rules that rerun on every build, load increments that can run twice, and measure how missing data and measurement error move a headline estimate. Personal data are minimised and pseudonymised, and the dataset rebuilds from raw sources with one command.

- **Audience:** Practitioners. Graduates and early-career analysts who have completed the FN courses or passed the placement test, and analysts moving into data science.
- **Prerequisites:** FN-101 Python for Data and AI Work; FN-104 SQL and Data Wrangling; FN-106 Responsible Data and AI Practice in the Kingdom; DS-201 Statistical Inference by Simulation; Writes SQL joins and group-by queries without assistance; Setup: a laptop CPU with uv, or Google Colab. No key, account or model is needed. Run 00_setup_check and the two-hour pre-work notebook before Day 1; see labs/README.md.
- **Case study:** A charity food bank network: The case organisation is a fictional charity food bank network (شبكة خيرية لبنوك الطعام) with 14 branches serving the 30 districts of a fictional city. Its programmes director asks how many parcels an eligible household received per month in each district in the third quarter of 2026; participants assemble the answer from 40,000 registrations with personal data, 210,000 branch log rows, a local donations API and an open district population table. Day 2 and day 4 add a stock API with a page cap, intake forms from three collection systems, call-centre and home-visit records, and weekly delivery files with a register change feed. All data is synthetic and generated with a fixed seed, with planted encoding faults, duplicate and mistyped keys, amounts written three ways, gaps, unit errors, repeated weekly files and missing household sizes that the labs find.

## Outcomes

- LO1 (Awareness): Describe missing-data mechanisms, including values missing because of their own size, and kinds of measurement error, including a change of instrument, and the bias each can introduce, given six scenarios from the case
- LO2 (Applied): Prepare a provenance record per source covering origin, owner, coverage, sharing basis or licence, refresh date and limits, given the four sources and their documentation
- LO3 (Applied): Reconcile sources so that no row is silently lost or duplicated: a paged extract proven complete, records matched without a clean key, and golden records built by survivorship rules, with counts at every step, given an API, records without a shared key and sources that disagree
- LO4 (Applied): Configure parsing and validation rules for types, separators, ranges, uniqueness, completeness and cross-field consistency that run on every rebuild, given raw files and the data dictionary
- LO5 (Applied): Analyse how complete-case analysis, imputation and a sensitivity range change a headline estimate, given parcels per eligible household by district, with 18% of household sizes missing
- LO6 (Performance): Build a rebuildable analysis dataset from raw sources, loaded incrementally so that a re-run gives the same table, with personal data minimised and pseudonymised, given a question set by the food bank and the four raw sources

## Day 1: Find and document the sources

The question, the four sources, their provenance and who they leave out

#### [day1#title] Find and document the sources

*SDAIA Academy · Data Acquisition, Preparation and Quality*

Day 1: The question, the four sources, their provenance and who they leave out

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-202

#### [day1#agenda] Find and document the sources

*Today*

- **Session 1 · Start from the question, not the files**: The question fixes the unit, the population and the period; the variables follow
- **Session 2 · Files, APIs and databases**: Files, an API and a database each fail differently: count what arrived against what was sent
- **Session 3 · Provenance and sharing basis**: A record per source: origin, owner, coverage, sharing basis or licence, refresh date and limits
- **Session 4 · Coverage and sampling frames**: A register lists who registered, not who is in need; an outside frame shows the gap

#### [day1#course-map] The course at a glance

*Data Acquisition, Preparation and Quality*

### Session 1: Start from the question, not the files

#### [day1#s1] Start from the question, not the files

*Session 1*

- Take a question apart into unit, population, period and groups
- List the fields a question needs, with a source for each
- Name the fields left out and the gaps no source fills

Course map: Day 1 of 4, session 1 of 4

#### [day1#course-assumes] What this course assumes

*Refresher*

- Personal data identifies a person, alone or with other data; the Personal Data Protection Law (PDPL) governs its use
- An API (application programming interface) lets one program request data from another system
- An encoding such as UTF-8 or Windows-1256 maps letters to bytes; the wrong one fails or garbles text
- A join combines rows of two tables that match on a key; an inner join keeps only rows matched on both sides

More in FN-101, FN-104 and FN-106.

#### [day1#the-request] A charity food bank network asks one question of four sources

*The case*

"In the third quarter of 2026, how many parcels did an eligible household receive per month in each district, and which districts are below our standard of two?"

- **The register.** 40,000 registrations with personal data. The registration supervisor.
- **Branch logs.** 210,000 handout rows in 14 files. The branch operations lead.
- **Donations API.** Every delivery of food to a branch. The donations systems engineer.
- **Open district table.** Population and households, 2022. The municipality.

#### [day1#four-parts] A question fixes four things; each removes a way to be wrong

*Before any file*

| Part | In this question | If you leave it open |
| --- | --- | --- |
| **Unit** | a household | you count handouts: a household served twice counts twice |
| **Population** | active, eligible, registered before 1 July 2026 | September registrations get one month and look under-served |
| **Period** | 1 July to 30 September 2026 | each branch reports its own "last quarter" |
| **Groups** | the district of the household | you group by branch, which is not a district |

#### [day1#eligibility-rule] Eligibility is income per member, so household size decides who is counted

*The rule of the network*

- Eligible: an active household whose monthly income per member is **at most 1,000 SAR**
- Income 6,000 SAR with 5 members: 1,200 per member, not eligible
- The same income with 7 members: 857 per member, eligible
- A household with no recorded size cannot be classified at all

- **On Day 3.** Size is blank for 18% of the population: the denominator rests on a field often missing.

#### [day1#variables-first] From the answer to variables, from variables to fields, and only then to files

*Work backwards*

1. **1 · The answer** parcels per eligible household per month, by district
2. **2 · Variables** parcels, date, eligibility, district, a link between the two
3. **3 · Fields** one source field for each variable
4. **4 · Files** request only those fields

> **What goes wrong.** Starting from the files: every column looks useful, all are taken, and the question bends to fit them.

#### [day1#nine-fields] Which of the 34 fields does the answer need?

*Fields, not files*

| Role | Field | Source |
| --- | --- | --- |
| numerator | parcels, handout_date | branch logs |
| link | household_id | logs and register |
| population | status, registered_on | register |
| eligibility | household_size, monthly_income_sar | register |
| groups | district_id | register |

**9 of 34** fields that the headline needs

Two more, from the open table, are justified in Session 4.

#### [day1#not-taken] What the purpose does not need is not taken

*Fields left behind*

| Field | Why it stays behind |
| --- | --- |
| national_id | household_id already links the sources |
| head_name | no step of the answer uses a name |
| phone | nobody is contacted |
| collected_by | does not change a count of parcels |
| note | free text can hold anything |

> **Recap.** The PDPL limits personal data to the minimum the purpose needs: data minimisation, applied before the extract is requested.

#### [day1#gaps] Three things the question needs are in no source

*What no source holds*

- **Households that never registered.** The register lists who came. Session 4 measures how many did not.
- **Verified household sizes.** Sizes are reported by the household. An audit verified 600 of them.
- **Figures for D29 and D30.** Two districts established after the open table was made.

> **Write gaps down today.** Named before the analysis, a gap is a limit; found by a reader afterwards, it is an error.

#### [day1#check-question] Which field do you ask for?

*Checkpoint*

**Question:** The registration supervisor offers any register field for your extract. The headline is parcels per eligible household per month, by district. Which field do you ask for?

- A. household_size, because eligibility is income per member
- B. national_id, to be sure of linking the right household
- C. phone, in case a household must be called to confirm
- D. every field, since unused columns can be dropped later

#### [day1#lab-1-1] The question before the files

Lab 1.1 · 25 min

Take the question of the programmes director apart, list the variables it needs with one source field for each, write down the fields you will not take and the gaps no source fills.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_1_list_variables_question.ipynb)

- [ ] Take the question apart (5 min)
- [ ] The fields the question needs (10 min)
- [ ] The fields you will not take (5 min)
- [ ] What no source provides (5 min)
- [ ] ✱ Stretch: A second question, and what it adds

### Session 2: Files, APIs and databases

#### [day1#s2] Files, APIs and databases

*Session 2*

- Load files as text whatever their encoding
- Page through an API and reconcile with its total
- Query a register in SQL and build a source inventory

Course map: Day 1 of 4, session 2 of 4

#### [day1#three-doors] Files, an API and a database fail in three different ways

*How data arrive*

- **Files.** Nothing describes them: only the sender knows encoding, layout and units. A file can come twice or not at all.
- **An API.** Data come in pages, the service can be busy, and records change while you read. It usually states a total.
- **A database.** Types and keys are declared, but only some. Your query decides what you see.

#### [day1#text-first] Load every column as text first; decide types later, in steps you can count

*Text before types*

- B01 reads as UTF-8. **B03 fails** at its first Arabic name: it is in Windows-1256
- B08 opens, but begins with `EF BB BF`, three bytes a spreadsheet wrote: a byte order mark
- As text, nothing is lost: 14 files, **210,000 rows**, every repair still ahead

> **What goes wrong.** The mark becomes part of the first column name, and `log_id` is "not found" in one file of fourteen.

#### [day1#paging] Follow next until it is null, and expect a busy answer

*Reading an API*

```python
# file: Lab 1.2 · fetch_all
records, url = [], "/v1/donations?page=1&per_page=200"
while url:
    page = G.get_json(base + url)   # retries a 503
    records += page["data"]
    total, url = page["total"], page["next"]
```

- One page per request: paging. Take the next address from the answer; never compute it
- 503 means "busy, ask again"; Day 2 says how often
- Keep the `total` the service reports: its claim about itself

#### [day1#api-total] The API sent 12 records more than its own total

*Your count against theirs*

**5,137 · 5,125** records received, and the total the API reports

- Donations kept arriving while the 26 pages were read
- Four pages repeat the last records of the page before: 12 ids twice; distinct ids, exactly 5,125
- Explaining every gap between your count and the source's is to reconcile: record 5,125 and the 12 dropped

#### [day1#register-sql] How many households do 40,000 register rows describe?

*The register, in SQL*

```sql
-- file: Lab 1.2 · register_counts
SELECT count(*),
       count(DISTINCT household_id),
       min(registered_on),
       max(registered_on)
FROM registrations;
```

**39,820** households: 180 ids are in the register twice

- **Not an error, yet.** A household that registers again at another branch gets a second row: an error only for a join that assumes one row per id.

#### [day1#inventory] Three sources reconcile; the largest has nothing to reconcile against

*The source inventory*

| Source | Arrives as | Rows | The source says | Agrees |
| --- | --- | --- | --- | --- |
| register | database extract | 40,000 | 40,000 registrations | yes |
| branch logs | 14 files | 210,000 | nothing | unknown |
| donations | API, 26 pages | 5,125 | total = 5,125 | yes |
| open district table | one file | 28 | 28 districts of 2022 | yes |

> **What goes wrong.** A week uploaded twice and a week never uploaded both pass this table. The logs hold one of each.

#### [day1#check-total] Your count and the count of the source disagree

*Checkpoint*

**Question:** You paged through an API and hold 5,137 records. The API reports a total of 5,125. What goes into the source inventory?

- A. 5,137: it is what actually arrived
- B. 5,125: the API knows its own data
- C. 5,125 distinct ids, and a line that 12 repeats were dropped
- D. Either: twelve records cannot change the analysis

#### [day1#lab-1-2] Three ways in

Lab 1.2 · 25 min

Load the 14 branch log files whatever their encoding, page through the donations API until it ends and reconcile with its total, query the register in SQL, and write a source inventory.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_2_load_logs_page.ipynb)

- [ ] Load the 14 log files, whatever their encoding (7 min)
- [ ] Page through the donations API and reconcile with its total (8 min)
- [ ] Query the register in SQL (6 min)
- [ ] The source inventory (4 min)
- [ ] ✱ Stretch: Does a smaller page size change what arrives?

### Session 3: Provenance and sharing basis

#### [day1#s3] Provenance and sharing basis

*Session 3*

- Write a provenance record with its six fields and a classification level
- State the sharing basis, licence or lawful basis, and its purpose
- Pass and apply a reviewer checklist

Course map: Day 1 of 4, session 3 of 4

#### [day1#why-provenance] Somebody will ask where a number came from, and you will not be in the room

*A year from now*

- Which extract was this, and from which day?
- Who can say what a column means?
- Were we allowed to use it for this?
- What is it known not to cover?

- **Written beside the code.** One short record per source that answers them: its provenance record, saved and changed together with the extract.

#### [day1#six-fields] Six fields, and what a reviewer needs to read in each

*The record*

| Field | A reviewer needs |
| --- | --- |
| **origin** | the system, and how the extract was made |
| **owner** | the person to ask, by role |
| **coverage** | which units, which period, and who is not in it |
| **sharing basis** | the consent, agreement or approval, and its purpose |
| **refresh date** | the day your copy was taken |
| **limits** | what the data cannot be trusted for |

> **Recap.** The labs add a seventh key, the source's classification level: Top Secret, Secret, Restricted or Public, by the harm disclosure could cause.

#### [day1#sharing-basis] Holding an extract is not permission to use it for the next question

*On what basis*

- The register extract came under approval DS-2026-041, for **service coverage analysis, Q3 2026**
- The approval names a purpose, who may see the data, and that identified records go no further
- A new question next year is a new request to the data protection officer

- **In the Data Sharing Policy.** Among its principles: sharing serves a legitimate purpose, and access is authorised on a need-to-know and least-privilege basis.

#### [day1#classification] Which level does each source take?

*The seventh key*

| Source | Level | Because |
| --- | --- | --- |
| register | Restricted | personal data of beneficiaries |
| branch logs | Restricted | household ids and names of collectors |
| donations API | Restricted | internal operations, no donor names |
| open district table | Public | published for anyone to reuse |

Anything joined to a Restricted source is at least Restricted.

#### [day1#three-dates] The open table has three dates, and only one is the refresh date

*Open data has provenance too*

- **2022.** The year the rows describe. It belongs in **coverage**.
- **15 March 2023.** The day it was published. It identifies the release, in **origin**.
- **2 October 2026.** The day our copy was downloaded: the **refresh date**.

> **The gap is a limit.** A table about 2022 used in 2026 describes a city that has grown since, unevenly.

#### [day1#licence] Record the licence of external data, and meet its conditions

*Data from outside*

| Record | For the open district table |
| --- | --- |
| licence and version | an open licence: anyone may reuse it, with attribution |
| attribution text | publisher, title, release |
| conditions | say that values were changed; no endorsement implied |

- A table found online with no licence is not open: the publisher keeps its rights
- Share-alike or non-commercial terms travel with every derived table
- A licence does not make personal data in the table free to use

#### [day1#lawful-basis] May the network take a partner's list of households?

*Personal data from outside*

- A partner charity offers 2,100 households, with phones, to find unregistered ones
- The register's approval does not cover it: another source, another purpose
- Every use of personal data needs a lawful basis, a ground the law accepts; for data from another party, the law lists the cases

- **Before the file arrives.** The basis and who confirmed it · a sharing agreement · the purpose · the fields, no more · retention.

#### [day1#weak-record] A record written in a hurry fails eight checks

*Testing a record*

- **The draft.** origin: "files" · owner: "operations" · coverage: "this year" · sharing basis: "internal" · refresh date: "October" · limits: "messy" · classification: "Internal"
- **Repaired from the source note.** One row per handout, 1 January to 30 September 2026, all 14 branches. Copy of 2026-10-03. Four limits, among them: a week can be uploaded twice or be missing, and no file says so.

#### [day1#check-provenance] Which coverage line passes a reviewer?

*Checkpoint*

**Question:** You are writing the coverage field of the register record. Which line lets a stranger decide what the data can answer?

- A. All households registered with the network
- B. Registrations 2021-01-03 to 2026-09-28; households that never registered are absent
- C. 40,000 rows, 11 columns, 5.0 MB
- D. Extract taken on 2026-10-04 from the register

#### [day1#lab-1-3] Two provenance records

Lab 1.3 · 25 min

Write the provenance records of the register and of the open district table from their source notes, repair a weak record with the reviewer checklist, and assemble the provenance file of the project.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_3_write_provenance_records.ipynb)

- [ ] The record of the register (9 min)
- [ ] The record of the open district table (7 min)
- [ ] Run the checklist and repair a weak record (5 min)
- [ ] Assemble provenance.json (4 min)
- [ ] ✱ Stretch: A record for the audit file

### Session 4: Coverage and sampling frames

#### [day1#s4] Coverage and sampling frames

*Session 4*

- Compare a register with an outside frame by district
- Account for rows that match on one side only
- Flag under-covered districts and word the caveat

Course map: Day 1 of 4, session 4 of 4

#### [day1#frame-vs-register] The question is about households in need; the register lists households that came

*Three populations*

1. **In need** every low-income household of the city. Nobody has this list.
2. **The frame** the list a sample is drawn from; here only a count: a 2022 survey estimate, by district
3. **The register** households that registered, by district

> **Coverage** is the register divided by the frame: how much of the population of interest the data can speak for.

#### [day1#outer-join] When the register meets an outside list, what happens to each district?

*Joining an outside list*

- **In both · 28.** Districts with a registered count and a frame.
- **Register only · 2.** D29 and D30: 2,523 registered households, no row in the frame.
- **Frame only · 0.** No district of the frame is without registrations.

With an inner join the table has 28 tidy rows, and 2,523 households leave the analysis without a message.

#### [day1#coverage-numbers] In four districts the register reaches about a third of the households in need

*Coverage by district*

| Item | Value |
| --- | --- |
| District D07 | 0.31 |
| District D22 | 0.34 |
| District D26 | 0.34 |
| District D15 | 0.36 |
| 23 other districts | 0.71 to 0.90 |
| District D03 | 1.18 |

#### [day1#over-100] What does a coverage of 118% say about D03?

*A ratio above 1*

- D03: 1,113 registered households against an estimate of 940
- The frame describes 2022; the district has grown since
- A survey estimate, with no published margin of error
- The survey's "low income" is not the network's eligibility rule

> **What goes wrong.** Reading the ratio as a fact about the register: "173 fabricated households". The denominator is the uncertain part.

#### [day1#missing-units] Under-coverage is whole households missing, and not by chance

*A first kind of missing data*

- Missing **values**: the household is there, a field is blank (Day 3)
- Missing **units**: the household is not in the data at all
- Households far from a branch register less; they are also the ones served least
- So the headline is too kind to exactly the districts it should find

- **No repair, only a report.** No value filled into a field brings back a household that was never listed. The coverage table goes beside the headline.

#### [day1#coverage-note] Three sentences go under the headline

*The coverage note*

- The figure describes registered households only; in D07, D15, D22 and D26 fewer than half of the estimated low-income households are registered
- For D29 and D30 the share of households in need that are registered is unknown: the frame has no row
- The frame is a 2022 survey estimate; coverage ratios are approximate

> **And two that must not.** "Low coverage means low need." "Coverage above 100% shows fabricated households."

#### [day1#check-coverage] A district that looks well served

*Checkpoint*

**Question:** District D22 shows a healthy number of parcels per registered household, and its coverage is 0.34. What may the report say about D22?

- A. D22 is well served and needs no attention
- B. Its true figure is the reported one multiplied by 0.34
- C. Nothing: with such coverage the district must be dropped
- D. Its registered households are served; most households in need are not registered

#### [day1#lab-1-4] Who is not in the register

Lab 1.4 · 25 min

Count registered households per district in SQL, join them to the open table with a full outer join, compute coverage ratios, flag the under-covered districts and choose the sentences that go under the headline.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D1_4_compare_registrations_open.ipynb)

- [ ] Registered households per district, in SQL (5 min)
- [ ] Join to the open table and find what does not match (7 min)
- [ ] Coverage ratios and flags (8 min)
- [ ] The coverage note (5 min)
- [ ] ✱ Stretch: A second frame: all households

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **The question chooses the fields.** Unit, population, period, groups. Nine fields of 34; five identifying fields stay behind.
- **Count before you read.** What arrived against what the source says: 5,125 of 5,125, 40,000 rows for 39,820 households, and logs that say nothing.
- **Write down what a source cannot do.** Six fields per source, and a coverage table that keeps four districts from looking well served.

#### [day1#next] Extract, parse and reconcile: every row counted

*Next · Day 2*

- An API that caps, throttles and fails: a complete extract or a loud failure
- 1,300 intake forms with quoted commas, three ways of writing money and leading zeros
- 300 walk-in records with no key at all
- Three sources that disagree about the same households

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

## Day 3: Missing data and measurement

Why values are missing, what each remedy assumes, and how far the headline can move

#### [day3#title] Missing data and measurement

*SDAIA Academy · Data Acquisition, Preparation and Quality*

Day 3: Why values are missing, what each remedy assumes, and how far the headline can move

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-202

#### [day3#review-day-2] Blanks that a loader made

*Review of Day 2*

**Question:** 53 intake forms had no income on paper. A quick conversion turned 871 more written amounts into blanks, uncounted. Had it run, what would today's analysis see?

- A. 924 missing incomes, most of them made by the loader
- B. 53 missing incomes, and 871 conversion errors
- C. No missing incomes: the loader fills what it cannot read
- D. 871 incomes blank by chance, and 53 for a reason

#### [day3#agenda] Missing data and measurement

*Today*

- **Session 1 · Why data go missing**: Three mechanisms of missingness, the evidence for each, and the bias each causes
- **Session 2 · Imputation and its cost**: Complete cases, one value, or similar households: three assumptions, three answers
- **Session 3 · Sensitivity ranges**: Logical bounds first, then a range under assumptions you can defend
- **Session 4 · Measurement error and proxies**: Random error, one-directional error, and what a proxy really measures

### Session 1: Why data go missing

#### [day3#s1] Why data go missing

*Session 1*

- Tabulate missingness against observed fields
- Tell the three mechanisms apart with evidence
- Give the direction of bias each one causes
- Estimate from a stratified sample with its recorded rates

Course map: Day 3 of 4, session 1 of 4

#### [day3#why-before-what] Ask why a value is missing before deciding what to do about it

*The first question*

- Household size is blank for **18.1%** of the 35,665 households of the question
- Dropping, filling or a range: each is right under one reason for the blank and wrong under another

- **Where reasons come from.** The people who produced the data, the source note, data from outside. Rarely the column itself.

#### [day3#three-mechanisms] A blank can depend on nothing, on what you see, or on the value itself

*Why a value is blank*

> **Recap.** An estimate is biased when its error leans one way, not by chance.

| The blank depends on | Dropping the rows | Its name |
| --- | --- | --- |
| nothing | loses precision (wider intervals), adds no bias | MCAR, missing completely at random |
| fields you can see: a branch, a date | biased, unless you work within those fields | MAR, missing at random |
| the missing value itself | biased, by an amount the recorded data cannot show | MNAR, missing not at random |

What a blank depends on is its mechanism: a relation to the data, not a property of a column.

#### [day3#two-patterns] One column, two patterns: a paper form and a list that stops at 6

*The size column, group by group*

| Group | Size missing |
| --- | --- |
| registered at a branch | 8.2% |
| registered by phone | 35.7% |
| registered online | 34.4% |
| B03, at the desk, before March 2025 | 43.4% |
| B03, at the desk, from March 2025 | 4.1% |

- The source note gives both reasons: an old paper form with no size field; online and phone lists stopping at 6
- A missing rate that differs between groups rules out MCAR. It does not tell MAR from MNAR

#### [day3#audit-evidence] An audit visited homes and counted members: are blank sizes like recorded ones?

*Data from outside*

**7.2 · 5.3** verified members on average: blank size, recorded size

- Of the households with a blank size, 68% have 7 members or more; of the others, 25%
- The value itself decided whether it was recorded: **MNAR**

#### [day3#audit-strata] 300 visits from each group, at very different rates

*How the audit was drawn*

> **Recap.** A stratified sample is drawn separately from each group, or stratum, often at different rates.

| Stratum, active households | Households | Visited | Rate | Verified mean size |
| --- | --- | --- | --- | --- |
| size blank | 6,704 | 300 | 4.5% | 7.22 |
| size recorded | 30,629 | 300 | 1.0% | 5.26 |

> **What goes wrong.** Pooling the 600 visits gives 6.24 members. Weighting each visit by 1 ÷ rate, the households it stands for, gives 5.61: half the visits come from the 18% with a blank size.

#### [day3#recorded-rates] A sample can be used only if each row says its stratum and its rate

*Keep the design with the data*

- The audit file holds 600 verified sizes but not how they were drawn: the design was rebuilt from the register
- Record for every row: stratum, households in the stratum, number drawn, weight
- Estimate within strata, then combine with the stratum shares; never pool

- **In the provenance record.** Coverage: "600 visits, 300 per stratum (size blank, size recorded)". Limits: "strata rebuilt from the register extract of 4 October".

#### [day3#rows-not-cells] B12 sent no rows for nine days of August

*Missing data is not only blank cells*

- 10 to 18 August 2026: not one log row from B12
- No blank cell marks it: only counting rows per branch per day finds it
- Its districts show fewer parcels than they received
- Nothing to fill in: ask the branch for the file, or report the gap

- **A blank with a known cause.** 734 parcel weights at B09 are blank from 4 to 17 May: the scale was away for repair. A recorded cause and dates: MAR.

#### [day3#six-scenarios] Six gaps: the mechanism, and where it pushes a number

*The debrief*

| Gap | Recorded statistic | Mechanism | Direction |
| --- | --- | --- | --- |
| phone blank, about 3% everywhere | mean size | MCAR | unbiased |
| size blank on the old form of B03, B11 | eligible households there | MAR | too low |
| size blank for large households | mean size | MNAR | too low |
| weight blank at B09 in May | kilograms of B09 in May | MAR | too low |
| nine days of B12 without rows | parcels in its districts | MAR | too low |
| donor type null for anonymous individuals | share of retailers | MNAR | too high |

#### [day3#check-mechanism] Name the mechanism

*Checkpoint*

**Question:** An online form offers household sizes 1 to 6; larger households leave the field blank. You compute the mean household size from the recorded values. Which line is right?

- A. MAR, since it depends on the channel; the mean is unbiased
- B. MNAR, since the value decides; the mean is too low
- C. MCAR, since a form is not a person; the mean is unbiased
- D. MNAR, since the value decides; the mean is too high

#### [day3#lab-3-1] Six gaps, six mechanisms

Lab 3.1 · 25 min

Tabulate where household sizes are missing, read the audit of home visits, inspect three more gaps in the logs and the API, then classify the six patterns by mechanism and give the direction of bias for each.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_1_classify_six_missingness.ipynb)

- [ ] Where household sizes are missing (7 min)
- [ ] What the audit shows (5 min)
- [ ] Three gaps in the logs and the API (6 min)
- [ ] Classify the six and give the direction of bias (7 min)
- [ ] ✱ Stretch: Why no test on the observed data can rule out the third mechanism

### Session 2: Imputation and its cost

#### [day3#s2] Imputation and its cost

*Session 2*

- Compute a complete-case estimate and say what it assumes
- Impute a single value and a value within groups
- Compare the estimates overall and by district

Course map: Day 3 of 4, session 2 of 4

#### [day3#no-neutral-option] Every way of handling a blank is an assumption about the households behind it

*There is no neutral option*

- **Drop the rows.** Keep the complete cases, rows with every value. Assumes the dropped households are like the kept ones.
- **One value for all.** Fill with the median: an imputation. Assumes every blank household is typical.
- **A value from similar households.** Impute from a group. Assumes that within the group, blank and recorded households are alike.

#### [day3#complete-case] Complete cases: the households that were easy to record

*Dropping the rows*

- 29,204 households take part; 6,461 do not
- The 6,461 are larger, more often eligible, and receive 2 or 3 parcels per visit
- Without them, the average of the eligible households is too low: 1.985, below the standard of 2

> **What goes wrong.** No value changed, and the result is reported as "the data": the assumption was never written down.

#### [day3#median-cost] The median gives every blank household five members

*One value for all*

- Estimate: **2.003**. Everybody is classified; nobody is dropped
- But most blank households have 7 members or more: 6,000 SAR over 7 is 857, eligible; over the imputed 5 it is 1,200, "not eligible"
- Their parcels leave the numerator with them

- **And the spread shrinks.** 6,461 households at one size: a spike that was never there.

#### [day3#within-groups] Use a recorded field that carries information about the missing one

*A value from similar households*

| Usual parcels per handout | Households | Median recorded size |
| --- | --- | --- |
| never collected | 6,162 | 4 |
| 1 | 7,571 | 3 |
| 2 | 12,574 | 6 |
| 3 | 2,897 | 10 |

- The desk hands out 1, 2 or 3 parcels by the family card: the log knows something the register lost
- Each blank gets the median of its group: 3,218 households get 6, and 1,694 get 10
- Estimate: **2.060**

#### [day3#three-estimates] Do the three methods agree on which districts fall short?

*The comparison table*

| Method | Estimate | Districts below the standard of 2 |
| --- | --- | --- |
| complete case | 1.985 | 13 |
| median imputed | 2.003 | 11 |
| imputed within groups | 2.060 | 7 |

> **Six districts change side.** D04, D08, D09, D12, D17 and D24 are below the standard by one method and above it by another: help could go to the wrong places.

#### [day3#check-imputation] Which estimate do you put first?

*Checkpoint*

**Question:** Sizes are blank mostly for large households, which receive more parcels per visit. Which of the three estimates do you present first?

- A. Complete case: it changes no value
- B. Median: simple and easy to explain
- C. The mean of the three, to be fair to each
- D. Within groups: it uses a recorded field related to the size

#### [day3#lab-3-2] Three estimates of one number

Lab 3.2 · 25 min

Estimate parcels per eligible household with complete cases, with the median size and with the median of similar households, and compare the three overall and by district.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_2_estimate_parcels_per.ipynb)

- [ ] The complete-case estimate (5 min)
- [ ] Impute the median (5 min)
- [ ] Impute within groups (8 min)
- [ ] The comparison table, overall and by district (7 min)
- [ ] ✱ Stretch: Draw a donor at random, twenty times

### Session 3: Sensitivity ranges

#### [day3#s3] Sensitivity ranges

*Session 3*

- Compute the logical bounds of an estimate
- Build a plausible range by shifting the imputed values
- Recommend one estimate with its range and its reason

Course map: Day 3 of 4, session 3 of 4

#### [day3#logical-bounds] Whatever the 6,461 households are, the estimate lies between 1.775 and 2.133

*The widest honest answer*

- Each blank household is eligible or not; you do not know which
- **Lowest:** exactly those that collected few parcels are eligible
- **Highest:** exactly those that collected many are eligible
- No assumption about sizes can leave this interval

- **Honest, and too wide.** The bounds straddle the standard of 2: they treat the most extreme case as seriously as any other.

#### [day3#plausible-range] Shift the imputed sizes: how far does the estimate move?

*A narrower range*

| Scenario for the blank households | Estimate |
| --- | --- |
| imputed size − 1 | 2.073 |
| imputed within groups | 2.060 |
| imputed size + 1 | 2.039 |
| imputed size + 2 | 2.020 |
| phone and online blanks are at least 7 | 2.040 |

The estimate stays between 2.02 and 2.07. Only the guesses vary, by amounts the audit makes believable: a sensitivity analysis.

#### [day3#district-verdicts] Which districts stay below the standard under every scenario?

*District by district*

- **Below · 7.** D07, D15, D22, D26 at 1.3 to 1.5. D11 and D19 near 1.75. D23 at 1.96 to 1.99.
- **Depends · 3.** D09, D17, D24: between 1.98 and 2.02. Reported as "cannot be classified with these data".
- **At or above · 20.** Above the standard in every scenario.

> **Three verdicts, not two.** "Depends" is a finding: it shows where one more audit would change a decision.

#### [day3#what-range-misses] D23 is "below" under every assumption about sizes, and is not below

*The limit of a sensitivity range*

- D23 and D24 are served by branch B12
- B12 sent no rows for 10 to 18 August: handouts happened and are in no file
- The range varied household sizes. It never varied the missing rows
- The generator's own count puts D23 at 2.25 parcels per eligible household

> **What goes wrong.** A range covers the assumption you varied and nothing else. "Robust to missing sizes" is not "robust".

#### [day3#recommendation] A recommendation has four parts

*Writing it down*

- **The paragraph.** About 2.06 parcels per eligible household per month (2.02 to 2.07 under different assumptions about the 18% with no recorded size). Seven districts are below the standard under every assumption; three depend on it. Blank sizes are filled from similar households, because they are mostly large.

- **An estimate**, not a list of three
- **Its range**, and what was varied
- **What holds across the range**, and what does not
- **The reason** for the method, in terms the director can check

#### [day3#check-range] What do you report for the district?

*Checkpoint*

**Question:** District D17 comes out at 1.98 under one scenario for the blank sizes and at 2.01 under another. The standard is 2. What does the report say about D17?

- A. It cannot be classified with these data; both values are shown
- B. Below the standard: 1.98 is the safe figure
- C. At the standard: the midpoint is 2.0
- D. It is left out until sizes are complete

#### [day3#lab-3-3] How far could it move?

Lab 3.3 · 25 min

Bound the estimate under best-case and worst-case assumptions about the households with no size, narrow it to a plausible range by shifting the imputed sizes, see which districts change side of the standard, and recommend an estimate.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_3_bound_estimate_under.ipynb)

- [ ] The logical bounds (7 min)
- [ ] A plausible range: shift the imputed sizes (8 min)
- [ ] Which districts change side of the standard (5 min)
- [ ] Recommend an estimate, with its reason (5 min)
- [ ] ✱ Stretch: The tipping point of one district

### Session 4: Measurement error and proxies

#### [day3#s4] Measurement error and proxies

*Session 4*

- Measure reporting error against an audit
- Simulate random and one-directional error
- Say what a proxy measures and what it does not
- Harmonise a measurement across a calibration change, or report the break

Course map: Day 3 of 4, session 4 of 4

#### [day3#recorded-and-wrong] A value can be present, valid, and wrong

*The other half of data quality*

- Household size is **reported by the household** at registration and is not verified
- It passes every rule; no rule can see that 7 should have been 5
- Only a second measurement can: here, 289 audited households with a recorded size

- **Two kinds of measurement error.** A recorded value that differs from the truth.
  **Random error:** up as often as down, for anybody.
  **Systematic error:** in one direction, or for one kind of household.

#### [day3#audit-error] 92% of recorded sizes are exact, and the mean error is almost zero

*Recorded against verified*

| Recorded − verified | Households |
| --- | --- |
| −1 | 18 |
| 0 | 266 |
| +1 | 2 |
| +2 | 3 |

- Mean error −0.035 members: a reviewer would call the column reliable
- 18 households under-report by one: a birth or a returning member not yet registered
- 5 over-report. Look at **who** they are before looking at how many

#### [day3#error-at-threshold] Who are the five over-reporters?

*Where the error sits*

| Reported | Verified | Income, SAR | Per verified member |
| --- | --- | --- | --- |
| 7 | 5 | 5,250 | 1,050 |
| 9 | 8 | 8,150 | 1,019 |
| 4 | 3 | 3,100 | 1,033 |
| 4 | 2 | 2,450 | 1,225 |
| 9 | 7 | 8,400 | 1,200 |

All five are just above the line of 1,000 SAR per member, eligible only by the reported size: a small error, exactly where the rule decides.

#### [day3#two-simulations] Which moves the headline more: random error in 8% of sizes, or over-reporting in 2.6%?

*Simulated error*

| Item | Value |
| --- | --- |
| random ±1, 8.0% of households | −0.006 |
| over-report, 1.4% | −0.028 |
| over-report, 2.6% | −0.055 |
| over-report, 5.2% | −0.107 |

Shift of the headline from 2.060, averaged over 200 simulated registers.

#### [day3#measurement-reveal] How far off is the headline because of sizes recorded wrong?

*What only synthetic data can show*

**2.062 → 2.131** the estimate with every size as reported, and with every size as it truly is

- Missing sizes cost up to 0.077; mis-reported sizes cost 0.069
- Only the first had a column of blanks to warn you

#### [day3#proxies] A stand-in measures what it measures, not what you wish it measured

*Fields that stand in*

- Parcels per handout are set by the desk from the family card: a proxy, a field standing in for the verified size band
- It disagrees with the recorded size for 1.5% of collecting households: a list for review
- It is silent about households that never collected: 323 eligible by the register, none in nine months

> **What goes wrong.** Defining "eligible" as "collected regularly": unserved households leave the denominator, and every district looks well served.

#### [day3#instrument-change] Weigh on both scales side by side, then put old readings on the new basis

*When the instrument changes*

| Weighed on both, 14 days | Old | New | Ratio |
| --- | --- | --- | --- |
| dry goods, 54 parcels | 12.49 kg | 12.02 kg | 0.962 |
| rice, 53 parcels | 10.45 kg | 10.05 kg | 0.962 |
| dates, 53 parcels | 8.39 kg | 8.06 kg | 0.960 |

- B05 replaced its scale on 1 August 2026; the old one read about 4% high
- Without the overlap, dry goods fall from 12.47 to 12.01 kg per parcel in August: the scale's drop
- Factor 0.962: July reads 12.00 kg on the new basis, level with August

#### [day3#comparability-break] One factor can distort: then report the break

*When not to link*

| B09's overlap | Old | New | Ratio |
| --- | --- | --- | --- |
| light parcels, under 8 kg | 6.12 kg | 6.06 kg | 0.99 |
| heavy parcels, 12 kg and over | 13.41 kg | 12.49 kg | 0.93 |

- One factor would over-correct light parcels and under-correct heavy ones
- Break the series when the ratio drifts, differs by group, or there is no overlap
- Then two series, a marked break, no trend drawn across it

#### [day3#check-direction] Which way does the headline move?

*Checkpoint*

**Question:** A few households just above the income line report one or two members more than they have, and so count as eligible. Branch desks hand out parcels by the family card. What happens to "parcels per eligible household"?

- A. Nothing measurable: the errors are too few
- B. It rises: larger households receive more parcels
- C. It falls: they enter the denominator and collect almost nothing
- D. It cannot be said without verifying every household

#### [day3#lab-3-4] When the answer itself is wrong

Lab 3.4 · 25 min

Measure the reporting error of household size in the audit, simulate random error and over-reporting near the eligibility line, and measure the shift of the headline under each.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-202/blob/main/labs/D3_4_simulate_self_report.ipynb)

- [ ] Measure the reporting error in the audit (6 min)
- [ ] Simulate random error (7 min)
- [ ] Simulate over-reporting near the line (7 min)
- [ ] The shift table and a proxy (5 min)
- [ ] ✱ Stretch: How large an audit to see a 2% error rate?

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Why, before what.** The reason for a blank, from the source note and outside data, decides which remedy is honest.
- **An estimate, a range, a reason.** 2.06, between 2.02 and 2.07; seven districts below under every assumption, three undecided.
- **A range covers what you varied.** Not the nine days of B12, and not sizes that were recorded wrong.

#### [day3#next] Validate, load and report, then choose your capstone question

*Next · Day 4*

- Rules that run on every rebuild, and a batch that breaks them
- Loads that give the same table when they run twice, and a feed of changes with deletes
- The quality report, written from the outputs of one command
- Three capstone questions on a second extract with other faults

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

## Capstone: Capstone project presentations

Each participant rebuilds a dataset from raw files, live, and defends it: eight minutes, then four minutes of questions

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Data Acquisition, Preparation and Quality*

Capstone: Each participant rebuilds a dataset from raw files, live, and defends it: eight minutes, then four minutes of questions

Data Science Track · 4 teaching days + capstone day · 8 min talk and demo · 4 min Q&A · DS-202

#### [capstone#agenda] How the presentations run

*Capstone*

- **Expectations and final prep**: the rubric, a rebuild from a fresh clone, then the first defences
- **Defences**: eight minutes each with a live rebuild and one corrupted input, then four minutes of questions
- **Review and closing**: the trainer's review, remaining questions, the follow-up task

#### [capstone#rubric] The rubric

*How presentations are scored*

| Item | Value |
| --- | --- |
| Provenance | 15% |
| Joins and reconciliation | 25% |
| Cleaning and validation | 25% |
| Missing data and sensitivity | 20% |
| Personal data and reproducibility | 15% |

> **Every claim has a count.** Rows in, rows out, rows set aside; rules run, rules failed; an estimate with its range.

> **How the course is assessed.** This rubric is 75% of the mark and the live defence 25%. To pass: 70% overall and at least 60% on the rubric.

#### [capstone#format] Eight minutes of defence, then four minutes of questions

*Format*

- **1 · The question.** Which question, which population, which sources. One minute, no slides needed.
- **2 · The rebuild.** One command on the raw files. Then the assessor corrupts one input file: rebuild, and show which rule fails and why.
- **3 · The answer and its limits.** The estimate with its range, and the one limit that matters most to the person who asked.

> **Peer feedback.** After each defence, everyone writes one strength, one question and one suggestion.

#### [capstone#running-order] Who presents when

*Running order*

| # | Presenter | Question |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first presentation*

Clone your repository into a new folder, run your one command there, and search the clone for a raw personal field.

#### [capstone#now-presenting] Defence and rebuild

*Now presenting*

##### Questions

#### [capstone#review] What the presentations showed

*Trainer review*

- **Strongest patterns.** What several projects got right.
- **Common gaps.** What most projects would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** a provenance file and a rule suite for one dataset from your work, or one open dataset. The brief is `labs/follow_up.md`
- **Your repository stays yours:** keep it rebuildable, and add the rule for the fault the assessor found today

**Next in the Data Science stream:** the other DS-200 courses prepare for the same DS Assistant badge; your trainer has the current schedule.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Data Acquisition, Preparation and Quality
