
import streamlit as st
import pandas as pd
import plotly.express as px
from modules.ai_insights import generate_ai_insights
from modules.skill_matcher import match_skills

from modules.analytics import (
    get_kpis,
    get_top_roles,
    get_top_locations,
    get_top_skills,
    get_salary_by_role,
    get_experience_distribution,
    filter_jobs
)

# PAGE CONFIGURATION
st.set_page_config(
    page_title="JobPulse AI | Hiring Intelligence",
    page_icon="📊",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #ffffff;
}
[data-testid="stSidebar"] {
    background-color: #111b2e;
}
.block-container {
    padding-top: 2rem;
}
.metric-card {
    background: linear-gradient(135deg, #17243b, #1c2e49);
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #293d5c;
}
.metric-title {
    color: #9caec7;
    font-size: 14px;
}
.metric-value {
    font-size: 27px;
    font-weight: 700;
    color: #ffffff;
}
.section-title {
    font-size: 21px;
    font-weight: 650;
    color: #ffffff;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)


# LOAD DATA
@st.cache_data
def load_data():
    return pd.read_csv("data/jobs.csv")

df = load_data()


# SIDEBAR
st.sidebar.title("⚡ JobPulse AI")
st.sidebar.caption("India Hiring Intelligence")

st.sidebar.markdown("---")

st.sidebar.subheader("Filter Job Market")

role = st.sidebar.selectbox(
    "Job Role",
    ["All"] + sorted(df["job_title"].unique().tolist())
)

location = st.sidebar.selectbox(
    "Location",
    ["All"] + sorted(df["location"].unique().tolist())
)

experience = st.sidebar.selectbox(
    "Experience",
    ["All"] + sorted(df["experience"].unique().tolist())
)

filtered_df = filter_jobs(
    df,
    role,
    location,
    experience
)


# HEADER
st.title("⚡ JobPulse AI")
st.caption("India's Interactive Hiring & Career Intelligence Platform")

st.markdown(
    "Explore hiring patterns, salary benchmarks, "
    "in-demand skills and employment opportunities."
)

st.markdown("---")


# KPI SECTION
kpis = get_kpis(filtered_df)

c1, c2, c3, c4 = st.columns(4)

metrics = [
    ("Total Job Listings", f"{kpis['total_jobs']:,}"),
    ("Average Salary", f"₹{kpis['average_salary']} LPA"),
    ("Top Hiring Location", kpis["top_location"]),
    ("Top Hiring Role", kpis["top_role"])
]

for col, (label, value) in zip([c1, c2, c3, c4], metrics):
    with col:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("<br>", unsafe_allow_html=True)


# MAIN TABS
overview, skills, jobs, advisor, matcher = st.tabs([
    "📊 Market Overview",
    "🎯 Skill Intelligence",
    "💼 Job Explorer",
    "🤖 AI Career Advisor",
    "🚀 Skill Matcher"
])


# MARKET OVERVIEW
with overview:

    left, right = st.columns(2)

    with left:
        st.markdown("### Hiring by Job Role")

        role_data = get_top_roles(filtered_df)

        fig = px.bar(
            role_data,
            x="Job Role",
            y="Job Count",
            color="Job Count",
            template="plotly_dark",
            color_continuous_scale="Teal"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("### Hiring by Location")

        location_data = get_top_locations(filtered_df).head(8)

        fig = px.pie(
            location_data,
            names="Location",
            values="Job Count",
            hole=0.55,
            template="plotly_dark"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)

    with left:
        st.markdown("### Salary Benchmark by Role")

        salary_data = get_salary_by_role(filtered_df)

        fig = px.bar(
            salary_data,
            x="job_title",
            y="average_salary_lpa",
            color="average_salary_lpa",
            template="plotly_dark",
            color_continuous_scale="Viridis"
        )

        fig.update_layout(
            xaxis_title="Job Role",
            yaxis_title="Average Salary (LPA)",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("### Experience Distribution")

        experience_data = get_experience_distribution(filtered_df)

        fig = px.bar(
            experience_data,
            x="Experience",
            y="Job Listings",
            color="Experience",
            template="plotly_dark"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)


# SKILL INTELLIGENCE
with skills:

    st.markdown("### Most In-Demand Skills")

    skill_data = get_top_skills(filtered_df)

    fig = px.bar(
        skill_data,
        x="Demand",
        y="Skill",
        orientation="h",
        color="Demand",
        template="plotly_dark",
        color_continuous_scale="Teal"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        skill_data,
        use_container_width=True,
        hide_index=True
    )


# JOB EXPLORER
with jobs:

    st.markdown("### Explore Job Listings")

    search = st.text_input(
        "Search company or job title"
    )

    display_df = filtered_df.copy()

    if search:
        display_df = display_df[
            display_df["company"].str.contains(
                search, case=False, na=False
            ) |
            display_df["job_title"].str.contains(
                search, case=False, na=False
            )
        ]

    st.caption(f"{len(display_df)} listings found")

    st.dataframe(
        display_df.sort_values(
            "posting_date",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

with advisor:

    st.markdown("### 🤖 Ask JobPulse AI")

    question = st.text_area(
        "Ask anything about the job market",
        placeholder="Which skills should I learn for a Data Analyst role?"
    )

    if st.button("Generate AI Insights"):

        if question.strip():

            with st.spinner("Analyzing job market..."):

                answer = generate_ai_insights(
                    filtered_df,
                    question
                )

            st.markdown("### AI Analysis")
            st.write(answer)

        else:
            st.warning("Please enter a question.")

with matcher:

    st.markdown("### 🚀 Your Personal Job Match")

    st.write(
        "Enter your existing skills to discover "
        "matching job opportunities."
    )

    user_input = st.text_input(
        "Your Skills",
        placeholder="Python, SQL, Excel, Power BI"
    )

    if st.button("Find Matching Jobs"):

        if user_input.strip():

            user_skills = user_input.split(",")

            results = match_skills(
                user_skills,
                filtered_df
            )

            st.markdown("### Your Best Matches")

            st.dataframe(
                results.head(10),
                use_container_width=True,
                hide_index=True
            )

            if not results.empty:

                best_match = results.iloc[0]

                st.metric(
                    "Best Match Score",
                    f"{best_match['Match Score']}%"
                )

                st.write(
                    "**Recommended Skills to Learn:**",
                    best_match["Missing Skills"] or "No missing skills"
                )

        else:
            st.warning("Please enter your skills.")

# FOOTER
st.markdown("---")
st.caption(
    "JobPulse AI | Built with Python, Streamlit, Pandas & Plotly "
    "| Demonstration dataset: synthetic job listings"
)
