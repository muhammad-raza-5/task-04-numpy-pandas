"""
Part C – Data Analysis Mini Project (30 Marks)
Titanic Dataset: Read, clean, summarize, and perform exploratory data analysis.
"""

import os
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Paths
PROJECT_DIR = Path(__file__).parent
DATA_DIR = PROJECT_DIR / "data"
OUTPUT_DIR = PROJECT_DIR / "output"
DATA_FILE = DATA_DIR / "titanic.csv"


def load_dataset() -> pd.DataFrame:
    """Load Titanic dataset from local CSV or download from a public source."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        print("Downloading Titanic dataset...")
        url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
        df = pd.read_csv(url)
        df.to_csv(DATA_FILE, index=False)
        print(f"Saved to {DATA_FILE}")
    else:
        df = pd.read_csv(DATA_FILE)
        print(f"Loaded dataset from {DATA_FILE}")

    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean missing values and prepare data for analysis."""
    print("\n--- Data Cleaning ---")
    print(f"Original shape: {df.shape}")
    print("\nMissing values before cleaning:")
    print(df.isnull().sum())

    cleaned = df.copy()

    # Fill Age with median (robust to outliers)
    age_median = cleaned["Age"].median()
    cleaned["Age"] = cleaned["Age"].fillna(age_median)

    # Fill Embarked with mode (most common port)
    embarked_mode = cleaned["Embarked"].mode()[0]
    cleaned["Embarked"] = cleaned["Embarked"].fillna(embarked_mode)

    # Drop Cabin (too many missing values – ~77%)
    cleaned = cleaned.drop(columns=["Cabin"])

    # Drop rows where Survived is missing (target variable)
    cleaned = cleaned.dropna(subset=["Survived"])

    print(f"\nFilled Age with median: {age_median}")
    print(f"Filled Embarked with mode: {embarked_mode}")
    print("Dropped Cabin column (excessive missing data)")
    print(f"\nCleaned shape: {cleaned.shape}")
    print("\nMissing values after cleaning:")
    print(cleaned.isnull().sum())

    return cleaned


def summary_statistics(df: pd.DataFrame) -> None:
    """Generate and display summary statistics."""
    print("\n--- Summary Statistics ---")
    print(df.describe())

    print("\n--- Survival Rate ---")
    survival_rate = df["Survived"].mean() * 100
    print(f"Overall survival rate: {survival_rate:.1f}%")

    print("\n--- Survival by Class ---")
    class_survival = df.groupby("Pclass")["Survived"].agg(["mean", "count"])
    class_survival.columns = ["Survival Rate", "Count"]
    class_survival["Survival Rate"] = (class_survival["Survival Rate"] * 100).round(1)
    print(class_survival)

    print("\n--- Survival by Gender ---")
    gender_survival = df.groupby("Sex")["Survived"].agg(["mean", "count"])
    gender_survival.columns = ["Survival Rate", "Count"]
    gender_survival["Survival Rate"] = (gender_survival["Survival Rate"] * 100).round(1)
    print(gender_survival)


def exploratory_data_analysis(df: pd.DataFrame) -> None:
    """Perform EDA and save visualizations."""
    print("\n--- Exploratory Data Analysis ---")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 1. Survival count
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle("Titanic Dataset – Exploratory Data Analysis", fontsize=14, fontweight="bold")

    sns.countplot(data=df, x="Survived", hue="Survived", ax=axes[0, 0], palette="Set2", legend=False)
    axes[0, 0].set_title("Survival Count")
    axes[0, 0].set_xticks([0, 1])
    axes[0, 0].set_xticklabels(["Did Not Survive", "Survived"])

    # 2. Survival by gender
    sns.countplot(data=df, x="Sex", hue="Survived", ax=axes[0, 1], palette="Set1")
    axes[0, 1].set_title("Survival by Gender")

    # 3. Survival by passenger class
    sns.countplot(data=df, x="Pclass", hue="Survived", ax=axes[1, 0], palette="Set1")
    axes[1, 0].set_title("Survival by Passenger Class")

    # 4. Age distribution
    sns.histplot(data=df, x="Age", hue="Survived", kde=True, ax=axes[1, 1], palette="Set1")
    axes[1, 1].set_title("Age Distribution by Survival")

    plt.tight_layout()
    chart_path = OUTPUT_DIR / "titanic_eda.png"
    plt.savefig(chart_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"EDA chart saved to: {chart_path}")

    # Additional analysis
    print("\n--- Key Findings ---")
    female_survival = df[df["Sex"] == "female"]["Survived"].mean() * 100
    male_survival = df[df["Sex"] == "male"]["Survived"].mean() * 100
    first_class = df[df["Pclass"] == 1]["Survived"].mean() * 100
    third_class = df[df["Pclass"] == 3]["Survived"].mean() * 100

    print(f"• Female survival rate: {female_survival:.1f}%")
    print(f"• Male survival rate:   {male_survival:.1f}%")
    print(f"• 1st class survival:   {first_class:.1f}%")
    print(f"• 3rd class survival:   {third_class:.1f}%")
    print(f"• Average age:          {df['Age'].mean():.1f} years")
    print(f"• Average fare:         ${df['Fare'].mean():.2f}")


def main():
    print("PKCERT Task 04 – Part C: Titanic Data Analysis Mini Project")
    print("=" * 60)

    df = load_dataset()
    print(f"\nDataset columns: {list(df.columns)}")
    print(f"Total passengers: {len(df)}")

    cleaned_df = clean_data(df)
    summary_statistics(cleaned_df)
    exploratory_data_analysis(cleaned_df)

    # Save cleaned dataset
    cleaned_path = OUTPUT_DIR / "titanic_cleaned.csv"
    cleaned_df.to_csv(cleaned_path, index=False)
    print(f"\nCleaned dataset saved to: {cleaned_path}")

    print("\n" + "=" * 60)
    print("  Part C completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
