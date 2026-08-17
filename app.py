import json
import streamlit as st
from analyzer import analyze_company
from outreach import generate_outreach

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="SalesIQ — AI Intelligence Platform",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# CUSTOM CSS & STYLING
# ============================================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

:root {
    --bg-main: #f8fafc;
    --primary: #6366f1;
    --primary-hover: #4f46e5;
    --primary-light: #eef2ff;
    --text-dark: #0f172a;
    --text-muted: #64748b;
    --border-color: #e2e8f0;
    --card-bg: #ffffff;
    --shadow-sm: 0 1px 3px rgba(0,0,0,0.05);
    --shadow-md: 0 10px 25px -5px rgba(0,0,0,0.05);
}

* { font-family: 'Inter', -apple-system, sans-serif; }
.stApp { background-color: var(--bg-main); color: var(--text-dark); }
.block-container { max-width: 1140px; padding-top: 2rem; padding-bottom: 4rem; }

#MainMenu, header, footer { visibility: hidden; }

/* Navbar */
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.75rem 0 1.5rem 0;
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 2rem;
}
.logo { display: flex; align-items: center; gap: 12px; }
.logo-icon {
    width: 40px; height: 40px; border-radius: 12px;
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white; display: flex; align-items: center; justify-content: center;
    font-size: 20px; font-weight: 800; box-shadow: 0 4px 12px rgba(99, 102, 241, 0.35);
}
.logo-name { font-family: 'Plus Jakarta Sans', sans-serif; font-size: 22px; font-weight: 800; color: var(--text-dark); }
.logo-name span { color: var(--primary); }
.nav-badge {
    background: var(--primary-light); border: 1px solid #c7d2fe; color: var(--primary);
    border-radius: 20px; padding: 6px 14px; font-size: 11px; font-weight: 700;
}

