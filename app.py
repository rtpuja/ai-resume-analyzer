"""
AI Resume Analyzer — Streamlit Application
Upload a resume, get ATS score, improvement tips, and job match analysis.
"""

import streamlit as st
import plotly.graph_objects as go
from analyzer import ResumeAnalyzer
from resume_parser import ResumeParser
from config import APP_TITLE, APP_ICON

# ── Page config ─────────────────────────────────────────────────
st.set_page_config(page_title=APP_TITLE, page_icon=APP_ICON, layout="wide")

# ── Session state ───────────────────────────────────────────────
if "analyzer" not in st.session_state:
    st.session_state.analyzer = ResumeAnalyzer()
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "resume_text" not in st.session_state:
    st.session_state.resume_text = None


def create_gauge(value, title, color):
    """Create a Plotly gauge chart."""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={"text": title, "font": {"size": 18}},
        number={"suffix": "/100", "font": {"size": 36}},
        gauge={
            "axis": {"range": [0, 100], "tickwidth": 1},
            "bar": {"color": color},
            "bgcolor": "rgba(0,0,0,0)",
            "steps": [
                {"range": [0, 40], "color": "rgba(239,68,68,0.15)"},
                {"range": [40, 70], "color": "rgba(251,191,36,0.15)"},
                {"range": [70, 100], "color": "rgba(16,185,129,0.15)"},
            ],
            "threshold": {
                "line": {"color": color, "width": 3},
                "thickness": 0.8,
                "value": value,
            },
        },
    ))
    fig.update_layout(
        height=250,
        margin=dict(l=20, r=20, t=60, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "#e0e0e0"},
    )
    return fig


def create_radar(sections):
    """Create a radar chart for section scores."""
    labels = list(sections.keys())
    values = list(sections.values())
    values.append(values[0])  # close the polygon
    labels.append(labels[0])

    fig = go.Figure(go.Scatterpolar(
        r=values, theta=labels, fill="toself",
        fillcolor="rgba(16,185,129,0.2)",
        line={"color": "#10b981", "width": 2},
        marker={"size": 6, "color": "#10b981"},
    ))
    fig.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 100], gridcolor="#2e2e42"),
            angularaxis=dict(gridcolor="#2e2e42"),
        ),
        height=350,
        margin=dict(l=60, r=60, t=40, b=40),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "#e0e0e0"},
        showlegend=False,
    )
    return fig


def get_score_color(score):
    if score >= 70:
        return "#10b981"
    elif score >= 40:
        return "#f59e0b"
    return "#ef4444"


def get_score_label(score):
    if score >= 80:
        return "Excellent"
    elif score >= 70:
        return "Good"
    elif score >= 50:
        return "Needs Work"
    return "Poor"


# ── Sidebar ─────────────────────────────────────────────────────
with st.sidebar:
    st.header("📄 Upload Resume")
    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx"],
        help="Supports PDF and DOCX formats",
    )

    st.divider()
    st.header("💼 Job Description (Optional)")
    job_description = st.text_area(
        "Paste the job description",
        height=200,
        placeholder="Paste a job description here to get a match score and missing keywords analysis...",
    )

    st.divider()
    analyze_btn = st.button(
        "🔍 Analyze Resume",
        type="primary",
        use_container_width=True,
        disabled=not uploaded_file,
    )

    st.divider()
    st.markdown(
        "**How it works**\n\n"
        "1. Upload your resume (PDF/DOCX)\n"
        "2. Optionally paste a job description\n"
        "3. Click **Analyze Resume**\n"
        "4. Get your ATS score, tips & match score"
    )


# ── Analysis logic ──────────────────────────────────────────────
if analyze_btn and uploaded_file:
    with st.spinner("🔍 Parsing resume..."):
        parser = ResumeParser()
        resume_text = parser.parse(uploaded_file)
        st.session_state.resume_text = resume_text

    if not resume_text or len(resume_text.strip()) < 50:
        st.error("Could not extract enough text from the resume. Try a different file.")
    else:
        with st.spinner("🤖 Running AI analysis (this may take 10-15 seconds)..."):
            result = st.session_state.analyzer.full_analysis(
                resume_text=resume_text,
                job_description=job_description if job_description.strip() else None,
            )
            st.session_state.analysis_result = result


# ── Main content ────────────────────────────────────────────────
st.title(f"{APP_ICON} {APP_TITLE}")

