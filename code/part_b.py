import sys
sys.path.insert(0, ".")
import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import build_clean_table


def make_summary(df, key):
    grouped = df.groupby(key)
    table = pd.DataFrame({
        "orders": grouped["on_time"].count(),
        "on_time_pct": grouped["on_time"].mean() * 100,
        "mean_delivery_min": grouped["delivery_min"].mean()
    })
    return table.sort_values(by="on_time_pct", ascending=True)


def run_part_b():
    df, _ = build_clean_table()
    os.makedirs("outputs", exist_ok=True)

    df["cell"] = df["cluster"] + " | " + df["band"]
    cell_table = make_summary(df, "cell")
    cell_table = cell_table[cell_table["orders"] >= 150]
    band_table = make_summary(df, "band")
    category_table = make_summary(df, "category")
    cluster_table = make_summary(df, "cluster")

    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band_table.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category_table.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster_table.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    top = cell_table.head(4)
    bottlenecks = list(top.index[:3])
    rest = df[~df["cell"].isin(bottlenecks)]["delivery_min"]
    selected = df[df["cell"].isin(bottlenecks)]["delivery_min"]
    test1 = welch_test(rest, selected)

    thane = df[df["cluster"] == "Thane"]["delivery_min"]
    powai = df[df["cluster"] == "Powai"]["delivery_min"]
    test2 = welch_test(thane, powai)

    lowest_band = band_table.index[0]
    lowest_category = category_table.index[0]
    lowest_cluster = cluster_table.index[0]

    results = {
        "cells_with_150_or_more": len(cell_table),
        "bottleneck_1": top.index[0],
        "bottleneck_1_on_time_pct": top.iloc[0]["on_time_pct"],
        "bottleneck_2": top.index[1],
        "bottleneck_2_on_time_pct": top.iloc[1]["on_time_pct"],
        "bottleneck_3": top.index[2],
        "bottleneck_3_on_time_pct": top.iloc[2]["on_time_pct"],
        "fourth_lowest_cell": top.index[3],
        "fourth_lowest_on_time_pct": top.iloc[3]["on_time_pct"],
        "lowest_band": lowest_band,
        "lowest_band_on_time_pct": band_table.loc[lowest_band, "on_time_pct"],
        "lowest_category": lowest_category,
        "lowest_category_on_time_pct": category_table.loc[lowest_category, "on_time_pct"],
        "lowest_cluster": lowest_cluster,
        "lowest_cluster_on_time_pct": cluster_table.loc[lowest_cluster, "on_time_pct"],
        "bottleneck_orders": int(df["cell"].isin(bottlenecks).sum()),
        "test1_mean_a": test1[0],
        "test1_mean_b": test1[1],
        "test1_t": test1[2],
        "test1_df": test1[3],
        "test1_p_one_tail": test1[4],
        "test1_reject_h0": test1[4] < 0.05,
        "test2_mean_a": test2[0],
        "test2_mean_b": test2[1],
        "test2_t": test2[2],
        "test2_df": test2[3],
        "test2_p_one_tail": test2[4],
        "test2_reject_h0": test2[4] < 0.05
    }

    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    return df, results, cell_table, band_table, category_table, cluster_table


if __name__ == "__main__":
    run_part_b()
    print("Part B completed. Results and four tables written to outputs/.")
