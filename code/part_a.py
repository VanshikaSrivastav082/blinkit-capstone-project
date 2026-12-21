import sys
sys.path.insert(0, ".")
import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def standardise_cluster(value):
    key = str(value).strip().lower()
    mapping = {
        "andheri": "Andheri", "andheri w": "Andheri",
        "powai": "Powai", "thane": "Thane",
        "koramangala": "Koramangala", "kormangala": "Koramangala",
        "whitefield": "Whitefield", "white field": "Whitefield",
        "hsr": "HSR Layout", "hsr layout": "HSR Layout"
    }
    return mapping[key]


def standardise_category(value):
    return str(value).strip().lower().replace(" and ", " & ").title()


def assign_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    if 19 <= hour <= 22:
        return "Evening"
    raise ValueError(f"Unexpected order hour: {hour}")


def build_clean_table():
    raw = load_csv("data/orders_raw.csv")
    raw_rows = len(raw)
    fingerprint = [
        f"orders_raw.csv rows = {raw_rows}",
        f"sum of items = {int(raw['items'].sum())}",
        f"sum of store_id = {int(raw['store_id'].sum())}"
    ]
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint) + "\n")

    deduped = drop_exact_duplicates(raw)
    rows_after_dedupe = len(deduped)
    duplicate_rows = raw_rows - rows_after_dedupe
    blank_delivery_min = int(deduped["delivery_min"].isna().sum())
    impossible_delivery = int((deduped["delivery_min"] > 90).sum())
    impossible_distance = int((deduped["distance_km"] > 10).sum())
    distinct_cluster_spellings_before = count_distinct(deduped["cluster"])
    distinct_category_spellings_before = count_distinct(deduped["category"])

    deduped["cluster"] = deduped["cluster"].map(standardise_cluster)
    deduped["category"] = deduped["category"].map(standardise_category)
    distinct_cluster_after = count_distinct(deduped["cluster"])
    distinct_category_after = count_distinct(deduped["category"])

    median_valid_delivery = deduped.loc[deduped["delivery_min"] <= 90, "delivery_min"].median()
    median_valid_distance = deduped.loc[deduped["distance_km"] <= 10, "distance_km"].median()
    deduped.loc[deduped["delivery_min"] > 90, "delivery_min"] = median_valid_delivery
    deduped.loc[deduped["distance_km"] > 10, "distance_km"] = median_valid_distance

    clean = deduped.dropna(subset=["delivery_min"]).copy()
    clean["order_date"] = pd.to_datetime(clean["order_ts"]).dt.normalize()
    clean["order_hour"] = clean["order_ts"].map(lambda ts: int(ts[11:13]))
    clean["band"] = clean["order_hour"].map(assign_band)
    clean["on_time"] = (clean["delivery_min"] <= 10).astype(int)
    clean["on_time_strict"] = (clean["delivery_min"] < 10).astype(int)
    clean["fruits_veg"] = (clean["category"] == "Fruits & Vegetables").astype(int)
    clean["evening_peak"] = (clean["band"] == "Evening").astype(int)

    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": len(clean),
        "distinct_order_dates": count_distinct(clean["order_date"]),
        "orders_mumbai": int((clean["city"] == "Mumbai").sum()),
        "orders_bengaluru": int((clean["city"] == "Bengaluru").sum()),
        "on_time_pct": clean["on_time"].mean() * 100,
        "on_time_pct_strict": clean["on_time_strict"].mean() * 100,
        "mean_delivery_min": clean["delivery_min"].mean(),
        "median_delivery_min": clean["delivery_min"].median(),
        "fruits_veg_orders": int(clean["fruits_veg"].sum()),
        "evening_peak_orders": int(clean["evening_peak"].sum())
    }
    return clean, results


if __name__ == "__main__":
    clean, results = build_clean_table()
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    print("Part A completed. Results written to outputs/part_a_results.txt")
    print(open("outputs/fingerprint.txt").read(), end="")
