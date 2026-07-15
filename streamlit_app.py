from io import BytesIO
import hashlib

import streamlit as st

from app.workflows.meeting_workflow import MeetingWorkflow
from app.generators.mom_generator import MOMGenerator
from app.generators.word_generator import WordGenerator

st.set_page_config(
    page_title="AI Meeting Operations Assistant",
    page_icon="🤖",
    layout="wide",
)

# Cache the workflow execution to avoid reprocessing the same transcript
@st.cache_data
def process_meeting(transcript_text: str):
    """Process meeting transcript with caching."""
    workflow = MeetingWorkflow()
    analysis = workflow.execute(transcript_text)
    
    mom_generator = MOMGenerator()
    mom = mom_generator.generate(analysis)
    
    buffer = BytesIO()
    word_generator = WordGenerator()
    word_generator.generate(analysis, buffer)
    buffer.seek(0)
    
    return analysis, mom, buffer

# ------------------------------------------------------------------
# Custom styling (light theme)
# ------------------------------------------------------------------
st.markdown(
    """
    <style>
        .stApp {
            background-color: #ffffff;
        }

        .hero-box {
            padding: 2.2rem 2rem;
            border-radius: 18px;
            background: #f4f6fb;
            border: 1px solid #e2e5ec;
            margin-bottom: 1.6rem;
        }

        .hero-title {
            font-size: 2.1rem;
            font-weight: 800;
            color: #1a1c23;
            margin-bottom: 0.2rem;
        }

        .hero-sub {
            color: #4a4f5c;
            font-size: 1rem;
        }

        .section-card {
            padding: 1.4rem 1.5rem;
            border-radius: 14px;
            background: #f7f8fa;
            border: 1px solid #e2e5ec;
            margin-bottom: 1rem;
            color: #1a1c23;
        }

        .item-card {
            padding: 1rem 1.2rem;
            border-radius: 12px;
            background: #f0f1fb;
            border-left: 4px solid #6c63ff;
            margin-bottom: 0.8rem;
            color: #1a1c23;
        }

        .risk-card {
            padding: 1rem 1.2rem;
            border-radius: 12px;
            background: #fdf0f0;
            border-left: 4px solid #e5484d;
            margin-bottom: 0.8rem;
            color: #1a1c23;
        }

        .decision-card {
            padding: 0.9rem 1.2rem;
            border-radius: 12px;
            background: #eefaf3;
            border-left: 4px solid #2f9e5b;
            margin-bottom: 0.7rem;
            color: #1a1c23;
        }

        .calendar-card {
            padding: 1rem 1.2rem;
            border-radius: 12px;
            background: #eef4ff;
            border-left: 4px solid #3a7bfd;
            margin-bottom: 0.8rem;
            color: #1a1c23;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 10px 10px 0 0;
            padding: 10px 18px;
            background: #f4f6fb;
            color: #1a1c23;
        }

        div[data-testid="stMetric"] {
            background: #f7f8fa;
            border: 1px solid #e2e5ec;
            padding: 1rem;
            border-radius: 14px;
        }

        div[data-testid="stMetric"] label,
        div[data-testid="stMetric"] div {
            color: #1a1c23 !important;
        }

        h1, h2, h3, h4, h5, h6, p, li, span, label {
            color: #1a1c23;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# Hero header
# ------------------------------------------------------------------
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">🤖 AI Meeting Operations Assistant</div>
        <div class="hero-sub">Upload a Microsoft Teams meeting transcript and let AI turn it into structured, actionable Minutes of Meeting.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("📂 Upload")
    st.caption("Drop in a `.txt` transcript exported from Microsoft Teams.")

    uploaded_file = st.file_uploader(
        "Upload Transcript (.txt)",
        type=["txt"]
    )

    st.markdown("---")
    st.caption("💡 Tip: Longer transcripts may take a little longer to analyze.")

if uploaded_file:

    transcript = uploaded_file.read().decode("utf-8")

    with st.expander("📜 Preview Transcript"):
        st.text(transcript)

    analyze_clicked = st.button("🚀 Analyze Meeting", use_container_width=True, type="primary")

    if analyze_clicked:

        with st.spinner("🔎 Analyzing Meeting..."):
            analysis, mom, buffer = process_meeting(transcript)

        st.success("✅ Meeting analyzed successfully!")

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "🗂️ Meeting Type",
                analysis.meeting_type.meeting_type
            )

        with col2:

            st.metric(
                "🎯 Confidence",
                f"{analysis.meeting_type.confidence:.2f}"
            )

        st.markdown("### 🧭 Meeting Objective")
        st.info(analysis.summary.meeting_objective)

        sum_col1, sum_col2, sum_col3 = st.columns(3)

        with sum_col1:
            st.markdown("#### 📋 Executive Summary")
            st.markdown(
                f'<div class="section-card">{analysis.summary.executive_summary}</div>',
                unsafe_allow_html=True
            )

        with sum_col2:
            st.markdown("#### 🛠️ Technical Summary")
            st.markdown(
                f'<div class="section-card">{analysis.summary.technical_summary}</div>',
                unsafe_allow_html=True
            )

        with sum_col3:
            st.markdown("#### 💼 Business Summary")
            st.markdown(
                f'<div class="section-card">{analysis.summary.business_summary}</div>',
                unsafe_allow_html=True
            )

        st.divider()

        tab1, tab2, tab3, tab4, tab5 = st.tabs(
            [
                "✅ Action Items",
                "📌 Decisions",
                "⚠️ Risks",
                "🧩 Entities",
                "📅 Calendar"
            ]
        )

        with tab1:

            for item in analysis.action_items.action_items:

                st.markdown(
                    f"""
                    <div class="item-card">
                        <b>👤 Owner:</b> {item.owner}<br>
                        <b>📝 Task:</b> {item.task}<br>
                        <b>⏰ Deadline:</b> {item.deadline}<br>
                        <b>🔥 Priority:</b> {item.priority}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        with tab2:

            for decision in analysis.decisions.decisions:

                st.markdown(
                    f'<div class="decision-card">✔️ {decision.decision}</div>',
                    unsafe_allow_html=True
                )

        with tab3:

            for risk in analysis.risks.risks:

                st.markdown(
                    f"""
                    <div class="risk-card">
                        <b>⚠️ Risk:</b> {risk.risk}<br>
                        <b>📊 Severity:</b> {risk.severity}<br>
                        <b>🛡️ Mitigation:</b> {risk.mitigation}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        with tab4:

            c1, c2 = st.columns(2)

            with c1:

                st.markdown("##### 👥 People")
                st.write(analysis.entities.people)

                st.markdown("##### 💻 Applications")
                st.write(analysis.entities.applications)

            with c2:

                st.markdown("##### 🏷️ Topics")
                st.write(analysis.entities.topics)

                st.markdown("##### 🗓️ Dates")
                st.write(analysis.entities.dates)

        with tab5:

            for event in analysis.calendar_events.events:

                st.markdown(
                    f"""
                    <div class="calendar-card">
                        <b>📌 Title:</b> {event.title}<br>
                        <b>👤 Owner:</b> {event.owner}<br>
                        <b>📅 Date:</b> {event.date}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        st.divider()

        st.subheader("🧾 Generated Minutes of Meeting")

        with st.container():
            st.markdown(mom)

        st.download_button(
            label="📄 Download MOM (Word)",
            data=buffer,
            file_name="Minutes_of_Meeting.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True
        )

else:

    st.markdown(
        """
        <div class="section-card" style="text-align:center; padding: 3rem 1.5rem;">
            <h3>👋 Get started</h3>
            <p style="color:#4a4f5c;">Upload a Teams transcript from the sidebar to generate an AI-powered Minutes of Meeting.</p>
        </div>
        """,
        unsafe_allow_html=True
    )