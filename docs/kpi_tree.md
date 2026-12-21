# KPI tree — on-time delivery rate

## North Star
- **On-time delivery rate:** `77.9025%` = mean(`on_time`) × 100, where `on_time = 1` when `delivery_min <= 10`, otherwise 0.
- **Owner:** Regional Operations Director.

## Influencing metrics
- **Evening-peak order share:** `2757 / 8734 = 0.3157` = `evening_peak_orders / rows_clean`. A higher share can reduce the North Star when evening capacity is insufficient; **owner:** City Operations Manager.
- **Fruits-and-vegetables order share:** `1891 / 8734 = 0.2165` = `fruits_veg_orders / rows_clean`. A higher share can reduce the North Star if this category requires longer picking; **owner:** Dark Store Operations Manager.
- **Mean delivery time:** `8.7362 minutes` = mean(`delivery_min`). Longer delivery times generally reduce the share completed within ten minutes; **owner:** Last-Mile Operations Manager.
- **Average daily order volume:** `8734 / 28 = 311.9286 orders/day` = `rows_clean / distinct_order_dates`. Higher volume can strain picking and rider capacity if resources do not scale; **owner:** Workforce Planning Manager.

## Guardrails
- **Strict on-time rate:** `65.0905%` = mean(`on_time_strict`) × 100. Pushing the inclusive SLA rate could conceal orders that take exactly ten minutes, so this stricter measure must not deteriorate; **owner:** Quality Assurance Lead.
- **Median delivery time:** `9.0000 minutes` = median(`delivery_min`). A campaign that improves the average or a selected segment could still worsen the typical order, so the median must be monitored; **owner:** Last-Mile Operations Manager.
- **Blank delivery-time share:** `266 / 9000 = 0.0296` = `blank_delivery_min / rows_after_dedupe`. Faster reported performance could be manufactured by failing to record slow orders, so missingness must not increase; **owner:** Operations Data Quality Lead.

## What this tree describes
This is a **descriptive** tree: it describes what happened in the four-week sample. Part C adds a predictive model of delivery time and uses model coefficients to estimate the potential minutes saved by candidate fixes.
