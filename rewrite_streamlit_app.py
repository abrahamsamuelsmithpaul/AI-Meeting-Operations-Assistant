from pathlib import Path

content = '''from io import BytesIO

import streamlit as st

from app.workflows.meeting_workflow import MeetingWorkflow
from app.generators.mom_generator import MOMGenerator
from app.generators.word_generator import WordGenerator

st.set_page_config(
    page_title="AI Meeting Operations Assistant",
    page_icon="🤖",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background-color: #eff2f7;
        }

        .upload-panel {
            border-radius: 24px;
            background: #ffffff;
            border: 1px solid #e2e8f0;
            padding: 28px;
            box-shadow: 0 20px 60px rgba(15, 23, 42, 0.06);
        }

        .upload-box {
            border: 2px dashed #cbd5e1;
            border-radius: 20px;
            padding: 36px 24px;
            text-align: center;
            background: #f8fafc;
            color: #475569;
            margin-bottom: 1.5rem;
        }

        .upload-box:hover {
            border-color: #6366f1;
        }

        .dashboard-hero {
            border-radius: 24px;
            background: #ffffff;
            padding: 28px;
            margin-bottom: 24px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 20px 60px rgba(15, 23, 42, 0.05);
        }

        .metric-card {
            border-radius: 20px;
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            padding: 22px;
            min-height: 120px;
        }

        .metric-card h4 {
            margin: 0;
            color: #64748b;
            font-size: 0.95rem;
            font-weight: 700;
        }

        .metric-card p {
            margin: 0.8rem 0 0;
            font-size: 2rem;
            font-weight: 800;
            color: #0f172a;
        }

        .section-card {
            border-radius: 20px;
            background: #ffffff;
            border: 1px solid #e2e8f0;
            padding: 22px;
            margin-bottom: 1rem;
        }

        .tab-card {
            border-radius: 20px;
            background: #ffffff;
            border: 1px solid #e2e8f0;
            padding: 20px;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 14px 14px 0 0;
            padding: 10px 18px;
            background: #f8fafc;
            color: #0f172a;
        }

        .stButton>button {
            border-radius: 14px;
            padding: 0.9rem 1.2rem;
        }

        .stFileUploader {
            width: 100%;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

analysis = None
transcript = None
mom = None
buffer = None

col_left, col_right = st.columns([1, 2], gap="large")

with col_left:
    st.markdown(
        """
        <div class="upload-panel">
            <h2 style="margin-bottom: 0.4rem;">Upload</h2>
            <p style="color: #64748b; margin-top: 0;">Drop in a .txt transcript.</p>
            <div class="upload-box">
                <strong style="font-size: 1.1rem;">transcript.txt</strong>
                <p style="margin-top: 0.75rem; color: #94a3b8;">Drag and drop your Teams transcript file here.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader("", type=["txt"], label_visibility="collapsed")
    st.caption("Tip: longer transcripts take a bit longer.")

    if uploaded_file:
        transcript = uploaded_file.read().decode("utf-8")
        st.markdown("### Transcript preview")
        st.code(transcript[:1200] + ("..." if len(transcript) > 1200 else ""))

        if st.button("🚀 Analyze Meeting", use_container_width=True, type="primary"):
            with st.spinner("Analyzing meeting..."):
                workflow = MeetingWorkflow()
                analysis = workflow.execute(transcript)
                mom_generator = MOMGenerator()
                mom = mom_generator.generate(analysis)
                buffer = BytesIO()
                word_generator = WordGenerator()
                word_generator.generate(analysis, buffer)
                buffer.seek(0)

            st.success("Analysis completed successfully!")
            st.markdown("---")
            st.markdown("### Download")
            st.download_button(
                label="📄 Download MOM (Word)",
                data=buffer,
                file_name="Minutes_of_Meeting.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                use_container_width=True,
            )
            st.download_button(
                label="📥 Download JSON",
                data=analysis.model_dump_json(indent=4),
                file_name="meeting_analysis.json",
                mime="application/json",
                use_container_width=True,
            )

with col_right:
    st.markdown(
        """
        <div class="dashboard-hero">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 20px; flex-wrap: wrap;">
                <div>
                    <h1 style="margin: 0; font-size: 2rem;">AI meeting operations assistant</h1>
                    <p style="margin: 0.85rem 0 0; color: #475569; max-width: 680px;">Turns a Teams transcript into structured minutes of meeting.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if analysis is not None:
        st.markdown(
            f"""
            <div class="section-card">
                <div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px;">
                    <div class="metric-card">
                        <h4>Meeting type</h4>
                        <p>{analysis.meeting_type.meeting_type}</p>
                    </div>
                    <div class="metric-card">
                        <h4>Confidence</h4>
                        <p>{analysis.meeting_type.confidence:.2f}</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div class='section-card'>", unsafe_allow_html=True)
        st.markdown("<h3>Meeting objective</h3>", unsafe_allow_html=True)
        st.write(analysis.summary.meeting_objective)
        st.markdown("</div>", unsafe_allow_html=True)

        sum_col1, sum_col2, sum_col3 = st.columns(3)
        with sum_col1:
            st.markdown("#### Executive Summary")
            st.markdown(f"<div class='section-card'>{analysis.summary.executive_summary}</div>", unsafe_allow_html=True)
        with sum_col2:
            st.markdown("#### Technical Summary")
            st.markdown(f"<div class='section-card'>{analysis.summary.technical_summary}</div>", unsafe_allow_html=True)
        with sum_col3:
            st.markdown("#### Business Summary")
            st.markdown(f"<div class='section-card'>{analysis.summary.business_summary}</div>", unsafe_allow_html=True)

        st.divider()

        tab1, tab2, tab3, tab4, tab5 = st.tabs(
            ["Action items", "Decisions", "Risks", "Entities", "Calendar"]
        )

        with tab1:
            st.markdown("<div class='tab-card'>", unsafe_allow_html=True)
            for item in analysis.action_items.action_items:
                st.markdown(
                    f"**Owner:** {item.owner}  \n**Task:** {item.task}  \n**Deadline:** {item.deadline}  \n**Priority:** {item.priority}")
                st.write("---")
            st.markdown("</div>", unsafe_allow_html=True)

        with tab2:
            st.markdown("<div class='tab-card'>", unsafe_allow_html=True)
            for item in analysis.decisions.decisions:
                st.markdown(f"**Decision:** {item.decision}  \n**Reason:** {item.reason}")
                st.write("---")
            st.markdown("</div>", unsafe_allow_html=True)

        with tab3:
            st.markdown("<div class='tab-card'>", unsafe_allow_html=True)
            for item in analysis.risks.risks:
                st.markdown(
                    f"**Risk:** {item.risk}  \n**Severity:** {item.severity}  \n**Mitigation:** {item.mitigation}")
                st.write("---")
            st.markdown("</div>", unsafe_allow_html=True)

        with tab4:
            st.markdown("<div class='tab-card'>", unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("##### People")
                st.write(analysis.entities.people)
                st.markdown("##### Applications")
                st.write(analysis.entities.applications)
            with c2:
                st.markdown("##### Topics")
                st.write(analysis.entities.topics)
                st.markdown("##### Dates")
                st.write(analysis.entities.dates)
            st.markdown("</div>", unsafe_allow_html=True)

        with tab5:
            st.markdown("<div class='tab-card'>", unsafe_allow_html=True)
            for event in analysis.calendar_events.events:
                st.markdown(f"**Title:** {event.title}  \n**Owner:** {event.owner}  \n**Date:** {event.date}")
                st.write("---")
            st.markdown("</div>", unsafe_allow_html=True)

        st.divider()
        st.subheader("AI Generated Minutes of Meeting")
        st.markdown(mom)
    else:
        st.markdown(
            """
            <div class="section-card">
                <h3>Welcome</h3>
                <p>Upload a transcript on the left to begin analysis and generate structured meeting minutes.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
'''

path = Path('streamlit_app.py')
path.write_text(content, encoding='utf-8')
