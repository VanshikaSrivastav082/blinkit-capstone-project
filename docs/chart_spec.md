# Chart specification — Blinkit 10-minute delivery promise

All values below come from the committed synthetic-data outputs. These are specifications and value tables, not chart images.

## Chart 1 — On-time rate by cluster and time-band cell

- **Question:** Which cluster-and-time combinations have the weakest 10-minute performance?
- **Chart and rule:** Horizontal ranked bar chart; comparison is the purpose. Sort from lowest to highest on-time rate.
- **Axes:** Y = cluster | time band (category); X = on-time delivery rate (% of orders with `delivery_min <= 10`).
- **Baseline:** Zero. A percentage bar chart should start at zero; truncating the axis would exaggerate differences. The lie factor should be 1 (no visual exaggeration).
- **Colour:** Use one colour-blind-friendly sequential palette (e.g., blue) with increasing saturation for lower performance; do not use a rainbow. Label the three weakest cells.
- **Values (`outputs/part_b_cell_table.csv`):**

| Cell | Orders | On-time rate (%) |
|---|---:|---:|
| Andheri \| Evening | 472 | 8.2627 |
| Koramangala \| Evening | 484 | 30.5785 |
| Whitefield \| Lunch | 367 | 51.4986 |
| Powai \| Evening | 466 | 70.1717 |
| HSR Layout \| Evening | 458 | 72.0524 |
| Thane \| Evening | 452 | 73.0088 |

## Chart 2 — On-time rate by time band

- **Question:** Is the SLA problem concentrated in a particular part of the day?
- **Chart and rule:** Horizontal bar chart; comparison across discrete time bands.
- **Axes:** Y = time band; X = on-time delivery rate (%).
- **Baseline:** Zero, so the bar lengths encode the full percentage values honestly; do not truncate the axis.
- **Colour:** Use a colour-blind-friendly single-hue sequential palette, with saturation increasing as the on-time rate falls. No rainbow; keep the same meaning across the dashboard.
- **Values (`outputs/part_b_band_table.csv`):**

| Band | Orders | On-time rate (%) |
|---|---:|---:|
| Evening | 2,757 | 54.2256 |
| Lunch | 2,272 | 84.6391 |
| Morning | 1,914 | 91.2226 |
| Afternoon | 1,791 | 91.5690 |

## Chart 3 — Mean model residual by cluster

- **Question:** Where does the final regression systematically underpredict or overpredict delivery time?
- **Chart and rule:** Diverging horizontal bar chart; comparison around a meaningful zero reference.
- **Axes:** Y = cluster; X = mean residual (actual minus predicted delivery time, minutes).
- **Baseline:** Zero is the correct reference because zero means no average prediction error. Keep zero visible and use a symmetric axis around zero so positive and negative deviations are not visually distorted; lie factor 1.
- **Colour:** Use a colour-blind-friendly diverging palette (e.g., blue for negative and orange for positive residuals), with saturation increasing with absolute magnitude. Do not use rainbow colours.
- **Values (`outputs/part_c_residual_by_cluster.csv`):**

| Cluster | Mean residual (minutes) |
|---|---:|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

## Dashboard layout and interaction

Use a tiled dashboard: Chart 1 occupies the top row as the primary diagnostic; Charts 2 and 3 sit side by side below it. The cluster-and-band chart acts as the filter for the other two: selecting a cluster filters the band summary where cluster-level detail is available and highlights that cluster in the residual chart. Give the reader a single cluster selector (all clusters by default) and a reset control; avoid floating charts and avoid implying that selecting a cell changes the underlying model.
