# Quantitative Signal Detection in Post-Market Drug Surveillance

**FAERS Studio — Digital Egypt Pioneers Initiative (DEPI), Round 5**

[![Live Application](https://img.shields.io/badge/Live%20Application-FAERS%20Studio-176B87?style=flat-square)](https://faers-studio.vercel.app/)
![Python](https://img.shields.io/badge/Python-ETL-3776AB?style=flat-square)
![DuckDB](https://img.shields.io/badge/DuckDB-Analytics-334155?style=flat-square)
![FAERS](https://img.shields.io/badge/FDA-FAERS-334155?style=flat-square)

**[Explore the live project website](https://faers-studio.vercel.app/)**

| Team | Group | Round | Dataset coverage |
| :--- | :--- | :--- | :--- |
| The_Inner_Circle | `CAI5_DAT3_S1` | `773` | 2021Q1–2026Q2 |

## Table of Contents

- [Project Overview](#project-overview)
- [Objectives](#objectives)
- [Data Pipeline](#data-pipeline)
- [Dataset and KPIs](#dataset-and-kpis)
- [Data Limitations](#data-limitations)
- [Recommendations](#recommendations)
- [Work Plan](#work-plan)
- [Team and Responsibilities](#team-and-responsibilities)
- [Project Files](#project-files)
- [References](#references)

## Project Overview

Quantitative Signal Detection in Post-Market Drug Surveillance is an end-to-end pharmacovigilance data engineering and analytics project built on the FDA Adverse Event Reporting System (FAERS). The pipeline consolidates 22 quarterly releases spanning **2021Q1–2026Q2**, transforming over 132 million raw records across seven relational tables into a deduplicated, RxNorm-enriched analytical warehouse.

The project supports exploratory drug safety analysis, quantitative disproportionality signal detection, and interactive post-market surveillance dashboards. Its purpose is to identify drug–event reporting associations that warrant further investigation, rather than establish clinical causality.

## Objectives

- Consolidate and standardize quarterly FAERS data into a consistent relational dataset.
- Improve data quality through duplicate archiving, integrity checks, and anomaly detection.
- Normalize drug names and enrich drug information using RxNorm.
- Extract structured dosage information from verbatim dose fields.
- Explore reported adverse events, patient demographics, indications, and outcomes using SQL.
- Identify potential safety signals and communicate findings through interactive visualizations.

## Data Pipeline

```mermaid
flowchart TD
    A[FAERS quarterly releases and deleted case lists] --> B[Python ingestion and schema standardization]
    B --> C[Deduplication and data quality audits]
    C --> D[Dose parsing and RxNorm enrichment]
    D --> E[Parquet analytical warehouse]
    E --> F[DuckDB and SQL exploratory analysis]
    F --> G[Quantitative signal detection]
    G --> H[FAERS Studio and reporting]
    C --> I[Audit logs and review queues]
    D --> I
```

| Technology | Purpose |
| :--- | :--- |
| Python | ETL, text standardization, cleaning, dose parsing and enrichment |
| DuckDB | Analytical processing and relational queries |
| SQL | Exploratory analysis, cohort profiling and signal detection |
| Parquet | Efficient columnar storage for large datasets |
| CSV | Accessible data exports and audit reports |
| RxNorm | Standardized drug terminology and concept mapping |
| Vercel | Hosting for the project website |

## Dataset and KPIs

| Quarterly releases | Retained table rows | Core tables | Referential integrity |
| :---: | ---: | :---: | :---: |
| 22 | 131,886,244 | 7 | 100% |

### Core FAERS Tables

| Table | Description | Retained rows |
| :--- | :--- | ---: |
| `DEMO` | Patient demographics and administrative information | 9,418,080 |
| `DRUG` | Reported drug information | 42,541,211 |
| `REAC` | Reported adverse reaction terms | 31,653,048 |
| `INDI` | Reported drug indications | 27,420,520 |
| `THER` | Therapy start and end dates | 13,429,451 |
| `OUTC` | Reported patient outcomes | 7,154,180 |
| `RPSR` | Report sources | 269,754 |
| **Total** | **Across all seven tables** | **131,886,244** |

### Achieved Data Engineering and Quality KPIs

| Metric | Reported result |
| :--- | ---: |
| Consecutive quarterly releases | 22 |
| Orphan records across child tables linked to DEMO | 0 |
| FDA deleted case IDs isolated | 95,602 |
| Exact duplicate rows archived | 502,965 |
| Anomaly and review flags across DEMO and DRUG | 1,060,011 |

These figures are reported in the original project documentation. Retained rows are not counts of unique patients or adverse events, and referential integrity does not imply clinical completeness or accuracy.

### Analytical and Reporting Targets

- Complete SQL-based exploratory analysis and disproportionality signal detection across suspect drugs and serious reported outcomes.
- Deliver interactive visualizations of adverse-event trends, patient demographics, reporting sources, and potential drug–event signals.

## Data Limitations

FAERS is a spontaneous reporting system. Although data cleaning and enrichment improve usability, they cannot eliminate the inherent limitations of the source reports.

| ID | Limitation | Analytical impact |
| :--- | :--- | :--- |
| L1 | **Inconsistent and irregular reporting** | Reports are submitted at varying intervals, with differences in reporting frequency and delays across products, periods, and reporters. Observed trends may reflect reporting behavior rather than changes in drug safety. |
| L2 | **Incomplete adverse-event reports** | Missing demographic information, clinical history, dates, and outcomes reduce the reliability of subgroup comparisons and clinical interpretation. |
| L3 | **Incomplete or inconsistent drug names** | Partial names, abbreviations, misspellings, and brand/generic variations complicate accurate drug identification and aggregation. |
| L4 | **Ambiguous dosage and formulation information** | Missing or inconsistent strengths, dosage forms, units, routes, and frequencies limit exposure characterization and dose-related analyses. |
| L5 | **Duplicate and follow-up reports** | The same patient case may be submitted repeatedly or updated by multiple reporters, potentially inflating counts unless duplicates and case versions are reconciled. |
| L6 | **Reporting bias and variable verification** | Reports originate from consumers, healthcare professionals, and manufacturers, with varying levels of clinical detail and verification. Underreporting, selective reporting, and publicity-related reporting may distort observed associations. |
| L7 | **Insufficient clinical evidence** | Some reports lack adequate temporal, diagnostic, or clinical context. For example, an off-label use entry alone does not establish an adverse reaction or a causal relationship. Such records can provide limited actionable clinical insight. |

## Recommendations

The following measures are proposed to mitigate the identified limitations. They are recommendations, not claims that every measure has already been implemented.

| ID | Recommended action | Expected benefit |
| :--- | :--- | :--- |
| R1 | Monitor reporting delays and quarterly completeness. Compare consistent time windows and stratify by report source. | More transparent temporal comparisons and better recognition of reporting fluctuations. |
| R2 | Implement completeness checks, missingness profiles, and quality flags. Avoid unsupported imputation of critical clinical fields. | Improved visibility into data quality and uncertainty. |
| R3 | Normalize drug names using RxNorm, retain original values and mapping provenance, and review unresolved or ambiguous mappings. | More consistent drug identification and aggregation. |
| R4 | Standardize dosage units, strengths, routes, and formulations where supported by the evidence. Retain verbatim values and flag uncertain records. | More reliable exposure characterization. |
| R5 | Reconcile case identifiers and versions, distinguish follow-up submissions from distinct cases, and maintain an auditable duplicate archive. | Reduced double counting and improved reproducibility. |
| R6 | Stratify analyses by reporter type and time period, conduct sensitivity analyses, and corroborate signals with independent evidence where available. | Better assessment of reporting bias and robustness. |
| R7 | Prioritize reports with adequate clinical context for expert review and corroborate potential signals using clinical literature and other validated evidence. | More defensible signal interpretation and prioritization. |

> [!IMPORTANT]
> FAERS reports do not establish that a drug caused an adverse event. Disproportionality measures identify reporting associations, not causal effects or incidence rates. FAERS lacks a reliable denominator for calculating population-level incidence. Potential safety signals require further clinical and regulatory evaluation before conclusions are drawn.

## Work Plan

| Phase | Scope and deliverables | Status from original project documentation |
| :--- | :--- | :--- |
| Phase 1 — Data Acquisition | Ingestion of 22 quarterly FAERS ASCII/XML releases and FDA deleted case lists | Completed |
| Phase 2 — Data Engineering and Cleaning | Schema standardization, non-destructive duplicate archiving, orphan checks, verbatim dose parsing, and RxNorm/formulation enrichment | Completed |
| Phase 3 — EDA and SQL | Relational querying, cohort profiling, and quantitative safety signal detection | In Progress |
| Phase 4 — Visualization and Reporting | Interactive dashboards, clinical safety findings, and final capstone presentation | Pending in original plan; project website available |

## Team and Responsibilities

| Team member | Role | Contributions |
| :--- | :--- | :--- |
| Abdelrahman Ezzat Abdelfattah Mohamed | Team Leader | Project coordination, data governance, data collection, EDA, and end-to-end SQL analysis |
| Ahmed Mohamed Yehia Soliman | Member | Python ETL, consolidation of seven core tables, text standardization, duplicate archiving, quality audits, drug-name normalization, `DOSE_VBM` parsing, and RxNorm mapping integration |
| Moaz Mohamed Kamel Essa | Member | Data exploration, cleaning validation, and quality review |
| Youssef Sami Georges Naggar | Member | Data repository management, pipeline storage organization, and analytical support |
| Ahmed Nasser Ahmed Abdul Halim | Member | Data preparation, quality verification, and analytical/reporting support |
| Ziad Hazem Hussain Mahmoud | Member (Inactive) | — |

**Instructor:** Amr Ayyad, MSc — Data Analysis Instructor, Digital Egypt Pioneers Initiative (DEPI).

## Project Files

The GitHub repository contains project documentation. The cleaned dataset and audit artifacts are maintained separately in the shared Drive workspace.

**[Access the FAERS_Cleaned_2021_2026_pro dataset and audit reports](https://drive.google.com/drive/folders/1PYbxzwRDdb9GBLag11gdP1YhdGUfA0Ym?usp=sharing)**

```text
FAERS_Cleaned_2021_2026_pro/
├── cleaned_parquet/
│   ├── demo.parquet
│   ├── drug.parquet
│   ├── reac.parquet
│   ├── outc.parquet
│   ├── ther.parquet
│   ├── indi.parquet
│   ├── rpsr.parquet
│   ├── deleted_cases.parquet
│   ├── drug_dose_extraction.parquet
│   ├── drug_enrichment.parquet
│   └── rxnorm_row_links.parquet
├── cleaned_csv/                 # Annual CSV partitions
├── cleaned_latest_csv/          # Consolidated CSV exports
└── reports/
    ├── quality_summary.json
    ├── load_statistics.csv
    ├── period_coverage.csv
    ├── all_table_flag_counts.csv
    ├── drug_flag_counts.csv
    ├── dose_parsing_summary.csv
    ├── dose_parsing_review.csv
    ├── formulation_review.csv
    └── rxnorm_mapping_review.csv
```

| Artifact | Purpose |
| :--- | :--- |
| `deleted_cases.parquet` | Isolated FDA deleted case identifiers |
| `drug_dose_extraction.parquet` | Parsed dose amount, unit, frequency, and route |
| `drug_enrichment.parquet` | Canonical drug names, RxCUIs, and formulation hints |
| `rxnorm_row_links.parquet` | Row-level RxNorm concept mappings |
| `quality_summary.json` | Row accounting and referential integrity metrics |
| `load_statistics.csv` | Quarterly ingestion and deduplication statistics |
| `period_coverage.csv` | Quarter coverage status tracker |
| Flag counts and review CSVs | Anomaly summaries and unresolved dose, formulation, and RxNorm mapping review queues |

## References

- [FDA — FAERS quarterly data files](https://fis.fda.gov/extensions/FPD-QDE-FAERS/FPD-QDE-FAERS.html)
- [FDA — FAERS public dashboard and reporting limitations](https://www.fda.gov/drugs/questions-and-answers-fdas-adverse-event-reporting-system-faers/fda-adverse-event-reporting-system-faers-public-dashboard)
- [National Library of Medicine — RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/index.html)
- [Original project repository](https://github.com/Abdelrahman-Ezzat-A/Quantitative-Signal-Detection-in-Post-Market-Drug-Surveillance)

---

**FAERS Studio** | The_Inner_Circle | Digital Egypt Pioneers Initiative

[Live Website](https://faers-studio.vercel.app/) · [Project Repository](https://github.com/Abdelrahman-Ezzat-A/Quantitative-Signal-Detection-in-Post-Market-Drug-Surveillance)