result = st.session_state.analysis_result

if not result:
    st.info(
        "👋 **Welcome!** Upload your resume in the sidebar and click "
        "**Analyze Resume** to get started. Optionally paste a job description "
        "for a match score."
    )
    st.stop()

# ── Score gauges row ────────────────────────────────────────────
st.subheader("📊 Score Overview")
cols = st.columns(3 if result.get("job_match") else 2)

with cols[0]:
    ats = result["ats_score"]
    st.plotly_chart(
        create_gauge(ats, "ATS Score", get_score_color(ats)),
        use_container_width=True,
    )
    st.markdown(f"<p style='text-align:center;font-size:1.1rem'>{get_score_label(ats)}</p>", unsafe_allow_html=True)

with cols[1]:
    qual = result["quality_score"]
    st.plotly_chart(
        create_gauge(qual, "Content Quality", get_score_color(qual)),
        use_container_width=True,
    )
    st.markdown(f"<p style='text-align:center;font-size:1.1rem'>{get_score_label(qual)}</p>", unsafe_allow_html=True)

if result.get("job_match"):
    with cols[2]:
        jm = result["job_match"]["score"]
        st.plotly_chart(
            create_gauge(jm, "Job Match", get_score_color(jm)),
            use_container_width=True,
        )
        st.markdown(f"<p style='text-align:center;font-size:1.1rem'>{get_score_label(jm)}</p>", unsafe_allow_html=True)

# ── Section breakdown radar ─────────────────────────────────────
if result.get("sections"):
    st.subheader("📋 Section Breakdown")
    col_radar, col_list = st.columns([1, 1])
    with col_radar:
        st.plotly_chart(create_radar(result["sections"]), use_container_width=True)
    with col_list:
        for section, score in sorted(result["sections"].items(), key=lambda x: x[1]):
            color = get_score_color(score)
            st.markdown(
                f"**{section}** — "
                f"<span style='color:{color};font-weight:700'>{score}/100</span>",
                unsafe_allow_html=True,
            )
            st.progress(score / 100)

# ── Improvement suggestions ─────────────────────────────────────
st.subheader("💡 Improvement Suggestions")
for i, tip in enumerate(result.get("improvements", []), 1):
    priority = tip.get("priority", "medium")
    icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(priority, "🟡")
    with st.expander(f"{icon} {tip['title']}", expanded=(i <= 3)):
        st.markdown(tip["description"])
        if tip.get("example"):
            st.code(tip["example"], language="text")

# ── Job match details ───────────────────────────────────────────
if result.get("job_match"):
    st.subheader("🎯 Job Match Analysis")

    jm = result["job_match"]
    col_match, col_miss = st.columns(2)

    with col_match:
        st.markdown("**✅ Matching Skills**")
        for skill in jm.get("matching_skills", []):
            st.markdown(f"- {skill}")

    with col_miss:
        st.markdown("**❌ Missing Keywords**")
        for kw in jm.get("missing_keywords", []):
            st.markdown(f"- :red[{kw}]")

    if jm.get("suggestions"):
        st.markdown("**📝 How to Improve Your Match**")
        for s in jm["suggestions"]:
            st.markdown(f"- {s}")

# ── Export report ───────────────────────────────────────────────
st.divider()
report = f"""# Resume Analysis Report\n
## Scores
- **ATS Score:** {result['ats_score']}/100
- **Content Quality:** {result['quality_score']}/100
"""
if result.get("job_match"):
    report += f"- **Job Match:** {result['job_match']['score']}/100\n"

report += "\n## Section Scores\n"
for sec, sc in result.get("sections", {}).items():
    report += f"- {sec}: {sc}/100\n"

report += "\n## Improvement Suggestions\n"
for tip in result.get("improvements", []):
    report += f"### [{tip.get('priority','').upper()}] {tip['title']}\n{tip['description']}\n\n"

if result.get("job_match"):
    report += "\n## Job Match\n"
    report += f"**Matching:** {', '.join(result['job_match'].get('matching_skills', []))}\n\n"
    report += f"**Missing:** {', '.join(result['job_match'].get('missing_keywords', []))}\n"

st.download_button(
    "📥 Download Full Report (.md)",
    data=report,
    file_name="resume_analysis_report.md",
    mime="text/markdown",
    use_container_width=True,
)
