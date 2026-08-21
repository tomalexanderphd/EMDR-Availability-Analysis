# EMDR Availability Across U.S. Behavioral Health Facilities

Facility-level analysis of the 2024 National Substance Use and Mental Health Services
Survey (N-SUMHSS) public use file.

## Summary

This analysis maps which U.S. mental health treatment facilities offer Eye Movement
Desensitization and Reprocessing (EMDR), and what distinguishes those that do. Of the
14,237 facilities in the analytic base — those asked about, and reporting on, the
treatment-approach battery — 18.9% report offering EMDR. In a logistic regression on
11,436 complete cases with state-clustered standard errors and adjustment for facility
treatment focus, the strongest correlate is the breadth of a facility's psychotherapy
portfolio: each additional therapy modality offered is associated with 1.69 times the
odds of also offering EMDR (95% CI 1.45–1.96), consistent with EMDR being adopted as an
add-on to an existing portfolio rather than as a substitute for other modalities.
Hospital and inpatient settings are markedly less likely to offer it (AOR 0.18), and
among mutually exclusive payer types, facilities accepting Medicaid but not private
insurance are less likely to offer EMDR than those accepting both (AOR 0.54). Findings
are descriptive and associational: the design is cross-sectional, the sample is a
near-census of responding facilities analysed without survey weights, and no causal
claims are made.

Robustness is assessed with multiple imputation (MICE, m=20), state fixed effects, a
null-imposed wild cluster bootstrap, an E-value for unmeasured confounding, a
specification curve, alternative population definitions, and a payer-mix decomposition.

## Data

This repository does **not** include the raw data. The 2024 N-SUMHSS public use file is
freely available from SAMHSA and should be downloaded directly from the source:

- N-SUMHSS data files: <https://www.samhsa.gov/data/data-we-collect/n-sumhss-national-substance-use-and-mental-health-services-survey/datafiles>
- 2024 release: <https://www.samhsa.gov/data/data-we-collect/n-sumhss-national-substance-use-and-mental-health-services-survey/datafiles/2024>
- 2024 codebook (PDF): <https://www.samhsa.gov/data/system/files/media-puf-file/N-SUMHSS-2024-DS0001-info-codebook_v1.pdf>

Place the CSV in the repository root, named exactly:

    NSUMHSS_2024_PUF_CSV.csv

## Running the analysis

Open `emdr_nsumhss_2024.ipynb` and run the cells top to bottom. The notebook is
organised as numbered chunks (Chunk 0 through Chunk 17, plus a Chunk 1b diagnostic);
each chunk ends with a verification block that asserts its own results, so a failed
assertion stops the run at the point where something went wrong.

Chunk 0 creates `outputs/` and `outputs/figs/`, which are written by later chunks and
are not tracked in this repository. All figures, CSV exports, and `results.xlsx` are
regenerated from scratch on a clean run. The random seed is fixed at 2024.

Total runtime is roughly one minute; the multiple imputation in Chunk 13 accounts for
about 20 seconds of it.

## Repository contents

| path | description |
|---|---|
| `emdr_nsumhss_2024.ipynb` | The complete analysis, chunk by chunk, with stored outputs |
| `outputs/recode_script.py` | Auto-deposited recode specification: every derived variable |
| `.gitignore` | Excludes raw data, SAMHSA documentation, and generated outputs |

## Software

Analysis run on macOS (Darwin, arm64) with:

| package | version |
|---|---|
| Python | 3.12.6 |
| pandas | 2.3.3 |
| numpy | 2.4.0 |
| scipy | 1.16.3 |
| statsmodels | 0.14.6 |
| scikit-learn | 1.8.0 |
| matplotlib | 3.10.8 |
| seaborn | 0.13.2 |
| plotly | 6.9.0 |
| kaleido | (installed) |

`plotly` and `kaleido` are required only for the state choropleth in Chunk 4; the rest
of the notebook runs without them.
