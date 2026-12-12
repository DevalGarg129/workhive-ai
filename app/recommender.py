
import joblib
import pandas as pd

ARTIFACT = joblib.load(
    "ml/model/job_recommender.joblib"
)

MODEL = ARTIFACT["model"]
PROFILES = ARTIFACT["profiles"]
CATEGORIES = ARTIFACT["categories"]


def get_recommendations(
    skills,
    experience,
    preferred_category=None,
    top_n=5
):

    candidate_skills = {
        skill.strip().lower()
        for skill in skills
        if skill.strip()
    }

    if not candidate_skills:
        raise ValueError("Provide at least one valid skill.")

    if (
        preferred_category
        and preferred_category not in CATEGORIES
    ):
        raise ValueError("Invalid job category.")

    category = preferred_category or "Any"

    candidate = pd.DataFrame([{
        "required_skills": "|".join(sorted(candidate_skills)),
        "job_category": category,
        "years_of_experience": experience
    }])

    probabilities = MODEL.predict_proba(candidate)[0]

    classes = MODEL.classes_

    max_probability = max(probabilities)

    results = []

    for index, title in enumerate(classes):

        profile = PROFILES[title]

        if (
            preferred_category
            and profile["category"] != preferred_category
        ):
            continue

        required_skills = set(profile["skills"])

        skill_score = (
            len(candidate_skills & required_skills)
            / len(required_skills)
            if required_skills else 0
        )

        required_experience = profile["median_experience"]

        experience_score = max(
            0,
            1 - abs(
                experience - required_experience
            ) / max(required_experience, 1)
        )

        probability_score = (
            probabilities[index] / max_probability
            if max_probability else 0
        )

        final_score = (
            0.50 * probability_score
            + 0.35 * skill_score
            + 0.15 * experience_score
        ) * 100

        results.append({

            "job_title": title,
            "category": profile["category"],

            "match_score": round(final_score, 2),

            "matched_skills": sorted(
                candidate_skills & required_skills
            ),

            "missing_skills": sorted(
                required_skills - candidate_skills
            ),

            "required_skills": profile["skills"],

            "median_experience": required_experience,

            "median_salary_usd": profile["average_salary"],

            "average_demand_score": round(
                profile["average_demand"], 2
            ),

            "available_countries": profile["countries"],

            "remote_options": profile["remote_options"]
        })

    results.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return results[:top_n]
