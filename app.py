"""
AI & Data Intelligence Baseline Assessment Web Application.

Built with Python, Streamlit, Pandas, and Plotly for the
Google Cloud AI Hackathon (BIT Open Hiring Challenge · Evonence · Domain 1).

Note: This application runs locally as a baseline assessment tool and does not
integrate with or claim to call external Google Cloud AI services.

Run locally with:
    streamlit run app.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from questions import (
    CATEGORIES,
    QUESTIONS,
    SAMPLE_DATASET,
    get_category_meta,
    get_questions_by_category,
)
from scoring import calculate_results, generate_summary_recommendations

# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AI & Data Intelligence Assessment",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Navigation page names in display order.
PAGES = [
    "Home Dashboard",
    "Python Fundamentals",
    "Logical Thinking",
    "Data Literacy",
    "Results Dashboard",
]

ASSETS_DIR = Path(__file__).parent / "assets"
HERO_BANNER_PATH = ASSETS_DIR / "hero_banner.svg"


# ---------------------------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------------------------
def init_session_state() -> None:
    """Initialize all keys needed for navigation, answers, and quiz state."""
    if "current_page" not in st.session_state:
        st.session_state.current_page = "Home Dashboard"

    if "answers" not in st.session_state:
        # Every question starts unanswered (None) so nothing is auto-selected.
        st.session_state.answers = {q["id"]: None for q in QUESTIONS}

    if "submitted" not in st.session_state:
        st.session_state.submitted = False

    if "confirm_incomplete_submit" not in st.session_state:
        st.session_state.confirm_incomplete_submit = False

    if "view_mode" not in st.session_state:
        # Default to one question at a time for a focused quiz experience.
        st.session_state.view_mode = "One Question at a Time"

    if "q_index" not in st.session_state:
        # Track the active question index independently for each category page.
        st.session_state.q_index = {cat["name"]: 0 for cat in CATEGORIES}


def reset_assessment(go_to_page: str = "Home Dashboard") -> None:
    """Clear all answers and submission state so the user can retake the quiz."""
    st.session_state.answers = {q["id"]: None for q in QUESTIONS}
    st.session_state.submitted = False
    st.session_state.confirm_incomplete_submit = False
    st.session_state.q_index = {cat["name"]: 0 for cat in CATEGORIES}
    st.session_state.current_page = go_to_page


def navigate_to(page_name: str) -> None:
    """Switch to the selected page and reset pending submit confirmation."""
    st.session_state.current_page = page_name
    st.session_state.confirm_incomplete_submit = False


def get_answered_count(category_name: str | None = None) -> tuple[int, int]:
    """Return (answered, total) counts overall or for a single category."""
    pool = QUESTIONS if category_name is None else get_questions_by_category(category_name)
    answered = sum(
        1 for q in pool if st.session_state.answers.get(q["id"]) is not None
    )
    return answered, len(pool)


# ---------------------------------------------------------------------------
# Custom Styling (kept minimal and embedded in app.py)
# ---------------------------------------------------------------------------
def inject_custom_styles() -> None:
    """Apply a clean, modern EdTech dashboard aesthetic over Streamlit defaults."""
    st.markdown(
        """
        <style>
        /* Main app background and typography */
        .stApp {
            background-color: #F8FAFC;
            color: #0F172A;
            font-family: "Segoe UI", Inter, -apple-system, BlinkMacSystemFont, sans-serif;
        }

        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background-color: #FFFFFF;
            border-right: 1px solid #E2E8F0;
        }
        [data-testid="stSidebar"] > div:first-child {
            padding-top: 1.25rem;
        }

        /* Constrain main block spacing for a crisp layout */
        .block-container {
            padding-top: 1.6rem;
            padding-bottom: 3rem;
            max-width: 1120px;
        }

        /* Reusable card containers */
        .app-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.25rem 1.35rem;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
            margin-bottom: 1rem;
        }

        .category-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.35rem;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
            height: 100%;
        }

        .stat-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 1.1rem 1.2rem;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
        }

        .stat-label {
            font-size: 0.78rem;
            font-weight: 600;
            color: #64748B;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-bottom: 0.35rem;
        }

        .stat-value {
            font-size: 1.85rem;
            font-weight: 800;
            color: #0F172A;
            line-height: 1.1;
        }

        .stat-sub {
            font-size: 0.82rem;
            color: #475569;
            margin-top: 0.25rem;
        }

        .pill {
            display: inline-block;
            padding: 0.2rem 0.62rem;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 600;
            margin-right: 0.35rem;
            margin-bottom: 0.35rem;
            background: #F1F5F9;
            color: #334155;
        }

        .question-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.4rem 1.5rem 1rem 1.5rem;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
            margin-bottom: 0.75rem;
        }

        .question-text {
            font-size: 1.12rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.45;
            margin: 0.4rem 0 0.75rem 0;
        }

        .hero-banner-wrap {
            border-radius: 18px;
            overflow: hidden;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.12);
            margin-bottom: 1.35rem;
        }

        .brand-box {
            padding: 0.85rem 0.95rem;
            border-radius: 14px;
            background: linear-gradient(135deg, #EFF6FF 0%, #F0FDFA 100%);
            border: 1px solid #DBEAFE;
            margin-bottom: 1rem;
        }

        .brand-title {
            font-size: 1rem;
            font-weight: 800;
            color: #0F172A;
            margin: 0;
            line-height: 1.25;
        }

        .brand-sub {
            font-size: 0.76rem;
            color: #475569;
            margin: 0.2rem 0 0 0;
        }

        .section-title {
            font-size: 1.25rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0.6rem 0 0.75rem 0;
        }

        .tier-banner {
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            margin-bottom: 1.2rem;
            border: 1px solid rgba(15, 23, 42, 0.08);
        }

        .step-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 1.1rem 1.2rem;
            height: 100%;
        }

        .step-num {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 28px;
            height: 28px;
            border-radius: 999px;
            background: #2563EB;
            color: #FFFFFF;
            font-weight: 700;
            font-size: 0.85rem;
            margin-bottom: 0.5rem;
        }

        /* Primary button polish */
        .stButton > button[kind="primary"] {
            border-radius: 10px;
            font-weight: 600;
            padding: 0.55rem 1.1rem;
        }
        .stButton > button {
            border-radius: 10px;
            font-weight: 600;
        }

        /* Radio option spacing */
        div[role="radiogroup"] label {
            background: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-radius: 10px;
            padding: 0.55rem 0.9rem;
            margin-bottom: 0.45rem;
            transition: border-color 0.15s ease, background-color 0.15s ease;
        }
        div[role="radiogroup"] label:hover {
            border-color: #93C5FD;
            background: #EFF6FF;
        }

        /* Responsive adjustments */
        @media (max-width: 768px) {
            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }
            .stat-value {
                font-size: 1.45rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Sidebar Navigation
# ---------------------------------------------------------------------------
def render_sidebar() -> None:
    """Render sidebar branding, page navigation, and live completion progress."""
    with st.sidebar:
        st.markdown(
            """
            <div class="brand-box">
                <p class="brand-title">🧠 AI &amp; Data Intelligence</p>
                <p class="brand-sub">BIT Open Hiring Challenge · Evonence<br>Domain 1 Baseline Assessment</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.caption("NAVIGATION")
        for page in PAGES:
            is_active = st.session_state.current_page == page
            icon_map = {
                "Home Dashboard": "🏠",
                "Python Fundamentals": "🐍",
                "Logical Thinking": "🧠",
                "Data Literacy": "📊",
                "Results Dashboard": "🏆",
            }
            label = f"{icon_map[page]}  {page}"

            if page in ("Python Fundamentals", "Logical Thinking", "Data Literacy"):
                done, total = get_answered_count(page)
                label = f"{label}  ({done}/{total})"

            if st.button(
                label,
                key=f"nav_{page}",
                type="primary" if is_active else "secondary",
                width="stretch",
            ):
                navigate_to(page)
                st.rerun()

        st.divider()

        total_done, total_q = get_answered_count()
        progress_ratio = total_done / total_q if total_q else 0
        st.caption(f"ASSESSMENT PROGRESS · {total_done}/{total_q} ANSWERED")
        st.progress(progress_ratio)

        if st.session_state.submitted:
            st.success("Assessment submitted — view your report in Results Dashboard.")
        elif total_done == total_q:
            st.info("All questions answered! Submit from any quiz page or below.")
        else:
            remaining = total_q - total_done
            st.caption(f"{remaining} question(s) remaining.")

        st.divider()
        st.caption(
            "Built with **Python · Streamlit · Pandas · Plotly**.\n\n"
            "Runs locally with no external cloud AI API calls."
        )


# ---------------------------------------------------------------------------
# Helper: Submission Handling
# ---------------------------------------------------------------------------
def render_submit_controls(key_prefix: str) -> None:
    """Render Submit button with clear handling for unanswered questions."""
    total_done, total_q = get_answered_count()
    unanswered = total_q - total_done

    if st.button(
        "Submit Assessment & View Results",
        type="primary",
        key=f"{key_prefix}_submit_btn",
        width="stretch",
    ):
        if unanswered > 0:
            st.session_state.confirm_incomplete_submit = True
        else:
            st.session_state.submitted = True
            st.session_state.confirm_incomplete_submit = False
            st.session_state.current_page = "Results Dashboard"
            st.rerun()

    if st.session_state.confirm_incomplete_submit and unanswered > 0:
        st.warning(
            f"You have **{unanswered} unanswered question(s)**. "
            "Unanswered questions are **not counted as correct** and will be scored as incorrect. "
            "Do you still want to submit?"
        )
        c1, c2 = st.columns(2)
        with c1:
            if st.button(
                "Yes, Submit Anyway",
                key=f"{key_prefix}_confirm_yes",
                type="primary",
                width="stretch",
            ):
                st.session_state.submitted = True
                st.session_state.confirm_incomplete_submit = False
                st.session_state.current_page = "Results Dashboard"
                st.rerun()
        with c2:
            if st.button(
                "Keep Answering",
                key=f"{key_prefix}_confirm_no",
                width="stretch",
            ):
                st.session_state.confirm_incomplete_submit = False
                st.rerun()


# ---------------------------------------------------------------------------
# Page 1: Home Dashboard
# ---------------------------------------------------------------------------
def render_home_page() -> None:
    """Render the welcome screen, category overview cards, and Start CTA."""
    # Hero Banner
    if HERO_BANNER_PATH.exists():
        st.markdown('<div class="hero-banner-wrap">', unsafe_allow_html=True)
        st.image(str(HERO_BANNER_PATH), width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.title("AI & Data Intelligence Assessment")
        st.subheader("Google Cloud AI Hackathon · BIT Open Hiring Challenge (Evonence)")

    # Welcome Section
    total_done, total_q = get_answered_count()
    st.markdown(
        """
        <div class="app-card">
            <h2 style="margin:0 0 0.4rem 0; font-size:1.35rem; color:#0F172A;">
                Welcome to the AI &amp; Data Intelligence Assessment
            </h2>
            <p style="margin:0; color:#475569; font-size:0.98rem; line-height:1.55;">
                This interactive baseline assessment helps beginners evaluate their current readiness in
                <strong>Python programming</strong>, <strong>logical thinking</strong>, and
                <strong>data literacy</strong>. Answer multiple-choice questions across three focused
                sections, then submit to unlock your personalized Results Dashboard with charts,
                category-wise accuracy, and step-by-step explanations.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Top KPI summary row
    k1, k2, k3, k4 = st.columns(4)
    kpis = [
        ("Categories", "3", "Core skill pillars"),
        ("Total Questions", str(total_q), "6 per category"),
        ("Your Progress", f"{total_done}/{total_q}", "Answered so far"),
        ("Est. Time", "8–12 min", "Self-paced quiz"),
    ]
    for col, (lbl, val, sub) in zip((k1, k2, k3, k4), kpis):
        with col:
            st.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-label">{lbl}</div>
                    <div class="stat-value">{val}</div>
                    <div class="stat-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)

    # Primary Call-to-Action Row
    cta_col1, cta_col2, cta_col3 = st.columns([2, 1.2, 1.2])
    with cta_col1:
        start_label = "🚀 Start Assessment" if total_done == 0 else "▶️ Continue Assessment"
        if st.button(start_label, type="primary", width="stretch"):
            navigate_to("Python Fundamentals")
            st.rerun()
    with cta_col2:
        if st.button("🏆 View Results", width="stretch"):
            navigate_to("Results Dashboard")
            st.rerun()
    with cta_col3:
        if st.button("🔄 Reset Progress", width="stretch"):
            reset_assessment("Home Dashboard")
            st.rerun()

    # Three Assessment Categories
    st.markdown('<div class="section-title">Assessment Categories</div>', unsafe_allow_html=True)
    cat_cols = st.columns(3)
    for col, cat in zip(cat_cols, CATEGORIES):
        done, total = get_answered_count(cat["name"])
        pills_html = "".join(f'<span class="pill">{t}</span>' for t in cat["topics"])
        pct = int((done / total) * 100) if total else 0
        with col:
            st.markdown(
                f"""
                <div class="category-card" style="border-top: 4px solid {cat['color']};">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.5rem;">
                        <span style="font-size:1.55rem;">{cat['icon']}</span>
                        <span style="font-size:0.78rem; font-weight:700; color:{cat['color']}; background:{cat['bg']}; padding:0.2rem 0.6rem; border-radius:999px;">
                            {done}/{total} done ({pct}%)
                        </span>
                    </div>
                    <h3 style="margin:0 0 0.45rem 0; font-size:1.12rem; color:#0F172A;">{cat['name']}</h3>
                    <p style="margin:0 0 0.75rem 0; font-size:0.9rem; color:#475569; line-height:1.45;">
                        {cat['description']}
                    </p>
                    <div>{pills_html}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(
                f"Open {cat['short_name']} Quiz →",
                key=f"home_open_{cat['short_name']}",
                width="stretch",
            ):
                navigate_to(cat["name"])
                st.rerun()

    # How it works
    st.markdown('<div class="section-title">How It Works</div>', unsafe_allow_html=True)
    s1, s2, s3 = st.columns(3)
    steps = [
        ("1", "Choose a Section", "Start with Python Fundamentals or jump freely between any of the three categories."),
        ("2", "Answer Questions", "Switch between focused one-at-a-time mode or view all questions in a section. Progress saves automatically."),
        ("3", "Submit & Analyze", "Submit when ready to view your score, accuracy charts, personalized summary, and answer explanations."),
    ]
    for col, (num, title, desc) in zip((s1, s2, s3), steps):
        with col:
            st.markdown(
                f"""
                <div class="step-card">
                    <div class="step-num">{num}</div>
                    <div style="font-weight:700; font-size:1rem; color:#0F172A; margin-bottom:0.25rem;">{title}</div>
                    <div style="font-size:0.88rem; color:#475569; line-height:1.45;">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
    st.info(
        "**Project Scope Note:** Created for **BIT's Open Hiring Challenge** "
        "(Google Cloud AI Hackathon · Organizer: Evonence · Domain 1 – AI & Data Intelligence). "
        "This app runs locally using Python, Streamlit, Pandas, and Plotly; it does not connect to "
        "external Google Cloud AI APIs."
    )


# ---------------------------------------------------------------------------
# Pages 2, 3, 4: Interactive Quiz Category Renderer
# ---------------------------------------------------------------------------
def render_single_question_widget(q: dict, number: int, total: int, accent_color: str) -> None:
    """Render one multiple-choice question card with optional code or dataset preview."""
    st.markdown(
        f"""
        <div class="question-card" style="border-left: 4px solid {accent_color};">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.4rem;">
                <span style="font-size:0.78rem; font-weight:700; color:{accent_color}; text-transform:uppercase; letter-spacing:0.04em;">
                    Question {number} of {total} · {q['topic']}
                </span>
                <span class="pill">{q['difficulty']}</span>
            </div>
            <div class="question-text">{q['question']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if q.get("code"):
        st.code(q["code"], language="python")

    if q.get("dataset_preview"):
        with st.expander("📋 View Sample Dataset (5 students × 5 columns)", expanded=True):
            st.dataframe(pd.DataFrame(SAMPLE_DATASET), width="stretch", hide_index=True)

    current_val = st.session_state.answers.get(q["id"])
    default_index = q["options"].index(current_val) if current_val in q["options"] else None

    selected = st.radio(
        label="Select your answer:",
        options=q["options"],
        index=default_index,
        key=f"radio_{q['id']}",
        disabled=st.session_state.submitted,
    )

    # Save selection back to session state immediately.
    if not st.session_state.submitted:
        st.session_state.answers[q["id"]] = selected

    if st.session_state.submitted:
        if selected is None:
            st.warning("Unanswered (scored as incorrect).")
        elif selected == q["answer"]:
            st.success(f"Correct! Answer: {q['answer']}")
        else:
            st.error(f"Incorrect. Your answer: {selected} · Correct answer: {q['answer']}")


def render_quiz_page(category_name: str, next_page: str | None) -> None:
    """Render a full quiz page for one of the three categories."""
    meta = get_category_meta(category_name)
    cat_questions = get_questions_by_category(category_name)
    done, total = get_answered_count(category_name)

    # Header card
    st.markdown(
        f"""
        <div class="app-card" style="border-left: 5px solid {meta['color']};">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem;">
                <div>
                    <h1 style="margin:0; font-size:1.7rem; color:#0F172A;">
                        {meta['icon']} {meta['name']}
                    </h1>
                    <p style="margin:0.3rem 0 0 0; color:#475569; font-size:0.95rem;">
                        {meta['description']}
                    </p>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:1.4rem; font-weight:800; color:{meta['color']};">{done} / {total}</div>
                    <div style="font-size:0.78rem; color:#64748B; font-weight:600;">ANSWERED</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.submitted:
        st.info("This assessment has been submitted. To change answers, click **Retake Assessment** on the Results Dashboard.")

    # Controls bar: Progress + View Mode toggle
    c_prog, c_mode = st.columns([2.2, 1.3])
    with c_prog:
        st.progress(done / total if total else 0, text=f"{category_name} progress: {done}/{total} answered")
    with c_mode:
        mode = st.radio(
            "Display mode",
            options=["One Question at a Time", "View All Questions"],
            index=0 if st.session_state.view_mode == "One Question at a Time" else 1,
            horizontal=True,
            label_visibility="collapsed",
        )
        st.session_state.view_mode = mode

    st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)

    # Display Questions
    if st.session_state.view_mode == "One Question at a Time":
        idx = st.session_state.q_index.get(category_name, 0)
        idx = max(0, min(idx, total - 1))

        # Quick numbered navigator
        nav_cols = st.columns(total)
        for i, col in enumerate(nav_cols):
            q_id = cat_questions[i]["id"]
            is_answered = st.session_state.answers.get(q_id) is not None
            prefix = "✓ " if is_answered else ""
            with col:
                if st.button(
                    f"{prefix}Q{i + 1}",
                    key=f"qjump_{category_name}_{i}",
                    type="primary" if i == idx else "secondary",
                    width="stretch",
                ):
                    st.session_state.q_index[category_name] = i
                    st.rerun()

        st.markdown("<div style='height:0.25rem;'></div>", unsafe_allow_html=True)
        render_single_question_widget(cat_questions[idx], idx + 1, total, meta["color"])

        # Previous / Next controls within the category
        p_col, mid_col, n_col = st.columns([1.2, 1.6, 1.2])
        with p_col:
            if st.button("← Previous Question", disabled=(idx == 0), width="stretch"):
                st.session_state.q_index[category_name] = idx - 1
                st.rerun()
        with mid_col:
            st.markdown(
                f"<div style='text-align:center; padding-top:0.45rem; color:#64748B; font-size:0.88rem;'>"
                f"Question {idx + 1} of {total}</div>",
                unsafe_allow_html=True,
            )
        with n_col:
            if idx < total - 1:
                if st.button("Next Question →", type="primary", width="stretch"):
                    st.session_state.q_index[category_name] = idx + 1
                    st.rerun()
            elif next_page:
                if st.button(f"Next: {next_page} →", type="primary", width="stretch"):
                    navigate_to(next_page)
                    st.rerun()
    else:
        for i, q in enumerate(cat_questions):
            render_single_question_widget(q, i + 1, total, meta["color"])
            st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)

    st.divider()

    # Bottom navigation + Submit bar
    b1, b2, b3 = st.columns([1, 1.2, 1.8])
    with b1:
        if st.button("← Home Dashboard", key=f"back_home_{category_name}", width="stretch"):
            navigate_to("Home Dashboard")
            st.rerun()
    with b2:
        if next_page:
            if st.button(f"Go to {next_page} →", key=f"next_cat_{category_name}", width="stretch"):
                navigate_to(next_page)
                st.rerun()
        else:
            if st.button("← Back to Logical Thinking", key="back_logic", width="stretch"):
                navigate_to("Logical Thinking")
                st.rerun()
    with b3:
        if not st.session_state.submitted:
            render_submit_controls(key_prefix=category_name.replace(" ", "_"))
        else:
            if st.button("🏆 View Results Dashboard", type="primary", width="stretch"):
                navigate_to("Results Dashboard")
                st.rerun()


# ---------------------------------------------------------------------------
# Page 5: Results Dashboard
# ---------------------------------------------------------------------------
def render_results_page() -> None:
    """Render score summary, interactive Plotly charts, and question review after submission."""
    st.markdown(
        """
        <h1 style="margin:0 0 0.25rem 0; font-size:1.85rem; color:#0F172A;">
            🏆 Results Dashboard
        </h1>
        <p style="margin:0 0 1rem 0; color:#475569; font-size:0.96rem;">
            Your baseline score, category breakdown, visual analytics, and learning recommendations.
        </p>
        """,
        unsafe_allow_html=True,
    )

    # Gate: strictly display results ONLY after submission.
    if not st.session_state.submitted:
        total_done, total_q = get_answered_count()
        st.markdown(
            f"""
            <div class="app-card" style="text-align:center; padding:2.4rem 1.5rem;">
                <div style="font-size:2.6rem; margin-bottom:0.5rem;">🔒</div>
                <h2 style="margin:0 0 0.4rem 0; color:#0F172A;">Results Locked Until Submission</h2>
                <p style="color:#475569; max-width:540px; margin:0 auto 1rem auto; font-size:0.96rem;">
                    You have answered <strong>{total_done} of {total_q}</strong> questions so far.
                    Complete the remaining sections and submit your assessment to unlock your score and charts.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2 = st.columns([1.2, 1.2])
        with c1:
            if st.button("▶️ Resume Assessment", type="primary", width="stretch"):
                navigate_to("Python Fundamentals")
                st.rerun()
        with c2:
            if total_done > 0:
                render_submit_controls(key_prefix="results_gate")
        return

    # Calculate scores using scoring.py
    results = calculate_results(st.session_state.answers, QUESTIONS)
    tier = results["tier"]
    cat_df: pd.DataFrame = results["category_df"]
    review_df: pd.DataFrame = results["review_df"]

    # Tier banner
    st.markdown(
        f"""
        <div class="tier-banner" style="background:{tier['bg']}; border-left:6px solid {tier['color']};">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.8rem;">
                <div>
                    <div style="font-size:0.78rem; font-weight:700; color:{tier['color']}; text-transform:uppercase; letter-spacing:0.05em;">
                        Overall Performance Tier
                    </div>
                    <div style="font-size:1.55rem; font-weight:800; color:#0F172A; margin:0.15rem 0 0.35rem 0;">
                        {tier['emoji']} {tier['label']}
                    </div>
                    <div style="font-size:0.95rem; color:#334155; max-width:720px; line-height:1.5;">
                        {tier['message']}
                    </div>
                </div>
                <div style="text-align:center; background:#FFFFFF; padding:0.85rem 1.35rem; border-radius:14px; border:1px solid #E2E8F0; min-width:130px;">
                    <div style="font-size:2rem; font-weight:800; color:{tier['color']}; line-height:1;">
                        {results['accuracy']:.1f}%
                    </div>
                    <div style="font-size:0.76rem; font-weight:700; color:#64748B; margin-top:0.2rem;">
                        ACCURACY
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Top KPI cards
    m1, m2, m3, m4 = st.columns(4)
    metrics = [
        ("Total Score", f"{results['correct_count']} / {results['total_questions']}", "Automatic grading"),
        ("Correct Answers", str(results["correct_count"]), f"{results['accuracy']:.1f}% of total"),
        (
            "Incorrect Answers",
            str(results["incorrect_total"]),
            f"{results['wrong_count']} wrong · {results['unanswered_count']} unanswered",
        ),
        (
            "Strongest Area",
            results["strongest_category"]["name"].split()[0] if results["strongest_category"] else "—",
            f"{results['strongest_category']['accuracy']:.1f}% accuracy" if results["strongest_category"] else "",
        ),
    ]
    for col, (lbl, val, sub) in zip((m1, m2, m3, m4), metrics):
        with col:
            st.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-label">{lbl}</div>
                    <div class="stat-value">{val}</div>
                    <div class="stat-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:0.8rem;'></div>", unsafe_allow_html=True)

    # Interactive Plotly Charts Row
    ch1, ch2 = st.columns([1.45, 1])
    with ch1:
        st.markdown('<div class="section-title">Category-wise Accuracy (%)</div>', unsafe_allow_html=True)
        color_map = {cat["name"]: cat["color"] for cat in CATEGORIES}
        fig_bar = px.bar(
            cat_df,
            x="Category",
            y="Accuracy (%)",
            color="Category",
            color_discrete_map=color_map,
            text=cat_df["Accuracy (%)"].map(lambda x: f"{x:.1f}%"),
        )
        fig_bar.update_traces(textposition="outside", marker_line_width=0)
        fig_bar.add_hline(
            y=65,
            line_dash="dash",
            line_color="#64748B",
            annotation_text="Readiness Benchmark (65%)",
            annotation_position="top right",
        )
        fig_bar.update_layout(
            yaxis=dict(range=[0, 112], title="Accuracy (%)"),
            xaxis=dict(title=""),
            showlegend=False,
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            margin=dict(l=16, r=16, t=20, b=16),
            height=340,
        )
        st.plotly_chart(fig_bar, width="stretch")

    with ch2:
        st.markdown('<div class="section-title">Overall Answer Breakdown</div>', unsafe_allow_html=True)
        labels = ["Correct", "Incorrect", "Unanswered"]
        values = [results["correct_count"], results["wrong_count"], results["unanswered_count"]]
        colors = ["#10B981", "#EF4444", "#94A3B8"]

        fig_donut = go.Figure(
            data=[
                go.Pie(
                    labels=labels,
                    values=values,
                    hole=0.58,
                    marker=dict(colors=colors, line=dict(color="#FFFFFF", width=2)),
                    textinfo="label+value",
                )
            ]
        )
        fig_donut.update_layout(
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.12, xanchor="center", x=0.5),
            paper_bgcolor="#FFFFFF",
            margin=dict(l=16, r=16, t=20, b=28),
            height=340,
            annotations=[
                dict(
                    text=f"<b>{results['correct_count']}/{results['total_questions']}</b><br>Score",
                    x=0.5,
                    y=0.5,
                    font_size=18,
                    showarrow=False,
                )
            ],
        )
        st.plotly_chart(fig_donut, width="stretch")

    # Category-wise Summary Cards
    st.markdown('<div class="section-title">Category-wise Performance Summary</div>', unsafe_allow_html=True)
    ccols = st.columns(3)
    for col, (_, row) in zip(ccols, cat_df.iterrows()):
        meta = get_category_meta(row["Category"])
        with col:
            st.markdown(
                f"""
                <div class="category-card" style="border-top:4px solid {meta['color']};">
                    <div style="font-size:0.82rem; font-weight:700; color:{meta['color']}; margin-bottom:0.2rem;">
                        {meta['icon']} {row['Category']}
                    </div>
                    <div style="font-size:1.65rem; font-weight:800; color:#0F172A;">
                        {int(row['Correct'])}/{int(row['Total'])}
                        <span style="font-size:1rem; color:#64748B; font-weight:600;">({row['Accuracy (%)']:.1f}%)</span>
                    </div>
                    <div style="font-size:0.84rem; color:#475569; margin-top:0.25rem;">
                        Correct: {int(row['Correct'])} · Wrong: {int(row['Wrong'])} · Unanswered: {int(row['Unanswered'])}
                    </div>
                    <div style="margin-top:0.45rem;">
                        <span class="pill" style="background:{meta['bg']}; color:{meta['color']};">{row['Tier']}</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Performance Summary & Recommendations
    st.markdown('<div class="section-title">Short Performance Summary & Next Steps</div>', unsafe_allow_html=True)
    tips = generate_summary_recommendations(results)
    tips_html = "".join(f"<li style='margin-bottom:0.45rem; color:#334155;'>{tip}</li>" for tip in tips)
    st.markdown(
        f"""
        <div class="app-card">
            <ul style="margin:0; padding-left:1.25rem; line-height:1.55;">
                {tips_html}
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Download + Retake Actions Row
    a1, a2, a3 = st.columns([1.4, 1.4, 1.2])
    with a1:
        if st.button("🔄 Retake Assessment", type="primary", width="stretch"):
            reset_assessment("Python Fundamentals")
            st.rerun()
    with a2:
        csv_bytes = review_df.drop(columns=["Code"], errors="ignore").to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Results (CSV)",
            data=csv_bytes,
            file_name="ai_data_intelligence_results.csv",
            mime="text/csv",
            width="stretch",
        )
    with a3:
        if st.button("🏠 Back to Home", width="stretch"):
            navigate_to("Home Dashboard")
            st.rerun()

    # Detailed Question Review
    st.markdown('<div class="section-title">Detailed Question Review</div>', unsafe_allow_html=True)
    f1, f2 = st.columns(2)
    with f1:
        status_filter = st.selectbox(
            "Filter by status",
            options=["All", "Incorrect & Unanswered", "Correct"],
            index=0,
        )
    with f2:
        cat_filter = st.selectbox(
            "Filter by category",
            options=["All Categories"] + [c["name"] for c in CATEGORIES],
            index=0,
        )

    filtered = results["review_list"]
    if status_filter == "Incorrect & Unanswered":
        filtered = [r for r in filtered if r["Status"] != "Correct"]
    elif status_filter == "Correct":
        filtered = [r for r in filtered if r["Status"] == "Correct"]

    if cat_filter != "All Categories":
        filtered = [r for r in filtered if r["Category"] == cat_filter]

    if not filtered:
        st.success("No questions match the selected filter.")
    else:
        for item in filtered:
            badge = (
                "✅ Correct"
                if item["Status"] == "Correct"
                else ("⚠️ Unanswered" if item["Status"] == "Unanswered" else "❌ Incorrect")
            )
            with st.expander(f"{badge} · [{item['Category']}] {item['Question']}"):
                if item.get("Code"):
                    st.code(item["Code"], language="python")
                st.write(f"**Topic:** {item['Topic']}  |  **Difficulty:** {item['Difficulty']}")
                st.write(f"**Your Answer:** {item['User Answer']}")
                st.write(f"**Correct Answer:** {item['Correct Answer']}")
                st.info(f"**Explanation:** {item['Explanation']}")


# ---------------------------------------------------------------------------
# Main App Router
# ---------------------------------------------------------------------------
def main() -> None:
    init_session_state()
    inject_custom_styles()
    render_sidebar()

    page = st.session_state.current_page
    if page == "Home Dashboard":
        render_home_page()
    elif page == "Python Fundamentals":
        render_quiz_page("Python Fundamentals", next_page="Logical Thinking")
    elif page == "Logical Thinking":
        render_quiz_page("Logical Thinking", next_page="Data Literacy")
    elif page == "Data Literacy":
        render_quiz_page("Data Literacy", next_page=None)
    elif page == "Results Dashboard":
        render_results_page()
    else:
        render_home_page()


if __name__ == "__main__":
    main()
