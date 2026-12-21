# Part C — Explain and Decide

## (a) Three fixes, in operational priority order

**1. Add evening-peak rider capacity in the worst-performing evening clusters.** The final model estimates **7017.7456 minutes** saved over the four weeks for `evening_peak_capacity` (the second-largest modelled opportunity). This directly targets the two weakest cluster-time cells from Part B: **Andheri | Evening (8.2627% on time)** and **Koramangala | Evening (30.5785% on time)**. I recommend making this the first operational pilot because it is a targeted staffing intervention at the most acute failure points, rather than immediately changing the store network or customer radius.

**2. Reduce average delivery distance by 0.5 km where operationally feasible.** The model ranks `shorter_radius_0_5km` first, at **9028.5037 estimated minutes saved**. It is the largest modelled opportunity because distance affects every order, and the final model's distance coefficient is **2.0674 minutes per km**. It should be the second priority for a feasibility study of micro-zones, store allocation and inventory placement. Its model rank is higher than its recommended implementation priority because changing service radius or store allocation is likely to be a broader structural change than adding capacity to specific evening shifts.

**3. Improve fruits-and-vegetables picking.** The model estimates **2960.5123 minutes** saved for `fruits_veg_picking`, the third-ranked opportunity. The category's on-time rate is **62.8239%**, the lowest category-level result in Part B, so standardised produce picking, pre-sorting and better slotting are sensible targeted tests.

The pure minutes-saved ranking is: **1) shorter radius (9028.5037), 2) evening-peak capacity (7017.7456), 3) fruits-and-vegetables picking (2960.5123)**. The recommended implementation order deliberately moves evening capacity ahead of radius reduction because the worst observed failures are concentrated in evening cluster cells and a staffing pilot is more targeted and reversible. These are model-based estimates, not guaranteed realised savings; the fixes may overlap and their estimated minutes must not be added as if independent.

## (b) Full model versus final model

The full five-predictor model has **R² = 0.6792**. Riders per open order has a correlation of **-0.9607** with `evening_peak`, an extremely strong negative relationship. In the full model, the `evening_peak` coefficient is **2.7852**, while the `riders_per_open_order` coefficient is **0.2662**. The positive riders coefficient is counterintuitive if interpreted as a causal effect of adding riders; it is a warning that the ratio is entangled with peak demand and duplicates information already represented by the peak indicator. It is not a clean, independently assigned operational lever.

The final model therefore drops `riders_per_open_order` and retains `items`, `distance_km`, `evening_peak` and `fruits_veg`. It uses **8734** clean orders and has **R² = 0.6790**, very close to the full model's fit. Its coefficients are **0.3472** minutes per item, **2.0674** minutes per km, **2.5454** minutes for an evening-peak order and **1.5656** minutes for a fruits-and-vegetables order, holding the other included predictors constant. The p-values print as `0.0000` at four decimal places; this is rounded output, not a literal probability of zero.

## (c) What the model misses

**Andheri** is the only cluster with a mean residual above +0.5 minutes: its mean residual is **0.9345 minutes**. A positive residual means actual delivery time is higher than the model predicts on average for that cluster. The model's four predictors therefore do not capture all of Andheri's delay. A plausible missing variable is the cluster-specific evening dispatch or rider-queue congestion, which should be measured directly before assigning a causal explanation.

## (d) Randomised A/B test for the first fix

Run a four-week pilot across eligible Andheri and Koramangala evening store-shifts. Randomise store-evening shifts (within each cluster and weekday strata) to either **control** (current rider allocation) or **test** (predefined additional rider capacity during the evening peak). Keep the assignment fixed for each shift and analyse orders by the shift they were assigned to.

- **Primary metric:** on-time delivery rate, defined consistently as the share of orders with `delivery_min <= 10`.
- **H0:** the test group's on-time delivery rate is less than or equal to the control group's rate.
- **H1:** the test group's on-time delivery rate is greater than the control group's rate.
- **Alpha:** 0.05.
- **Decision rule:** reject H0 only if the one-sided test p-value is below 0.05; also report the absolute percentage-point difference and confidence interval.

A caveat is that the observational regression shows association, not causation: unmeasured demand surges, dispatch practices or rider cross-over between shifts could influence both capacity and delivery time. Randomisation and careful control of rider spillover are needed to estimate the intervention's causal effect.
