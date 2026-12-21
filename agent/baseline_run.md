# D.2 Baseline run — fresh chat without project context

## Exact message sent

Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Verbatim assistant reply

Entire response:

# Blinkit: Where is the 10-minute delivery SLA breaking?

**Bottom line:** The biggest operational failure is **Mumbai's evening peak (8 PM–10 PM)**, followed by two underperforming dark stores: **S007 in Mumbai and S014 in Bengaluru**.

A published [Blinkit SLA diagnostic case study](https://github.com/Sh-2402/IIT_Capstone-Project_Team-Null-Pointers/blob/main/REPORT.md) analyzed 1,701 valid fulfilled orders across both cities. It found:

- **60.44%** delivered within 10 minutes.
- **39.56%** breached the 10-minute threshold.
- **9.68 minutes** average delivery time.
- **9.25 minutes** median delivery time, leaving little room for operational delays. [github.com]

*Important context:* This is an independent capstone analysis, not verified internal Blinkit performance data. Blinkit also removed its public 10-minute delivery claim in January 2026 following government intervention over rider safety. The 10-minute threshold remains useful as a historical operational benchmark. [economictimes.com]

## 1. Where is performance breaking?

### A. Mumbai's evening peak is the biggest problem

Between **8 PM and 10 PM**:

| City | Orders | Late deliveries | Breach rate |
|---|---:|---:|---:|
| Mumbai | 163 | 143 | **87.73%** |
| Bengaluru | 133 | 51 | 38.35% |

Mumbai's evening breach rate is approximately **49 percentage points higher** than Bengaluru's. [github.com]

**Operational interpretation:** Mumbai likely has a peak-hour capacity mismatch involving rider availability, order processing, or dispatch. The data identifies the failure window but does not establish which process causes it.

### B. Two dark stores need immediate intervention

| Priority | Dark store | City | Orders | Breach rate |
|---|---|---|---:|---:|
| 1 | S007 | Mumbai | 72 | **88.89%** |
| 2 | S014 | Bengaluru | 81 | **77.78%** |
| 3 | S017 | Bengaluru | 90 | 47.78% |
| 4 | S003 | Mumbai | 101 | 46.53% |
| 5 | S009 | Mumbai | 78 | 46.15% |

S007 and S014 are the clearest store-level priorities. [github.com]

Potential bottlenecks include slow picking and packing, delayed rider assignment, insufficient peak-hour staffing and inefficient dispatch coordination. These are hypotheses requiring operational validation.

## 2. The three fixes operations should make first

### Fix 1: Reallocate riders before Mumbai's evening surge

**Priority: Immediate**
- Begin repositioning available riders at **7:30 PM**.
- Concentrate additional capacity around Mumbai's highest-risk dark stores.
- Monitor rider assignment delays every 15 minutes.
- Rebalance riders between nearby stores based on live order demand.

**Suggested pilot target:** Reduce Mumbai's 8 PM–10 PM breach rate from 87.73% to below 60% within two weeks. This is an improvement target, not a forecast.

### Fix 2: Audit and stabilize S007 and S014

**Priority: Within 72 hours**

Conduct a time-and-motion audit covering order receipt to picking start, picking and packing duration, rider assignment and pickup waiting time, and travel and customer handoff time.

Introduce faster SKU placement, dedicated peak-hour packing capacity, and revised staffing where measurements justify them.

**Suggested pilot target:** Reduce each store's breach rate below 50% within 30 days.

### Fix 3: Introduce predictive dispatch and dynamic ETAs

**Priority: Start within seven days**

Use the case study's logistic regression approach to flag orders at risk of breaching 10 minutes. Inputs should include order time, dark store ID, current order backlog, rider availability, delivery distance and historical processing times.

For high-risk orders, automatically prioritize picking, arrange rider availability earlier, or display a realistic customer ETA.

**Suggested pilot target:** Improve on-time performance by 10 percentage points over 30 days without increasing unsafe rider pressure.

## 3. Recommended execution sequence

| Timeline | Action | Success measure |
|---|---|---|
| Days 1–3 | Rebalance Mumbai evening riders | Reduced peak-hour breaches |
| Days 1–7 | Audit S007 and S014 | Identified processing bottlenecks |
| Days 7–14 | Implement store-level corrections | Lower picking and dispatch times |
| Days 7–30 | Pilot predictive dispatch | Higher on-time rate and accurate ETAs |

Track breach rate, P90 delivery time, rider assignment time, picking time, and rider safety incidents daily.

## Final recommendation

Don't expand dark-store capacity indiscriminately or pressure riders to travel faster.

1. **Fix Mumbai's 8 PM–10 PM capacity imbalance.**
2. **Repair operational performance at S007 and S014.**
3. **Use predictive dispatch to prevent delays before they occur.**

These interventions directly address the most concentrated failures identified in the case study while preserving rider safety.

**The operating principle:** Make the fulfillment network faster, not the riders.

## Run record

- Assistant and plan: ChatGPT; plan not independently recorded.
- Date: 21 December 2026 (date of response supplied in this project conversation).
- Confirmation: User supplied the complete reply as the baseline run, which explicitly cited an external 1,701-order case study rather than the project's supplied data. The original chat's full setup cannot be independently audited from this repository.
