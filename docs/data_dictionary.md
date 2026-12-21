# Data dictionary

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| orders_raw.csv | order_id | Unique order identifier | Integer ID | Order Data Engineering | Duplicate exact rows: 60 rows were removed; repeated IDs must be checked so an order is not counted twice. |
| orders_raw.csv | store_id | Dark store that served the order | Integer store ID, 1–12 | Store Operations | Store IDs may be mapped to the wrong cluster or city if the store master is stale. |
| orders_raw.csv | cluster | Dark-store cluster | Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout | City Operations | Inconsistent raw spellings: 17 distinct spellings before standardisation; case, spaces and misspellings can split one cluster. |
| orders_raw.csv | city | City of the order | Mumbai or Bengaluru | City Operations | Incorrect city assignment would distort city comparisons and regional ownership. |
| orders_raw.csv | category | Product category | Dairy & Bread; Fruits & Vegetables; Snacks & Beverages; Personal Care; Household | Category Operations | Inconsistent raw spellings: 10 distinct spellings before standardisation; case and wording variants can split a category. |
| orders_raw.csv | order_ts | Timestamp when the order was placed | YYYY-MM-DD HH:MM:SS | Order Platform Engineering | Incorrect timezone or timestamp parsing can place orders in the wrong hour or day band. |
| orders_raw.csv | items | Number of items in the order | Count of items | Dark Store Operations | Incorrect item counts can distort the estimated relationship between basket size and picking time. |
| orders_raw.csv | distance_km | Store-to-customer delivery distance | Kilometres | Last-Mile Operations | Impossible distances above 10 km: 42 rows; unit-entry errors can distort ride-time analysis. |
| orders_raw.csv | riders_per_open_order | Riders online per open order when placed | Ratio | Rider Operations | A snapshot may not represent rider availability throughout the order's fulfilment window. |
| orders_raw.csv | delivery_min | Minutes from order to delivery | Minutes | Last-Mile Operations / Data Quality | Blank values: 266; impossible values above 90 minutes: 23; missing or mistyped times can bias SLA reporting. |
