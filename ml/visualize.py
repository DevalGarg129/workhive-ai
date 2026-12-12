"""Create a compact overview of the job-market dataset."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "data" / "dataset.csv"
DEFAULT_OUTPUT = ROOT / "outputs" / "job_market_overview.png"


def create_overview(data_path: Path, output_path: Path) -> None:
    data = pd.read_csv(data_path)
    required = {
        "job_category",
        "annual_salary_usd",
        "years_of_experience",
        "required_skills",
    }
    missing = required - set(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")

    data["annual_salary_usd"] = pd.to_numeric(
        data["annual_salary_usd"], errors="coerce"
    )
    data["years_of_experience"] = pd.to_numeric(
        data["years_of_experience"], errors="coerce"
    )

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    fig.suptitle("WorkHive AI — Job Market Overview", fontsize=18, fontweight="bold")

    category_counts = data["job_category"].value_counts().sort_values()
    axes[0, 0].barh(category_counts.index, category_counts.values, color="#4f46e5")
    axes[0, 0].set(title="Openings by category", xlabel="Dataset records")

    median_salary = data.groupby("job_category")["annual_salary_usd"].median()
    median_salary = median_salary.sort_values()
    axes[0, 1].barh(median_salary.index, median_salary.values, color="#0f9d83")
    axes[0, 1].set(title="Median salary by category", xlabel="Annual salary (USD)")
    axes[0, 1].xaxis.set_major_formatter(
        plt.FuncFormatter(lambda value, _: f"${value / 1000:.0f}k")
    )

    salary_data = data.dropna(subset=["years_of_experience", "annual_salary_usd"])
    axes[1, 0].scatter(
        salary_data["years_of_experience"],
        salary_data["annual_salary_usd"],
        alpha=0.35,
        s=18,
        color="#f97316",
    )
    axes[1, 0].set(
        title="Experience vs. salary",
        xlabel="Years of experience",
        ylabel="Annual salary (USD)",
    )
    axes[1, 0].yaxis.set_major_formatter(
        plt.FuncFormatter(lambda value, _: f"${value / 1000:.0f}k")
    )

    skills = (
        data["required_skills"]
        .dropna()
        .astype(str)
        .str.split("|")
        .explode()
        .str.strip()
    )
    skills = skills[skills.ne("")].str.lower().value_counts().head(10).sort_values()
    axes[1, 1].barh(skills.index, skills.values, color="#0ea5e9")
    axes[1, 1].set(title="Top required skills", xlabel="Occurrences")

    for axis in axes.flat:
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="x", alpha=0.2)
        axis.set_axisbelow(True)

    fig.tight_layout(rect=(0, 0, 1, 0.95))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved visualization to {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="CSV dataset path")
    parser.add_argument(
        "--output", type=Path, default=DEFAULT_OUTPUT, help="PNG output path"
    )
    args = parser.parse_args()
    create_overview(args.data, args.output)


if __name__ == "__main__":
    main()