"""
Beyond the Degree — First analysis of OECD education/employment data.

Run from the repository root:
    python src/analyze_oecd.py

This script excludes the OECD aggregate row from country averages, drops
missing numeric observations for calculations, and keeps observation-status
metadata in the processed file. The resulting simple mean is not an official
OECD weighted average.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "processed" / "oecd_employment_cleaned.csv"
RESULTS_DIR = ROOT / "results"
FIGURES_DIR = RESULTS_DIR / "figures"
PROCESSED_DIR = ROOT / "data" / "processed"

EDUCATION_ORDER = [
    "Below upper secondary education",
    "Upper secondary or post-secondary non-tertiary education",
    "Tertiary education",
]


def load_data() -> pd.DataFrame:
    """Load and validate the cleaned OECD dataset."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Could not find {DATA_PATH}. Run this script from the repository "
            "after keeping the repository's data/ folder in place."
        )
    data = pd.read_csv(DATA_PATH)
    required = {
        "country", "education_level", "year",
        "employment_rate_percent", "observation_status"
    }
    missing = required - set(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    data["employment_rate_percent"] = pd.to_numeric(
        data["employment_rate_percent"], errors="coerce"
    )
    data["year"] = pd.to_numeric(data["year"], errors="coerce")
    return data


def summarize_education(data: pd.DataFrame) -> pd.DataFrame:
    """Calculate unweighted means across individual country observations."""
    country_data = data[data["country"] != "OECD"].copy()
    valid = country_data.dropna(subset=["employment_rate_percent"])
    summary = (
        valid.groupby("education_level")["employment_rate_percent"]
        .agg(mean="mean", median="median", min="min", max="max", observations="count")
        .reindex(EDUCATION_ORDER)
        .reset_index()
    )
    summary.to_csv(PROCESSED_DIR / "education_level_summary.csv", index=False)
    return summary


def make_education_chart(summary: pd.DataFrame) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    labels = ["Below upper\nsecondary", "Upper secondary /\npost-secondary non-tertiary", "Tertiary"]
    values = summary["mean"].tolist()

    fig, ax = plt.subplots(figsize=(10, 5.8))
    bars = ax.bar(labels, values)
    ax.set_title("Average Employment Rate by Education Level")
    ax.set_xlabel("Educational attainment")
    ax.set_ylabel("Employment rate (%)")
    ax.set_ylim(0, 100)
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 1,
                f"{value:.2f}%", ha="center", va="bottom")
    fig.text(
        0.01, 0.01,
        "Unweighted mean across country observations; OECD aggregate excluded. "
        "Latest available years vary by country.",
        fontsize=8
    )
    fig.tight_layout(rect=[0, 0.06, 1, 1])
    fig.savefig(FIGURES_DIR / "education_employment_average.png",
                dpi=220, bbox_inches="tight")
    plt.close(fig)


def make_korea_us_chart(data: pd.DataFrame) -> None:
    country_data = data[
        (data["country"].isin(["Korea", "United States"]))
        & (data["country"] != "OECD")
    ].dropna(subset=["employment_rate_percent"])

    comparison = country_data.pivot(
        index="education_level",
        columns="country",
        values="employment_rate_percent"
    ).reindex(EDUCATION_ORDER)

    comparison.to_csv(PROCESSED_DIR / "korea_us_comparison_values.csv")

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    ax = comparison.plot(kind="bar", figsize=(10, 5.8))
    ax.set_title("Employment Rate by Education Level: Korea vs United States")
    ax.set_xlabel("Educational attainment")
    ax.set_ylabel("Employment rate (%)")
    ax.set_ylim(0, 100)
    ax.set_xticklabels(
        ["Below upper secondary",
         "Upper secondary / post-secondary non-tertiary",
         "Tertiary"],
        rotation=12, ha="right"
    )
    ax.legend(title="Country")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "korea_us_comparison.png",
                dpi=220, bbox_inches="tight")
    plt.close()


def main() -> None:
    data = load_data()
    print(f"Rows in cleaned dataset: {len(data)}")
    print(f"Countries/areas: {data['country'].nunique()}")
    print("\nObservation years:")
    print(data["year"].value_counts(dropna=False).sort_index())

    print("\nObservation status:")
    print(data["observation_status"].value_counts(dropna=False))

    summary = summarize_education(data)
    print("\nEducation-level summary (country observations only):")
    print(summary.to_string(index=False))

    make_education_chart(summary)
    make_korea_us_chart(data)

    print("\nCharts saved in results/figures/.")


if __name__ == "__main__":
    main()
