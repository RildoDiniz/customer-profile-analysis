"""
Customer Profile Analysis — portfolio project (English version).

NOTE: the data in data/clientes_exemplo.csv is FICTITIOUS sample data,
generated only to demonstrate this analysis. These are not real customers
of any company.

Business question:
    Who are the customers, and does the number of children relate to salary?

What the script does:
    1. Reads data/clientes_exemplo.csv (relative path).
    2. Calculates descriptive statistics.
    3. Generates and saves the charts in graficos/ (PNG and SVG).
    4. Prints the findings in the terminal.

How to run:
    python -m venv .venv
    # Windows: .venv\\Scripts\\activate
    # Linux/macOS: source .venv/bin/activate
    pip install -r requirements.txt
    python customer_profile_analysis.py
"""
import matplotlib

matplotlib.use("Agg")  # no window: save the charts to files

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).resolve().parent
DATA_PATH = BASE / "data" / "clientes_exemplo.csv"
CHARTS_DIR = BASE / "graficos"
CHARTS_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


def main() -> None:
    df = pd.read_csv(DATA_PATH)

    # --- Descriptive statistics ---
    # Column names in the dataset are in Portuguese:
    # idade = age, numero_filhos = number of children, salario = salary (BRL/month).
    print(f"Records analysed: {len(df)}")
    print("\nAge:")
    print(f"  mean: {df['idade'].mean():.1f} years")
    print(f"  median: {df['idade'].median():.0f} years")
    print(f"  minimum: {df['idade'].min()} years | maximum: {df['idade'].max()} years")
    print("\nSalary (R$):")
    print(f"  mean: {df['salario'].mean():,.2f}")
    print(f"  median: {df['salario'].median():,.2f}")
    print(f"  minimum: {df['salario'].min():,.2f}")
    print(f"  maximum: {df['salario'].max():,.2f}")
    print("\nNumber of children:")
    print(f"  mean: {df['numero_filhos'].mean():.2f}")
    print(f"  median: {df['numero_filhos'].median():.0f}")
    print(df["numero_filhos"].value_counts().sort_index().to_string())
    print("\nCorrelations (Pearson):")
    print(f"  children x salary: {df['numero_filhos'].corr(df['salario']):.3f}")
    print(f"  age x salary: {df['idade'].corr(df['salario']):.3f}")
    print(f"  age x children: {df['idade'].corr(df['numero_filhos']):.3f}")

    # --- 1. Histogram: age distribution ---
    plt.figure(figsize=(8, 6))
    plt.hist(df["idade"], bins=15, color="skyblue", edgecolor="black")
    plt.title("Age distribution of customers (sample data)", fontsize=14)
    plt.xlabel("Age", fontsize=12)
    plt.ylabel("Frequency", fontsize=12)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "histogram_age.png", dpi=150)
    plt.savefig(CHARTS_DIR / "histogram_age.svg")
    plt.close()

    # --- 2. Scatter: number of children x salary ---
    plt.figure(figsize=(8, 6))
    sns.scatterplot(x="numero_filhos", y="salario", data=df, color="blue", alpha=0.6)
    plt.title("Number of children x salary (sample data)", fontsize=14)
    plt.xlabel("Number of children", fontsize=12)
    plt.ylabel("Salary (R$)", fontsize=12)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "scatter_children_salary.png", dpi=150)
    plt.savefig(CHARTS_DIR / "scatter_children_salary.svg")
    plt.close()

    # --- 3. Heatmap: correlations between the numeric variables ---
    correlations = df[["idade", "numero_filhos", "salario"]].corr()
    plt.figure(figsize=(7, 5))
    sns.heatmap(correlations, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
    plt.title("Correlation heatmap (sample data)", fontsize=14)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "correlation_heatmap.png", dpi=150)
    plt.savefig(CHARTS_DIR / "correlation_heatmap.svg")
    plt.close()

    print("\nCharts saved in graficos/:")
    for file in sorted(CHARTS_DIR.glob("*.png")):
        print(f"  - {file.name}")


if __name__ == "__main__":
    main()
