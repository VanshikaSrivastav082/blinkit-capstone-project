# Grounding pack — facts and decision rules

## Grounding data

All facts below are from the committed project outputs. The dataset is synthetic and covers 28 generated order dates.

| # | Fact the assistant must treat as true | Value | Source file |
|---:|---|---:|---|
| 1 | Raw extract row count | 9,060 | `outputs/part_a_results.txt` — `raw_rows` |
| 2 | Exact duplicate rows removed | 60 | `outputs/part_a_results.txt` — `duplicate_rows` |
| 3 | Clean analysis row count | 8,734 | `outputs/part_a_results.txt` — `rows_clean` |
| 4 | City split after cleaning | Mumbai 4,349; Bengaluru 4,385 | `outputs/part_a_results.txt` — `orders_mumbai`, `orders_bengaluru` |
| 5 | Inclusive on-time rate (`delivery_min <= 10`) | 77.9025% | `outputs/part_a_results.txt` — `on_time_pct` |
| 6 | Strict on-time rate (`delivery_min < 10`) | 65.0905% | `outputs/part_a_results.txt` — `on_time_pct_strict` |
| 7 | Lowest cell: Andheri evening | 472 orders; 8.2627% on time | `outputs/part_b_cell_table.csv` — `Andheri | Evening` |
| 8 | Second-lowest cell: Koramangala evening | 484 orders; 30.5785% on time | `outputs/part_b_cell_table.csv` — `Koramangala | Evening` |
| 9 | Third-lowest cell: Whitefield lunch | 367 orders; 51.4986% on time | `outputs/part_b_cell_table.csv` — `Whitefield | Lunch` |
| 10 | Lowest band | Evening: 2,757 orders; 54.2256% on time | `outputs/part_b_band_table.csv` — `Evening` |
| 11 | Lowest category | Fruits & Vegetables: 1,891 orders; 62.8239% on time | `outputs/part_b_category_table.csv` — `Fruits & Vegetables` |
| 12 | Bottleneck-cell versus other-orders Welch test | means 12.0907 vs 8.1374 minutes; one-tailed p-value 0.0000 (rounded); reject H0 at 0.05 | `outputs/part_b_results.txt` — `test1_*` |
| 13 | Thane versus Powai Welch test | means 8.2602 vs 8.3104 minutes; one-tailed p-value 0.2697; fail to reject H0 | `outputs/part_b_results.txt` — `test2_*` |
| 14 | Full and final model fit | Full-model R² 0.6792; final-model R² 0.6790; n = 8,734 | `outputs/part_c_results.txt` — `full_model_r2`, `model_r2`, `model_n` |
| 15 | Rider availability proxy and evening indicator correlation | -0.9607 | `outputs/part_c_results.txt` — `corr_riders_evening_peak` |
| 16 | Three modelled fix estimates, pure rank | Shorter radius 0.5 km: 9,028.5037 minutes; evening capacity: 7,017.7456; produce picking: 2,960.5123 | `outputs/part_c_results.txt` — `fix_rank_*` |
| 17 | Cluster with mean residual above +0.5 minutes | Andheri: +0.9345 minutes | `outputs/part_c_results.txt` — `top_residual_cluster*`; `outputs/part_c_residual_by_cluster.csv` |

**Important interpretation:** the printed p-value `0.0000` is rounded to four decimal places; it is not a literal probability of zero.

## Decision guidelines

1. **Use the cell table to locate the problem.** A city-wide average is not enough. Compare cluster-by-band cells, and respect the minimum 150-order threshold used for the bottleneck shortlist.
2. **Keep the SLA definition consistent.** The project defines on-time as `delivery_min <= 10`. The `< 10` value is a sensitivity check, not a replacement definition.
3. **Read statistical tests with their design.** Use alpha = 0.05. Reject H0 only when the stated one-tailed p-value is below 0.05. Failure to reject is not proof of equality.
4. **Treat the bottleneck p-value cautiously.** The three worst cells were selected after examining their rates, so the subsequent comparison is selected on the same data and should not be presented as an independent confirmatory test.
5. **Read fix estimates as modelled opportunity, not guaranteed savings.** Keep the pure minutes-saved ranking visible. Any different operational sequence must explain feasibility, targeting and reversibility.
6. **Do not infer causality from OLS.** Coefficients are conditional associations in this synthetic observational dataset. The rider ratio's -0.9607 correlation with evening peak makes its full-model coefficient difficult to interpret independently.
7. **Use residuals to identify model limits, not blame.** Andheri's +0.9345-minute average residual signals underprediction on average; it does not identify the cause.
8. **Test before scaling.** Recommend a randomised, controlled pilot with a predeclared primary metric and decision rule. Keep assignment and spillover risks explicit.

## Guardrails
- Never send personally identifiable information to a cloud assistant; use approved, de-identified aggregates only.
- Never imply that the synthetic sample is actual Blinkit operational data.
- Never invent missing values or turn association into causation.
- Never recommend a live operational change without human approval and a controlled test.
