# Part B — Findings: where the 10-minute promise breaks

## (a) Three bottleneck cells
The three lowest on-time cells, among cells with at least 150 orders, are **Andheri | Evening** at **8.2627%**, **Koramangala | Evening** at **30.5785%**, and **Whitefield | Lunch** at **51.4986%**. The fourth-lowest cell is **Powai | Evening** at **70.1717%**, which is **18.6731 percentage points** above the third bottleneck cell (70.1717 − 51.4986).

## (b) Lowest-level summaries
The lowest-performing band is **Evening** at **54.2256%**; the lowest-performing category is **Fruits & Vegetables** at **62.8239%**; and the lowest-performing cluster is **Andheri** at **64.9351%**. A cluster-level average can hide a time-specific failure because it averages the cluster's stronger and weaker bands together; the cluster-by-band cell table exposes the combined pattern.

## (c) SLA boundary
Part A reports `on_time_pct` of **77.9025%** using `delivery_min <= 10`, while `on_time_pct_strict` is **65.0905%** using `delivery_min < 10`. The difference shows why the business definition must explicitly say whether an order delivered in exactly ten minutes qualifies; this project defines "within 10 minutes" inclusively as `<= 10`.

## (d) Test 1 — bottleneck cells versus all other orders
- **H0:** the mean delivery time for orders outside the three bottleneck cells is greater than or equal to the mean for orders in those cells (mean(a) ≥ mean(b)).
- **H1:** the mean delivery time outside the three bottleneck cells is lower than the mean within them (mean(a) < mean(b)).
- **Alpha:** 0.05.
- The sample means are **8.1374 minutes** outside the bottlenecks and **12.0907 minutes** inside them; the one-tailed Welch p-value is **0.0000**. At alpha 0.05, we **reject H0**.
- A Type I error would mean concluding that bottleneck orders take longer on average when, in truth, they do not.
- The p-value overstates the evidence because the three cells were selected precisely because they had the lowest on-time rates; the comparison is therefore selected after looking at the data rather than being a pre-specified, fair test.

## (e) Test 2 — Thane versus Powai
- **H0:** the mean delivery time for Thane is greater than or equal to the mean for Powai (mean(a) ≥ mean(b)).
- **H1:** the mean delivery time for Thane is lower than the mean for Powai (mean(a) < mean(b)).
- **Alpha:** 0.05.
- The sample means are **8.2602 minutes** for Thane and **8.3104 minutes** for Powai; the one-tailed Welch p-value is **0.2697**. At alpha 0.05, we **fail to reject H0**.
- Failing to reject H0 is not proof that Thane and Powai are equal; it means the sample does not provide sufficient evidence for the directional alternative at this threshold. A Type II error would mean failing to detect that Thane is genuinely faster than Powai when it really is.

## (f) Interpretation limit
A cell-level pattern shows **where** the promise breaks, not **why** it breaks: this is an observational comparison and establishes correlation, not causation. A possible lurking variable is order-level rider availability, which may vary by cluster and hour and affect delivery time independently of the cell label.
