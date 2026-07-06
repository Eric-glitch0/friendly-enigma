import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # safe default for headless runs; comment out to use an interactive backend
import matplotlib.pyplot as plt

# -----------------------------------------------------------------
# 0. Settings - EDIT THESE to match your files
# -----------------------------------------------------------------
IR_FILE = "TZIR82FL.DTA"     # Individual Recode (birth histories)
PR_FILE = "TZPR82FL.DTA"     # Household Member Recode (population age structure)
OUTPUT_DIR = "output"        # charts will be saved here

os.makedirs(OUTPUT_DIR, exist_ok=True)


# -----------------------------------------------------------------
# 1. Reported births in the last 12 months (IR birth history)
# -----------------------------------------------------------------
def get_reported_births(ir_file):
    """Reshape the wide birth-history columns (b3_01..b3_20) to one row per
    birth and return (recent_births_df, all_births_long_df)."""
    ir = pd.read_stata(ir_file, convert_categoricals=False)

    b3_cols = [c for c in ir.columns if c.startswith("b3_")]
    keep_cols = ["caseid", "v005", "v008"] + b3_cols

    long = ir[keep_cols].melt(
        id_vars=["caseid", "v005", "v008"],
        value_vars=b3_cols,
        var_name="birth_order",
        value_name="b3",
    )
    long = long.dropna(subset=["b3"])
    long["weight"] = long["v005"] / 1_000_000
    long["months_since_birth"] = long["v008"] - long["b3"]

    recent = long[(long["months_since_birth"] >= 0) & (long["months_since_birth"] < 12)]
    return recent, long


# -----------------------------------------------------------------
# 2. Expected births from the population age structure (PR file)
# -----------------------------------------------------------------
def get_population_by_age(pr_file, max_age=4):
    """Return the PR dataframe restricted to the de facto population aged
    0..max_age, with sample weights attached."""
    pr = pd.read_stata(pr_file, convert_categoricals=False)
    pr["weight"] = pr["hv005"] / 1_000_000

    de_facto = pr[pr["hv103"] == 1]
    age_range = de_facto[(de_facto["hv105"] >= 0) & (de_facto["hv105"] <= max_age)]
    return age_range


# -----------------------------------------------------------------
# 3. Charts
# -----------------------------------------------------------------
def plot_monthly_births(long_births, output_path):
    monthly = long_births[(long_births["months_since_birth"] >= 0) & (long_births["months_since_birth"] < 24)]
    monthly_tab = monthly.groupby("months_since_birth")["weight"].sum().reindex(range(24), fill_value=0)

    colors = ["#f4b183" if m == 0 else "#a6c8ff" for m in monthly_tab.index]

    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.bar(monthly_tab.index, monthly_tab.values, color=colors, edgecolor="white", width=0.8)
    ax.axvline(11.5, color="#c00000", linestyle="--", linewidth=1)
    ax.text(11.7, monthly_tab.values.max() * 0.95, "12-month\nboundary", color="#c00000", fontsize=9)
    ax.set_xlabel("Months before the survey")
    ax.set_ylabel("Weighted number of live births")
    ax.set_title("Live Births by Month Preceding the Survey (0-23 Months)")
    ax.set_xticks(range(0, 24, 2))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def plot_age_structure(pop_age, output_path, max_age=4):
    age_tab = pop_age.groupby("hv105")["weight"].sum().reindex(range(max_age + 1), fill_value=0)

    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.bar(age_tab.index.astype(int), age_tab.values, color="#8faadc", edgecolor="white", width=0.6)
    ax.set_xlabel("Age (completed years)")
    ax.set_ylabel("Weighted de facto population")
    ax.set_title(f"De Facto Population by Single Year of Age, 0-{max_age} Years")
    ax.set_xticks(range(0, max_age + 1))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

    return age_tab


def plot_comparison(reported_weighted, expected_weighted, output_path):
    labels = ["Reported births\n(IR birth history)", "Expected births\n(PR age-0 population)"]
    values = [reported_weighted, expected_weighted]

    fig, ax = plt.subplots(figsize=(5, 4))
    bars = ax.bar(labels, values, color=["#a6c8ff", "#8faadc"], edgecolor="white", width=0.5)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v + max(values) * 0.01, f"{v:,.0f}", ha="center", fontsize=10)
    ax.set_ylabel("Weighted number of births")
    ax.set_title("Reported vs Expected Births, Last 12 Months")
    ax.set_ylim(0, max(values) * 1.15)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


# -----------------------------------------------------------------
# 4. Main analysis
# -----------------------------------------------------------------
def main():
    print("=== Question 2: Completeness of Birth Registration ===\n")

    # --- reported births ---
    recent_births, all_births_long = get_reported_births(IR_FILE)
    reported_unweighted = len(recent_births)
    reported_weighted = recent_births["weight"].sum()
    print(f"Reported births, last 12 months (unweighted n={reported_unweighted}): {reported_weighted:,.1f}")

    # --- expected births ---
    pop_0_4 = get_population_by_age(PR_FILE, max_age=4)
    pop_age0 = pop_0_4[pop_0_4["hv105"] == 0]
    expected_unweighted = len(pop_age0)
    expected_weighted = pop_age0["weight"].sum()
    print(f"Population aged 0, roster (unweighted n={expected_unweighted}): {expected_weighted:,.1f}")

    # --- completeness ratio ---
    completeness_ratio = reported_weighted / expected_weighted * 100
    print(f"Completeness ratio: {completeness_ratio:.1f}%\n")

    # --- optional mortality-adjusted ratio ---
    # q1 = 0.043  # replace with an estimated probability of dying before age 1
    # expected_weighted_adj = expected_weighted / (1 - q1)
    # completeness_ratio_adj = reported_weighted / expected_weighted_adj * 100
    # print(f"Mortality-adjusted completeness ratio: {completeness_ratio_adj:.1f}%")

    # --- charts ---
    plot_monthly_births(all_births_long, os.path.join(OUTPUT_DIR, "chart_monthly_births.png"))
    age_tab = plot_age_structure(pop_0_4, os.path.join(OUTPUT_DIR, "chart_age04.png"), max_age=4)
    plot_comparison(reported_weighted, expected_weighted, os.path.join(OUTPUT_DIR, "chart_comparison.png"))

    print("Population by single year of age, 0-4 (weighted):")
    print(age_tab.round(1).to_string())
    print(f"\nCharts saved to: {os.path.abspath(OUTPUT_DIR)}")

    # --- summary table ---
    summary = pd.DataFrame({
        "Indicator": [
            "Reported births, last 12 months (unweighted)",
            "Reported births, last 12 months (weighted)",
            "Population aged 0, roster (unweighted)",
            "Population aged 0, roster (weighted)",
            "Completeness ratio (%)",
        ],
        "Value": [
            reported_unweighted,
            round(reported_weighted, 1),
            expected_unweighted,
            round(expected_weighted, 1),
            round(completeness_ratio, 1),
        ],
    })
    summary_path = os.path.join(OUTPUT_DIR, "summary_table.csv")
    summary.to_csv(summary_path, index=False)
    print(f"Summary table saved to: {os.path.abspath(summary_path)}")


if __name__ == "__main__":
    main()