import pandas as pd

DATA_PATH = "data/dataset.csv"


def load_dataset():
    df = pd.read_csv(DATA_PATH)

    required_columns = [
        "job_title",
        "job_category",
        "years_of_experience",
        "required_skills",
        "annual_salary_usd",
        "country",
        "remote_work",
        "demand_score"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df = df[required_columns].copy()

    # Remove invalid training records
    df = df.dropna(
        subset=[
            "job_title",
            "job_category",
            "years_of_experience",
            "required_skills"
        ]
    )

    # Normalize text
    for column in [
        "job_title",
        "job_category",
        "required_skills"
    ]:
        df[column] = df[column].astype(str).str.strip()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Convert numerical columns
    df["years_of_experience"] = pd.to_numeric(
        df["years_of_experience"],
        errors="coerce"
    )

    df["annual_salary_usd"] = pd.to_numeric(
        df["annual_salary_usd"],
        errors="coerce"
    )

    df["demand_score"] = pd.to_numeric(
        df["demand_score"],
        errors="coerce"
    )

    df = df.dropna(
        subset=["years_of_experience"]
    )

    return df.reset_index(drop=True)


if __name__ == "__main__":
    data = load_dataset()

    print("Dataset loaded successfully!")
    print("Shape:", data.shape)

    print("\nJob Categories:")
    print(data["job_category"].unique())

    print("\nJob Titles:")
    print(data["job_title"].nunique())

    print("\nFirst five records:")
    print(data.head())
