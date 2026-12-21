import sys
sys.path.insert(0, ".")
import os
import pandas as pd
from helpers import fmt, ols_report
from part_a import build_clean_table
from part_b import run_part_b


def run_part_c():
    df, a_results = build_clean_table()
    _, b_results, _, _, _, _ = run_part_b()

    predictors = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
    corr = df[predictors].corr()
    corr_riders_evening_peak = corr.loc["riders_per_open_order", "evening_peak"]
    corr_items_distance = corr.loc["items", "distance_km"]

    full_table, full_r2, full_n = ols_report(df[predictors], df["delivery_min"])

    final_predictors = ["items", "distance_km", "evening_peak", "fruits_veg"]
    final_table, model_r2, model_n = ols_report(df[final_predictors], df["delivery_min"])
    final_table.to_csv("outputs/part_c_regression.csv", index_label="term",
                       float_format="%.4f")

    coef = final_table["coef"].to_dict()
    p_values = final_table["p_value"].to_dict()

    fixes = {
        "evening_peak_capacity": coef["evening_peak"] * a_results["evening_peak_orders"],
        "fruits_veg_picking": coef["fruits_veg"] * a_results["fruits_veg_orders"],
        "shorter_radius_0_5km": coef["distance_km"] * 0.5 * model_n
    }
    ranked = sorted(fixes.items(), key=lambda item: item[1], reverse=True)

    def predict(row):
        return (coef["intercept"] + coef["items"] * row["items"]
                + coef["distance_km"] * row["distance_km"]
                + coef["evening_peak"] * row["evening_peak"]
                + coef["fruits_veg"] * row["fruits_veg"])

    df["prediction"] = df.apply(predict, axis=1)
    df["residual"] = df["delivery_min"] - df["prediction"]
    residual = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    residual_table = residual.reset_index()
    residual_table.columns = ["cluster", "residual"]
    residual_table.to_csv("outputs/part_c_residual_by_cluster.csv", index=False,
                          float_format="%.4f")

    flagged = sorted([cluster for cluster, value in residual.items() if value > 0.5])
    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,
        "full_model_r2": full_r2,
        "full_model_coef_evening_peak": full_table.loc["evening_peak", "coef"],
        "full_model_coef_riders": full_table.loc["riders_per_open_order", "coef"],
        "model_n": model_n,
        "model_r2": model_r2,
        "coef_intercept": coef["intercept"],
        "p_intercept": p_values["intercept"],
        "coef_items": coef["items"],
        "p_items": p_values["items"],
        "coef_distance_km": coef["distance_km"],
        "p_distance_km": p_values["distance_km"],
        "coef_evening_peak": coef["evening_peak"],
        "p_evening_peak": p_values["evening_peak"],
        "coef_fruits_veg": coef["fruits_veg"],
        "p_fruits_veg": p_values["fruits_veg"],
        "fix_rank_1": ranked[0][0],
        "fix_rank_1_minutes_saved": ranked[0][1],
        "fix_rank_2": ranked[1][0],
        "fix_rank_2_minutes_saved": ranked[1][1],
        "fix_rank_3": ranked[2][0],
        "fix_rank_3_minutes_saved": ranked[2][1],
        "clusters_flagged_residual_gt_0_5": "; ".join(flagged) if flagged else "none",
        "top_residual_cluster": residual.index[0],
        "top_residual_cluster_mean": residual.iloc[0]
    }

    os.makedirs("outputs", exist_ok=True)
    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    return df, results, final_table, residual_table, fixes


if __name__ == "__main__":
    run_part_c()
    print("Part C completed. Regression, residual and results files written to outputs/.")
