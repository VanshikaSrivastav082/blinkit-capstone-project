# D.2 Guided run — fresh chat supplied with the agent specification and grounding pack

## First message sent

The user reports that the complete contents of `agent/agent_spec.md` and `agent/grounding_pack.md` were supplied to a new chat before the question. The two source files are included in this repository. The exact message transcript/paste sequence was not separately retained.

## Second message sent

Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Verbatim assistant reply

Entire Answer:

# Blinkit: Where is the 10-minute promise breaking, and what should operations fix first?

Synthetic dataset – not actual Blinkit performance

## 1. Executive answer

- **Andheri evening (Mumbai)** is the most severe bottleneck: only **8.26%** of 472 orders met the 10-minute SLA.
- **Koramangala evening (Bengaluru)** is the second-worst cell: **30.58%** of 484 orders were on time.
- **Whitefield lunch (Bengaluru)** is the third-worst cell: **51.50%** of 367 orders were on time.
- Evening is the weakest overall delivery band, with only **54.23%** of 2,757 orders meeting the SLA.
- The three modelled opportunities, in descending order, are shorter delivery radius, additional evening capacity and improved produce picking.

**Management takeaway:** Prioritise the evening bottlenecks, particularly Andheri, while testing service-radius changes and capacity improvements through controlled experiments.

## 2. Where is the SLA breaking?

The project defines an on-time delivery as a delivery completed in 10 minutes or less.

| Priority | Location | Time band | Orders | On-time rate |
|---|---|---|---:|---:|
| 1 | Andheri, Mumbai | Evening | 472 | **8.26%** |
| 2 | Koramangala, Bengaluru | Evening | 484 | **30.58%** |
| 3 | Whitefield, Bengaluru | Lunch | 367 | **51.50%** |

All three cells satisfy the project's minimum 150-order threshold.

### Additional operational signals

| Indicator | Orders | On-time rate |
|---|---:|---:|
| Evening band | 2,757 | 54.23% |
| Fruits & Vegetables | 1,891 | 62.82% |

The problem is not evenly distributed across locations and time bands. The weakest performance is concentrated in specific cluster-and-time combinations.

## 3. Which three fixes should operations make first?

The following is the project's numerical ranking based on modelled minutes saved. These are estimated opportunities, not guaranteed operational savings.

**1. Shorten delivery radius by 0.5 km**

Rank 1

**9,028.50 min**

**Why prioritise it:** Test whether reducing the service radius improves delivery speed by limiting the distance orders need to travel.

**Proposed experiment:** Pilot a 0.5 km radius reduction in selected evening operating blocks, beginning with Andheri.

**2. Increase evening capacity**

Rank 2

**7,017.75 min**

**Why prioritise it:** Evening is the weakest overall time band, suggesting a need to investigate capacity constraints during peak demand.

**Proposed experiment:** Test additional evening operating capacity in selected shifts and compare delivery performance with control shifts.

**3. Improve produce picking**

Rank 3

**2,960.51 min**

**Why prioritise it:** Fruits & Vegetables has the weakest category-level on-time rate at 62.82%.

**Proposed experiment:** Test improvements to produce picking and order preparation, then measure their association with end-to-end delivery performance.

*Important:* Do not add these three estimates together. The interventions may overlap, and their estimated benefits are not established as independent.

### Practical pilot sequence

The numerical ranking and implementation sequence need not be identical.

| Sequence | Pilot | Reason |
|---|---|---|
| 1 | Andheri evening: shorter radius | Targets the most severe observed bottleneck. |
| 2 | Evening capacity | Addresses the weakest overall time band and can be tested in parallel where operationally feasible. |
| 3 | Produce picking | Targets a separate category-level weakness. |

This is a proposed implementation sequence based on targeting and testability, not a claim that the first intervention will necessarily deliver the largest realised improvement.

## 4. Statistical and modelling cautions

**A. Bottleneck comparison**

The Welch test comparing the shortlisted bottleneck cells against other orders reported:
- Mean delivery time: 12.0907 versus 8.1374 minutes.
- One-tailed p-value: 0.0000 (rounded to four decimal places).
- Decision: Reject the null hypothesis at α = 0.05.

However, the three worst cells were selected after examining their on-time rates. Therefore, this p-value is not an unbiased confirmatory test.

**B. Regression model**

| Model indicator | Result |
|---|---:|
| Full-model R² | 0.6792 |
| Final-model R² | 0.6790 |
| Observations | 8,734 |
| Riders proxy vs evening correlation | -0.9607 |

The model explains approximately 67.9% of the variation in delivery time in this synthetic sample.

One important warning: the full-model riders coefficient is counterintuitive. Riders per open order is strongly correlated with the evening indicator (-0.9607). This makes the independent interpretation of that coefficient difficult.

It is **not evidence that adding riders increases delivery time**.

**C. Residual analysis**

Andheri has a mean residual of +0.9345 minutes.

This means the model underpredicts delivery time in Andheri on average. It identifies an unexplained pattern, not a proven operational cause.

**D. SLA boundary**
- Inclusive definition (10 minutes or less): 77.90% on time.
- Strict definition (less than 10 minutes): 65.09% on time.

The inclusive definition remains the correct project KPI. The strict figure is only a boundary sensitivity check.

**E. Other statistical comparison**

The Thane versus Powai comparison reported p = 0.2697. At α = 0.05, we fail to reject the null hypothesis. This does not prove that the two locations perform equally.

## 5. Recommended next-step experiment

Recommended first pilot: Andheri evening

Rather than immediately changing operations across both cities, run a randomised controlled pilot.

| Element | Proposed design |
|---|---|
| Location | Andheri, Mumbai |
| Time | Evening operating band |
| Treatment | 0.5 km shorter delivery radius |
| Control | Existing delivery radius |
| Primary metric | Percentage of orders delivered within 10 minutes |
| Assignment | Randomised comparable store-shift blocks |
| Significance level | α = 0.05 |
| Accountable owner | Regional Operations Director, supported by City Operations and Analytics |

**Hypotheses**
- **H0 (Null):** The shorter delivery radius does not improve the proportion of orders delivered within 10 minutes.
- **H1 (Alternative):** The shorter delivery radius improves the proportion of orders delivered within 10 minutes.

**Decision rule:** Scale only if the treatment demonstrates a statistically significant improvement at α = 0.05, without unacceptable deterioration in coverage, order volume or customer experience.

The pilot should also account for spillovers between treatment and control shifts. Sample size and pilot duration should be determined before launch; the supplied evidence does not establish either.

## 6. Final recommendation to management

My recommendation would be to focus on three operational priorities:
1. **Fix the geography:** Test a shorter delivery radius, starting with Andheri evening.
2. **Fix peak capacity:** Investigate and test additional evening capacity, particularly in the two weakest evening cells.
3. **Fix preparation efficiency:** Run a separate produce-picking experiment.

The immediate priority is not to roll out all three interventions simultaneously. It is to validate the largest modelled opportunity through a controlled pilot, establish measurable improvement, and then expand based on evidence.

**One important qualification:** These findings are based on 8,734 cleaned orders across 28 generated dates. They are useful for demonstrating an analytical decision-making framework, but actual operational decisions require validation against Blinkit's real, approved and de-identified operational data.

*Source: Supplied Blinkit capstone grounding pack and committed project-result figures. No live Blinkit operational systems were accessed.*

## Run record

- Assistant and plan: ChatGPT; plan not independently recorded.
- Date: 21 December 2026 (date of response supplied in this project conversation).
- Confirmation: User reports that the new chat received the agent specification and grounding pack before the exact question. The full prompt transcript was not separately retained; the source files are preserved in this repository.
