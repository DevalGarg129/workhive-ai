
import os
import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from dataset import load_dataset


MODEL_PATH = "ml/model/job_recommender.joblib"


def train_model():

    print("Loading dataset...")

    df = load_dataset()

    X = df[
        [
            "required_skills",
            "job_category",
            "years_of_experience"
        ]
    ]

    y = df["job_title"]

    # Split training and testing data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("Training records:", len(X_train))
    print("Testing records:", len(X_test))

    # Feature preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "skills",
                TfidfVectorizer(
                    lowercase=True,
                    token_pattern=r"(?u)\b[\w+#.]+\b"
                ),
                "required_skills"
            ),
            (
                "category",
                OneHotEncoder(handle_unknown="ignore"),
                ["job_category"]
            ),
            (
                "experience",
                StandardScaler(),
                ["years_of_experience"]
            )
        ]
    )

    # Random Forest classifier
    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=300,
                    max_depth=20,
                    min_samples_split=4,
                    min_samples_leaf=2,
                    class_weight="balanced",
                    random_state=42,
                    n_jobs=-1
                )
            )
        ]
    )

    print("\nTraining Random Forest...")

    model.fit(X_train, y_train)

    print("Training completed!")

    # Predictions
    predictions = model.predict(X_test)

    # Evaluation
    accuracy = accuracy_score(y_test, predictions)

    print("\nModel Accuracy:", round(accuracy, 4))

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    print("\nConfusion Matrix:")

    print(confusion_matrix(
        y_test,
        predictions,
        labels=model.classes_
    ))

    # Build job profiles for recommendation scoring
    profiles = {}

    for title, group in df.groupby("job_title"):

        all_skills = set()

        for skill_string in group["required_skills"]:

            skills = str(skill_string).split("|")

            for skill in skills:
                skill = skill.strip().lower()

                if skill:
                    all_skills.add(skill)

        profiles[title] = {
            "skills": sorted(all_skills),

            "category": group["job_category"].mode().iloc[0],

            "median_experience": float(
                group["years_of_experience"].median()
            ),

            "average_salary": (
                float(group["annual_salary_usd"].median())
                if group["annual_salary_usd"].notna().any()
                else None
            ),

            "average_demand": float(
                group["demand_score"].mean()
            ),

            "countries": sorted(
                group["country"].dropna().unique().tolist()
            ),

            "remote_options": sorted(
                group["remote_work"].dropna().unique().tolist()
            )
        }

    # Save model and metadata together
    os.makedirs("ml/model", exist_ok=True)

    artifact = {
        "model": model,
        "profiles": profiles,
        "categories": sorted(
            df["job_category"].unique().tolist()
        ),
        "accuracy": float(accuracy)
    }

    joblib.dump(artifact, MODEL_PATH)

    print("\nModel saved successfully!")
    print("Location:", MODEL_PATH)

    return model


if __name__ == "__main__":
    train_model()
