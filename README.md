# Blinkit Delivery SLA Diagnostic

## Project scope
This repository investigates where the synthetic Blinkit 10-minute delivery promise breaks across Mumbai and Bengaluru. The dataset is synthetic and does not represent Blinkit's real operations.

## Environment
Python 3.9 or newer. Install dependencies with `pip install -r requirements.txt`.

## Run order
Run all commands from the repository root, in this order:

1. `python3 generate_data.py`
2. `python3 code/part_a.py`
3. `python3 code/part_b.py`
4. `python3 code/part_c.py`

The `generate_data.py` and `helpers.py` files are committed verbatim from the project brief. Part A is implemented in `code/part_a.py`. An AI assistant helped draft and debug the Part A code; the author must review and understand every line before submission.

## Data fingerprint
```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Part A cleaning decisions
- Exact duplicate rows are removed, keeping the first occurrence, because duplicate copies would otherwise count the same order more than once.
- Blank delivery times are counted and then dropped because an order with no recorded delivery duration cannot be classified against the 10-minute SLA without inventing a value.
- Impossible delivery times above 90 minutes and distances above 10 km are counted and replaced with the median of valid values in their respective columns to limit the influence of obvious typing errors.
- The valid delivery and distance medians are calculated on the de-duplicated data before either column is changed, so replacements cannot affect the medians used to make them.
- Cluster and category labels are standardised using the exact mappings and text transformations in the brief so equivalent spellings are grouped consistently.
- `on_time` uses the inclusive threshold `delivery_min <= 10`; `on_time_strict` separately records the stricter `< 10` interpretation as a guardrail.

## Part C
Part C is implemented in `code/part_c.py`. It checks predictor correlations, fits the full and final OLS models using `ols_report`, sizes the three fixes with the brief's pinned formulas, computes order-level predictions and residuals, and writes `outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, `outputs/part_c_residual_by_cluster.csv` and `docs/part_c_findings.md`.

## Part B
Part B is implemented in `code/part_b.py`. It rebuilds the Part A clean table, creates the four required summary CSVs, performs the two pinned one-tailed Welch tests, and writes `outputs/part_b_results.txt` and `docs/part_b_findings.md`.

## Part A outputs
See `outputs/part_a_results.txt`, `outputs/fingerprint.txt`, `docs/kpi_tree.md` and `docs/data_dictionary.md`.


## Part D — AI governance and executive story
- `agent/agent_spec.md`: five-field agent specification, Level 2 co-pilot autonomy and guardrails.
- `agent/grounding_pack.md`: sourced facts from committed outputs and decision guidelines.
- `agent/baseline_run.md`, `agent/run_1.md`, `agent/verification_log.md`: capture the two actual fresh-chat runs and verify the guided response. **These files preserve the two assistant replies supplied in the project conversation and the claim-by-claim verification. The chat setup and plan were not independently audited; review the run records and add any missing run metadata before submission.**
- `docs/chart_spec.md`: three chart specifications and the value tables copied from outputs.
- `docs/executive_memo.md`: regional operations memo (under 300 words).

The assistant helped draft the code and written deliverables; all reported numeric values were taken from the executed project outputs. The student must review the work, understand the scripts, verify the two experiment records and all claims, and complete the reviewer sign-off before submission.
