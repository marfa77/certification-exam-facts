---
license: cc-by-4.0
pretty_name: Professional Certification Exam Facts (PTCB, CFA, FRM, FINRA Series, NBRC)
language: [en]
size_categories: [n<1K]
tags: ["certification", "exam", "cfa", "frm", "finra", "series-7", "ptcb", "nbrc", "open-data", "exam-prep"]
configs:
  - config_name: default
    data_files:
      - split: train
        path: exams.csv
---


Open, source-linked facts for professional certification and licensing exams: PTCB PTCE, CFA Level I/II, FRM Part I/II, FINRA SIE and Series 6/7/63/65/66/79/99, and NBRC TMC/CSE/RT. Each row has the official fee, number of questions, exam time, pass mark, the official source URL and a verified date.

- Data: [`exams.csv`](exams.csv) · [`exams.json`](exams.json)
- Rows: **16** · License: **CC BY 4.0** · Last verified: **2026-12-03** (every value fetched from the official page on that date)
- Rule: a value that could not be confirmed on an official page is left **blank** (null in JSON) and the reason is in `notes` / `*_note`.

## Exams at a glance

| Exam | Body | Questions (total) | Time (min) | Pass | Fee (standard) | Official source |
|---|---|---|---|---|---|---|
| Pharmacy Technician Certification Exam (PTCE) | Pharmacy Technician Certification Board | 90 | 110 | 1400 | USD 129 | [source](https://ptcb.org/credentials/certification/certified-pharmacy-technician/) |
| CFA Level I exam | CFA Institute | 180 | 270 | — | — | [source](https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-i-exam) |
| CFA Level II exam | CFA Institute | 88 | 264 | — | — | [source](https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-ii-exam) |
| FRM Exam Part I | Global Association of Risk Professionals | 100 | — | — | USD 800 | [source](https://www.garp.org/frm) |
| FRM Exam Part II | Global Association of Risk Professionals | 80 | — | — | USD 800 | [source](https://www.garp.org/frm) |
| Securities Industry Essentials (SIE) exam | FINRA | 75 | 105 | 70 | USD 100 | [source](https://www.finra.org/registration-exams-ce/qualification-exams/securities-industry-essentials-exam) |
| Series 6 (Investment Company and Variable Contracts Products Representative) | FINRA | 50 | 90 | 70 | USD 100 | [source](https://www.finra.org/registration-exams-ce/qualification-exams/series6) |
| Series 7 (General Securities Representative) | FINRA | 125 | 225 | 72 | USD 395 | [source](https://www.finra.org/registration-exams-ce/qualification-exams/series7) |
| Series 63 (Uniform Securities Agent State Law Exam) | NASAA | 65 | 75 | 43/60 | USD 147 | [source](https://www.finra.org/registration-exams-ce/qualification-exams/series63) |
| Series 65 (Uniform Investment Adviser Law Exam) | NASAA | 140 | 180 | 92/130 | USD 187 | [source](https://www.finra.org/registration-exams-ce/qualification-exams/series65) |
| Series 66 (Uniform Combined State Law Exam) | NASAA | 110 | 150 | 73/100 | USD 177 | [source](https://www.finra.org/registration-exams-ce/qualification-exams/series66) |
| Series 79 (Investment Banking Representative) | FINRA | 75 | 150 | 73 | USD 395 | [source](https://www.finra.org/registration-exams-ce/qualification-exams/series79) |
| Series 99 (Operations Professional) | FINRA | 50 | 90 | 68 | USD 100 | [source](https://www.finra.org/registration-exams-ce/qualification-exams/series99) |
| Therapist Multiple-Choice (TMC) Examination | National Board for Respiratory Care | 160 | 180 | — | USD 190 | [source](https://www.nbrc.org/examinations/rrt/) |
| Clinical Simulation Examination (CSE) | National Board for Respiratory Care | 22 | 240 | — | — | [source](https://www.nbrc.org/examinations/rrt/) |
| Respiratory Therapy (RT) Examination (new, effective January 2027) | National Board for Respiratory Care | 185 | 240 | — | — | [source](https://www.nbrc.org/examinations/rrt/) |


## Columns

- `id`, `exam`, `credential`, `body`, `country`
- `fee_amount`, `fee_currency`, `fee_note`: fee as published by the body (blank if not verifiable); `fee_note` explains what the fee covers
- `questions_total`, `questions_scored`: number of questions and, where published, the scored subset
- `duration_min`: published exam time in minutes
- `pass_score`, `pass_scale`: the pass mark exactly as the body states it, and what it means
- `corequisite`: prerequisite or corequisite exam where the body lists one
- `source_url`, `extra_source_urls`: official pages for the row
- `practice_url`: free practice page on uniprep2go.study (blank when none exists)
- `last_verified`, `notes`

## How the data was checked

Each row links to the official page(s) it was read from (`source_url`, `extra_source_urls`). Values were read from those pages on 2026-12-03. Derived numbers are not entered (for example a pass mark given only as a percentage is not converted to a count). Fees change: always confirm on the official page before paying or booking.

## Notable blanks

- CFA Level I and II fees: the official page shows per-level fees only in an interactive tool; the static text gives a USD 3,520 to 4,570 range for all three levels, which is not a per-level fee.
- CFA, FRM and NBRC passing scores: not stated as numbers on the fetched official pages.
- FRM exam length, NBRC CSE and RT exam fees: not found on the fetched official pages.

## Related free practice

Free readiness checks and practice mocks for these exams are on [UniPrep2Go](https://uniprep2go.study/mock-exams):

- [Pharmacy Technician Certification Exam (PTCE)](https://uniprep2go.study/mock-exams/ptcb-pharmacy-technician-mock)
- [CFA Level I exam](https://uniprep2go.study/mock-exams/cfa-level-1-readiness-check)
- [CFA Level II exam](https://uniprep2go.study/mock-exams/cfa-level-2-readiness-check)
- [FRM Exam Part I](https://uniprep2go.study/mock-exams/frm-part-1-readiness-check)
- [Securities Industry Essentials (SIE) exam](https://uniprep2go.study/mock-exams/sie-full-mock)
- [Series 6 (Investment Company and Variable Contracts Products Representative)](https://uniprep2go.study/mock-exams/series-6-readiness-check)
- [Series 7 (General Securities Representative)](https://uniprep2go.study/mock-exams/series-7-readiness-check)
- [Series 63 (Uniform Securities Agent State Law Exam)](https://uniprep2go.study/mock-exams/series-63-readiness-check)
- [Series 65 (Uniform Investment Adviser Law Exam)](https://uniprep2go.study/mock-exams/series-65-readiness-check)
- [Series 66 (Uniform Combined State Law Exam)](https://uniprep2go.study/mock-exams/series-66-readiness-check)
- [Series 79 (Investment Banking Representative)](https://uniprep2go.study/mock-exams/series-79-readiness-check)
- [Series 99 (Operations Professional)](https://uniprep2go.study/mock-exams/series-99-readiness-check)
- [Therapist Multiple-Choice (TMC) Examination](https://uniprep2go.study/mock-exams/nbrc-tmc-readiness-check)

## Contribute / report an error

Open an issue with the official URL showing the correct value. Data: CC BY 4.0 (see [LICENSE](LICENSE)). Cite as: *certification-exam-facts, UniPrep2Go, https://uniprep2go.study (verified 2026-12-03)*.
