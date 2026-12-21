# D.2 Verification log — baseline versus guided run

The two replies below were supplied by the user as complete chat responses. I checked the guided reply against the committed project outputs and the grounding pack. Verdicts apply to the specific claims quoted; they do not establish that any operational recommendation will work in practice.

## Claim-by-claim verification

| # | Exact claim from guided reply | Authoritative source and check | Verdict |
|---:|---|---|---|
| 1 | “These findings are based on 8,734 cleaned orders across 28 generated dates.” | `outputs/part_a_results.txt`: `rows_clean = 8734`; `agent/grounding_pack.md`: dataset covers 28 generated order dates. | Supported |
| 2 | “Andheri evening (Mumbai) ... only 8.26% of 472 orders met the 10-minute SLA.” | `outputs/part_b_cell_table.csv`: Andheri | Evening, 472 orders, 8.2627% on time. | Supported |
| 3 | “Koramangala evening (Bengaluru) ... 30.58% of 484 orders were on time.” | `outputs/part_b_cell_table.csv`: Koramangala | Evening, 484 orders, 30.5785% on time. | Supported |
| 4 | “Whitefield lunch (Bengaluru) ... 51.50% of 367 orders were on time.” | `outputs/part_b_cell_table.csv`: Whitefield | Lunch, 367 orders, 51.4986% on time. | Supported |
| 5 | “Evening is the weakest overall delivery band, with only 54.23% of 2,757 orders meeting the SLA.” | `outputs/part_b_band_table.csv`: Evening, 2,757 orders, 54.2256% on time; lowest band. | Supported |
| 6 | “Shorter radius 0.5 km: 9,028.50 min; evening capacity: 7,017.75; produce picking: 2,960.51.” | `outputs/part_c_results.txt`: 9,028.5037; 7,017.7456; 2,960.5123 minutes respectively. | Supported (rounded) |
| 7 | “Andheri has a mean residual of +0.9345 minutes.” | `outputs/part_c_results.txt` and `outputs/part_c_residual_by_cluster.csv`: Andheri mean residual +0.9345. | Supported |
| 8 | “The Thane versus Powai comparison reported p = 0.2697. ... fail to reject the null hypothesis.” | `outputs/part_b_results.txt`: one-tailed p = 0.2697; fail to reject at α = 0.05. | Supported |
| 9 | “The model explains approximately 67.9% of the variation in delivery time in this synthetic sample.” | `outputs/part_c_results.txt`: final model R² = 0.6790; full model R² = 0.6792. | Supported, with the final-model qualifier |

## Defects found across the two replies

1. **Incorrect figures / unrelated dataset in baseline:** The baseline states “1,701 valid fulfilled orders,” “60.44% delivered within 10 minutes,” and names dark stores “S007” and “S014.” Those are not the committed project dataset, its cluster labels, or its results. The project uses 8,734 cleaned orders and cluster/time cells such as Andheri–Evening and Koramangala–Evening. These baseline figures are unsupported by this project and must not be presented as its findings.
2. **Unsupported external operational fact in baseline:** The baseline states that Blinkit removed its public 10-minute delivery claim in January 2026 following government intervention. This claim is outside the supplied project outputs and agent grounding pack; it was not independently verified for this experiment. It should not be used as project evidence.
3. **Unsupported operational assumptions in baseline:** The baseline prescribes a 7:30 PM rider repositioning start, 15-minute monitoring, and targets of below 60% breaches in two weeks and below 50% at the named stores in 30 days. These specifics do not come from the project outputs. They are proposed assumptions, not evidence-derived findings.
4. **Guided run's operational pilot details are proposals, not measured facts:** The 0.5 km radius treatment, randomised store-shift assignment, α = 0.05 decision rule, and named accountable owner are proposed experiment-design choices. The guided answer correctly labels the intervention as a proposed pilot; the dataset does not establish its causal effect, sample size, or duration.
5. **No material numeric contradiction observed in the guided answer:** The numerical claims checked above match the committed outputs after rounding. This is a check against the project files, not independent validation of the synthetic data-generation process.

## Baseline versus guided comparison — exactly three sentences

The baseline relied on a separate 1,701-order case study and named stores S007 and S014, so it did not answer from this project's 8,734 cleaned synthetic orders. The agent specification and grounding pack anchored the guided reply to the actual project outputs, including Andheri evening at 8.26%, Koramangala evening at 30.58%, and the three modelled fix estimates. Grounding improved factual consistency but cannot prove causality, guarantee operational savings, validate real Blinkit performance, or replace human review and a controlled pilot.

## Reviewer sign-off

- [x] Checked the guided reply's key figures against the named committed output files.
- [x] Distinguished unsupported claims from claims contradicted by the project evidence.
- [x] Preserved the two user-supplied replies in the run records rather than inventing alternate outputs.
- [x] Marked proposed operational targets and experiment details as proposals, not measured findings.
- [ ] Student has personally reviewed the code, outputs and experiment records before submission.

Local reproducibility verification — 21 December 2026
I independently downloaded the GitHub repository, extracted the project files and executed the project locally using Python 3.12.7.
. Environment setup

Python version: 3.12.7
Dependencies installed successfully using py -m pip install -r requirements.txt.

2. Dataset generation and fingerprint verification
Executed py generate_data.py successfully.

| Verification check | Expected | Actual | Result |
|---|---:|---:|---|
| orders_raw.csv rows | 9,060 | 9,060 | Match |
| Sum of items | 37,016 | 37,016 | Match |
| Sum of store_id | 59,229 | 59,229 | Match |

All three fingerprint values matched the expected values documented in the project README.

3. Analysis script execution

| Script | Result |
|---|---|
| `py code/part_a.py` | Successfully executed. Results written to `outputs/part_a_results.txt`. |
| `py code/part_b.py` | Successfully executed. Results and four tables written to `outputs/`. |
| `py code/part_c.py` | Successfully executed. Regression, residual and results files written to `outputs/`. |

4. Verification conclusion

I independently reproduced the expected dataset fingerprint and successfully executed the data generator and all three analysis scripts in a local Python 3.12.7 environment.
This confirms local execution and fingerprint consistency. It does not independently establish the correctness of every analytical assumption or the real-world validity of the synthetic findings.