/* Hero */
.hero { text-align: center; padding: 0.5rem 0 2.5rem 0; }
.hero-badge {
    display: inline-flex; align-items: center; gap: 6px; background: #f1f5f9;
    border: 1px solid var(--border-color); color: var(--text-muted); border-radius: 30px;
    padding: 6px 16px; font-size: 12px; font-weight: 600; margin-bottom: 1rem;
}
.hero-title {
    font-family: 'Plus Jakarta Sans', sans-serif; font-size: 44px; line-height: 1.15;
    font-weight: 800; color: var(--text-dark); letter-spacing: -1.2px;
}
.hero-title span { background: linear-gradient(135deg, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.hero-description { max-width: 620px; margin: 0.8rem auto 0 auto; color: var(--text-muted); font-size: 15px; line-height: 1.6; }

/* Custom Cards */
.custom-card {
    background: var(--card-bg); border: 1px solid var(--border-color);
    border-radius: 14px; padding: 20px; box-shadow: var(--shadow-sm);
}

.section-header { margin: 2rem 0 1rem 0; }
.section-title { font-family: 'Plus Jakarta Sans', sans-serif; color: var(--text-dark); font-size: 19px; font-weight: 700; }
.section-subtitle { color: var(--text-muted); font-size: 13px; margin-top: 2px; }

/* Inputs & Buttons */
.stTextInput label, .stTextArea label { color: #334155 !important; font-size: 11px !important; font-weight: 700 !important; text-transform: uppercase; }
.stTextInput input, .stTextArea textarea { background-color: #ffffff !important; border: 1px solid var(--border-color) !important; border-radius: 10px !important; }

/* Metric Cards */
.metric-card {
    background: var(--card-bg); border: 1px solid var(--border-color);
    border-radius: 14px; padding: 18px; text-align: center; box-shadow: var(--shadow-sm);
}
.metric-label { color: var(--text-muted); font-size: 11px; font-weight: 700; text-transform: uppercase; }
.metric-value { color: var(--text-dark); font-family: 'Plus Jakarta Sans', sans-serif; font-size: 30px; font-weight: 800; margin-top: 4px; }

/* Dynamic Status Badges */
.badge-tier-high { background: #dcfce7; color: #15803d; border: 1px solid #bbf7d0; padding: 4px 12px; border-radius: 20px; font-size: 14px; font-weight: 700; display: inline-block; }
.badge-tier-med { background: #fef9c3; color: #a16207; border: 1px solid #fef08a; padding: 4px 12px; border-radius: 20px; font-size: 14px; font-weight: 700; display: inline-block; }
.badge-tier-low { background: #fee2e2; color: #b91c1c; border: 1px solid #fca5a5; padding: 4px 12px; border-radius: 20px; font-size: 14px; font-weight: 700; display: inline-block; }

/* Solution Box */
.solution-box { background: linear-gradient(135deg, #f5f3ff, #eef2ff); border: 1px solid #c7d2fe; border-radius: 16px; padding: 22px; margin-top: 1rem; }
.solution-badge { color: var(--primary); font-size: 11px; font-weight: 800; letter-spacing: 0.8px; }
.solution-title { color: var(--text-dark); font-family: 'Plus Jakarta Sans', sans-serif; font-size: 19px; font-weight: 800; margin-top: 4px; }
.solution-desc { color: #475569; font-size: 14px; line-height: 1.5; margin-top: 6px; }

/* Question Cards */
.q-card { background: white; border: 1px solid var(--border-color); border-radius: 10px; padding: 12px 16px; margin-bottom: 8px; }
.q-label { color: var(--primary); font-size: 10px; font-weight: 800; }
.q-text { color: #334155; font-size: 13.5px; font-weight: 500; margin-top: 2px; }

.footer { text-align: center; color: var(--text-muted); font-size: 12px; padding-top: 3rem; border-top: 1px solid var(--border-color); margin-top: 4rem; }
</style>
""",
    unsafe_allow_html=True,
)

# ============================================================
# INITIALIZE SESSION STATE & CALLBACKS
# ============================================================

defaults = {
    "analysis": None,
    "outreach": None,
    "company_name": "",
    "industry": "",
    "company_size": "",
    "current_software": "",
    "website": "",
    "business_problem": "",
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def load_demo_data():
    st.session_state.company_name = "Apex Pharma Distributors"
    st.session_state.industry = "Pharmaceutical Distribution"
    st.session_state.company_size = "250 employees"
    st.session_state.current_software = "SAP ERP"
    st.session_state.website = "apexpharma.example.com"
    st.session_state.business_problem = (
        "Manual order reconciliation, repetitive buyer queries, and sluggish order processing bottlenecks."
    )


def reset_form():
    for key in defaults:
        st.session_state[key] = defaults[key]


# ============================================================
# NAVBAR & HERO
# ============================================================

st.markdown(
    """
<div class="navbar">
    <div class="logo">
        <div class="logo-icon">✦</div>
        <div class="logo-name">Sales<span>IQ</span></div>
    </div>
    <div class="nav-badge">ENTERPRISE INTELLIGENCE ENGINE</div>
</div>

<div class="hero">
    <div class="hero-badge">✦ AI-POWERED PROSPECTING</div>
    <div class="hero-title">Turn raw data into<br><span>actionable sales intelligence.</span></div>
    <div class="hero-description">
        Qualify enterprise prospects, compute qualification fit scores, and synthesize personalized multi-channel outreach campaigns in seconds.
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# ============================================================
# INPUT FORM
# ============================================================

st.markdown(
    """
<div class="section-header">
    <div class="section-title">Target Company Profile</div>
    <div class="section-subtitle">Enter key company metrics to calculate ICP fit scores and identify automation targets.</div>
</div>
""",
    unsafe_allow_html=True,
)

with st.container():
    col1, col2 = st.columns(2)

    with col1:
        st.text_input("Company Name *", key="company_name", placeholder="e.g. Apex Pharma Distributors")
        st.text_input("Industry *", key="industry", placeholder="e.g. Pharmaceutical Distribution")
        st.text_input("Company Size", key="company_size", placeholder="e.g. 250 employees")

    with col2:
        st.text_input("Current ERP / Tech Stack", key="current_software", placeholder="e.g. SAP ERP, Oracle")
        st.text_input("Website Domain", key="website", placeholder="e.g. apexpharma.com")
        st.text_area("Known Operational Friction", key="business_problem", placeholder="e.g. Manual inventory tracking bottlenecks...", height=95)

btn_col1, btn_col2, btn_col3, _ = st.columns([1.5, 1.2, 1, 2])

with btn_col1:
    analyze_button = st.button("✦ Analyze Prospect", type="primary", use_container_width=True)

with btn_col2:
    st.button("Load Demo Target", use_container_width=True, on_click=load_demo_data)

with btn_col3:
    st.button("Clear Form", use_container_width=True, on_click=reset_form)

# ============================================================
# ANALYSIS LOGIC & RENDERING
# ============================================================

if analyze_button:
    if not st.session_state.company_name or not st.session_state.industry:
        st.warning("⚠️ Please fill in at least the Company Name and Industry fields.")
    else:
        with st.spinner("Analyzing target company & computing ICP match..."):
            try:
                result = analyze_company(
                    company_name=st.session_state.company_name,
                    industry=st.session_state.industry,
                    company_size=st.session_state.company_size,
                    current_software=st.session_state.current_software,
                    business_problem=st.session_state.business_problem,
                    website=st.session_state.website,
                )
                st.session_state.analysis = result
                st.session_state.outreach = None
            except Exception as e:
                st.error(f"Analysis failed: {e}")

analysis = st.session_state.analysis

if analysis:
    st.markdown("<hr style='margin: 2.5rem 0; border: none; border-top: 1px solid var(--border-color);'>", unsafe_allow_html=True)

    score = analysis.get("icp_score", 0)
    fit = str(analysis.get("icp_fit", "UNKNOWN")).upper()
    opportunities = analysis.get("automation_opportunities", [])

    # Badge style picker
    tier_class = "badge-tier-high" if "HIGH" in fit or score >= 75 else ("badge-tier-med" if "MEDIUM" in fit or score >= 50 else "badge-tier-low")

    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(
            f"""
        <div class="metric-card">
            <div class="metric-label">ICP FIT SCORE</div>
            <div class="metric-value">{score}<span style="font-size: 15px; color: var(--text-muted);">/100</span></div>
        </div>""",
            unsafe_allow_html=True,
        )

    with m2:
        st.markdown(
            f"""
        <div class="metric-card">
            <div class="metric-label" style="margin-bottom: 6px;">QUALIFICATION TIER</div>
            <div class="{tier_class}">{fit}</div>
        </div>""",
            unsafe_allow_html=True,
        )

    with m3:
        st.markdown(
            f"""
        <div class="metric-card">
            <div class="metric-label">AUTOMATION TARGETS</div>
            <div class="metric-value">{len(opportunities)}</div>
        </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Pain Points & Opportunities Grid
    p_col, a_col = st.columns(2)

    with p_col:
        st.markdown("""<div class="section-title">⚠ Identified Friction Points</div>""", unsafe_allow_html=True)
        pain_points = analysis.get("pain_points", [])
        if pain_points:
            for item in pain_points:
                st.markdown(
                    f"""
                <div class="custom-card" style="margin-bottom: 10px;">
                    <div style="font-weight: 700; font-size: 13.5px; color: #1e293b;">{item.get('title', 'Pain Point')}</div>
                    <div style="font-size: 13px; color: var(--text-muted); margin-top: 4px; line-height: 1.4;">{item.get('description', '')}</div>
                </div>""",
                    unsafe_allow_html=True,
                )
        else:
            st.info("No specific friction points flagged.")

    with a_col:
        st.markdown("""<div class="section-title">⚡ Automation Opportunities</div>""", unsafe_allow_html=True)
        if opportunities:
            for item in opportunities:
                st.markdown(
                    f"""
                <div class="custom-card" style="margin-bottom: 10px;">
                    <div style="font-weight: 700; font-size: 13.5px; color: #1e293b;">{item.get('title', 'Opportunity')}</div>
                    <div style="font-size: 13px; color: var(--text-muted); margin-top: 4px; line-height: 1.4;">{item.get('description', '')}</div>
                </div>""",
                    unsafe_allow_html=True,
                )
        else:
            st.info("No explicit automation targets identified.")

    # Recommended Solution
    solution = analysis.get("recommended_solution", {})
    st.markdown(
        f"""
    <div class="solution-box">
        <div class="solution-badge">STRATEGIC SOLUTION ANGLE</div>
        <div class="solution-title">{solution.get('name', 'N/A')}</div>
        <div class="solution-desc">{solution.get('reason', '')}</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # Discovery Questions
    questions = analysis.get("discovery_questions", [])
    if questions:
        st.markdown(
            """
        <div class="section-header" style="margin-top: 2rem;">
            <div class="section-title">Discovery Call Framework</div>
            <div class="section-subtitle">Targeted questions for initial sales discovery interviews.</div>
        </div>""",
            unsafe_allow_html=True,
        )

        for i, q in enumerate(questions, start=1):
            st.markdown(
                f"""
            <div class="q-card">
                <div class="q-label">QUESTION {i:02d}</div>
                <div class="q-text">{q}</div>
            </div>""",
                unsafe_allow_html=True,
            )

    # JSON Export for Portfolio Demonstration
    with st.expander("🛠 Developer View: Export Raw Intelligence JSON"):
        st.json(analysis)
        st.download_button(
            label="Download Intelligence Report (.json)",
            data=json.dumps(analysis, indent=2),
            file_name=f"{st.session_state.company_name.lower().replace(' ', '_')}_analysis.json",
            mime="application/json",
        )

    # ============================================================
    # GENERATE OUTREACH SECTION
    # ============================================================

    st.markdown("<hr style='margin: 2.5rem 0; border: none; border-top: 1px solid var(--border-color);'>", unsafe_allow_html=True)
    st.markdown(
        """
    <div class="section-header">
        <div class="section-title">Outreach Generation</div>
        <div class="section-subtitle">Draft hyper-personalized email sequences and InMail messages based on analysis.</div>
    </div>""",
        unsafe_allow_html=True,
    )

    if st.button("✉ Generate Personalized Messaging Sequence", type="primary"):
        with st.spinner("Synthesizing multi-channel outreach sequence..."):
            try:
                outreach_res = generate_outreach(
                    company_name=st.session_state.company_name,
                    industry=st.session_state.industry,
                    company_size=st.session_state.company_size,
                    analysis=analysis,
                )
                st.session_state.outreach = outreach_res
            except Exception as e:
                st.error(f"Failed to generate messaging: {e}")

# ============================================================
# DISPLAY OUTREACH RESULTS
# ============================================================

outreach = st.session_state.outreach

if outreach:
    email = outreach.get("email", {})
    linkedin = outreach.get("linkedin", "")

    o_col1, o_col2 = st.columns(2)

    with o_col1:
        st.subheader("Cold Email Sequence")
        st.text_input("Subject Line", value=email.get("subject", ""), key="outreach_subject")
        st.text_area("Email Body", value=email.get("body", ""), height=220, key="outreach_body")
        
        # Easy Copy Block
        st.markdown("**Copy Email Raw Text**")
        st.code(f"Subject: {email.get('subject', '')}\n\n{email.get('body', '')}", language="markdown")

    with o_col2:
        st.subheader("LinkedIn InMail Touchpoint")
        st.text_area("Connection Message", value=linkedin, height=270, key="outreach_linkedin")
        
        # Easy Copy Block
        st.markdown("**Copy LinkedIn Message Raw Text**")
        st.code(linkedin, language="markdown")

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
<div class="footer">
    <b>SalesIQ Assistant</b> · Enterprise Sales Intelligence Engine<br>
    Built with Python, Streamlit, and Gemini API
</div>""",
    unsafe_allow_html=True,
)