"""
Scoring, analytics, and feedback logic for the AI & Data Intelligence Assessment.

Kept separate from the Streamlit UI so the logic is easy to read, test, and reuse.
"""

from __future__ import annotations

import pandas as pd


def get_performance_tier(accuracy: float) -> dict:
    """Map an accuracy percentage (0-100) to a readiness tier and color theme."""
    if accuracy >= 85:
        return {
            "label": "Strong Foundation",
            "emoji": "🏆",
            "color": "#059669",
            "bg": "#ECFDF5",
            "message": (
                "Excellent work! You have a solid command of Python basics, logical reasoning, "
                "and data literacy. You are ready to explore intermediate analytics, SQL, and applied ML."
            ),
        }
    if accuracy >= 65:
        return {
            "label": "Developing Readiness",
            "emoji": "📈",
            "color": "#2563EB",
            "bg": "#EFF6FF",
            "message": (
                "Good progress! You understand core concepts well, with a few specific areas "
                "worth sharpening. Review the explanations below and retake the quiz to reinforce them."
            ),
        }
    if accuracy >= 40:
        return {
            "label": "Building Fundamentals",
            "emoji": "🛠️",
            "color": "#D97706",
            "bg": "#FFFBEB",
            "message": (
                "You are off to a good start. Focus on the weaker category highlighted below, "
                "practice short coding and data exercises daily, and try the assessment again."
            ),
        }
    return {
        "label": "Early Beginner",
        "emoji": "🌱",
        "color": "#DC2626",
        "bg": "#FEF2F2",
        "message": (
            "Every expert starts here! Use the detailed answer review below as a study checklist "
            "to build confidence across Python syntax, loops, and reading datasets."
        ),
    }


def calculate_results(answers: dict[str, str | None], questions: list[dict]) -> dict:
    """
    Evaluate user answers against the question bank.

    Important rule:
    - Unanswered questions (None or empty string) are NEVER counted as correct.
    - They are tracked separately as `unanswered` and also counted toward `incorrect`
      for total accuracy calculation.
    """
    total_questions = len(questions)
    correct_count = 0
    wrong_count = 0
    unanswered_count = 0

    review_rows = []
    category_buckets: dict[str, dict] = {}

    for q in questions:
        cat = q["category"]
        if cat not in category_buckets:
            category_buckets[cat] = {
                "Category": cat,
                "Total": 0,
                "Correct": 0,
                "Wrong": 0,
                "Unanswered": 0,
            }

        user_answer = answers.get(q["id"])
        is_answered = user_answer is not None and str(user_answer).strip() != ""
        is_correct = is_answered and user_answer == q["answer"]

        category_buckets[cat]["Total"] += 1

        if not is_answered:
            status = "Unanswered"
            unanswered_count += 1
            category_buckets[cat]["Unanswered"] += 1
        elif is_correct:
            status = "Correct"
            correct_count += 1
            category_buckets[cat]["Correct"] += 1
        else:
            status = "Incorrect"
            wrong_count += 1
            category_buckets[cat]["Wrong"] += 1

        review_rows.append(
            {
                "id": q["id"],
                "Category": cat,
                "Topic": q["topic"],
                "Difficulty": q["difficulty"],
                "Question": q["question"],
                "Code": q.get("code"),
                "User Answer": user_answer if is_answered else "Not answered",
                "Correct Answer": q["answer"],
                "Status": status,
                "Explanation": q["explanation"],
            }
        )

    incorrect_total = wrong_count + unanswered_count
    accuracy = round((correct_count / total_questions) * 100, 1) if total_questions else 0.0

    # Build category summary DataFrame with accuracy & tier.
    cat_records = []
    for data in category_buckets.values():
        cat_acc = round((data["Correct"] / data["Total"]) * 100, 1) if data["Total"] else 0.0
        tier = get_performance_tier(cat_acc)
        cat_records.append(
            {
                "Category": data["Category"],
                "Correct": data["Correct"],
                "Incorrect": data["Wrong"] + data["Unanswered"],
                "Wrong": data["Wrong"],
                "Unanswered": data["Unanswered"],
                "Total": data["Total"],
                "Accuracy (%)": cat_acc,
                "Tier": tier["label"],
            }
        )

    category_df = pd.DataFrame(cat_records)
    review_df = pd.DataFrame(review_rows)

    # Identify strongest and focus categories for the personalized summary.
    strongest_cat = None
    focus_cat = None
    if not category_df.empty:
        strongest_row = category_df.sort_values(by=["Accuracy (%)", "Correct"], ascending=[False, False]).iloc[0]
        focus_row = category_df.sort_values(by=["Accuracy (%)", "Correct"], ascending=[True, True]).iloc[0]
        strongest_cat = {
            "name": strongest_row["Category"],
            "accuracy": float(strongest_row["Accuracy (%)"]),
        }
        focus_cat = {
            "name": focus_row["Category"],
            "accuracy": float(focus_row["Accuracy (%)"]),
        }

    overall_tier = get_performance_tier(accuracy)

    return {
        "total_questions": total_questions,
        "answered_count": total_questions - unanswered_count,
        "correct_count": correct_count,
        "wrong_count": wrong_count,
        "unanswered_count": unanswered_count,
        "incorrect_total": incorrect_total,
        "accuracy": accuracy,
        "tier": overall_tier,
        "category_df": category_df,
        "review_df": review_df,
        "review_list": review_rows,
        "strongest_category": strongest_cat,
        "focus_category": focus_cat,
    }


def generate_summary_recommendations(results: dict) -> list[str]:
    """Generate concise, actionable next-step tips based on category scores."""
    tips = []
    category_df = results.get("category_df")
    if category_df is None or category_df.empty:
        return tips

    for _, row in category_df.iterrows():
        cat = row["Category"]
        acc = row["Accuracy (%)"]
        if acc >= 85:
            tips.append(f"**{cat} ({acc:.0f}%):** Strong grasp! Try mini-projects to apply these concepts.")
        elif acc >= 60:
            tips.append(f"**{cat} ({acc:.0f}%):** Good base. Review the missed questions below to close small gaps.")
        else:
            tips.append(f"**{cat} ({acc:.0f}%):** Priority area. Revisit foundational examples and practice 10 min/day.")

    if results.get("unanswered_count", 0) > 0:
        n = results["unanswered_count"]
        tips.append(f"**Completion:** You left {n} question(s) unanswered. Unanswered items are scored as incorrect.")

    return tips
