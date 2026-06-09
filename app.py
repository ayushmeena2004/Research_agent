import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Research Multi-Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0D0F14;
    color: #E8EAF0;
}

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 3rem 4rem; max-width: 1100px; }

/* ── Hero header ── */
.hero {
    margin-bottom: 2.5rem;
}
.hero-eyebrow {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #5B7FFF;
    margin-bottom: 0.5rem;
}
.hero-title {
    font-size: 2.4rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    color: #F0F2FA;
    line-height: 1.15;
    margin: 0;
}
.hero-title span {
    color: #5B7FFF;
}
.hero-subtitle {
    margin-top: 0.6rem;
    font-size: 0.95rem;
    color: #7A8099;
    font-weight: 400;
    line-height: 1.6;
}

/* ── Input card ── */
.input-card {
    background: #161820;
    border: 1px solid #252836;
    border-radius: 12px;
    padding: 1.8rem 2rem;
    margin-bottom: 2rem;
}

/* ── Streamlit input override ── */
.stTextInput > div > div > input {
    background: #0D0F14 !important;
    border: 1px solid #2A2E42 !important;
    border-radius: 8px !important;
    color: #E8EAF0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
    padding: 0.7rem 1rem !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: #5B7FFF !important;
    box-shadow: 0 0 0 3px rgba(91,127,255,0.15) !important;
}

/* ── Button ── */
.stButton > button {
    background: #5B7FFF !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 1.8rem !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.01em !important;
    font-family: 'Inter', sans-serif !important;
    cursor: pointer !important;
    transition: background 0.2s, transform 0.1s !important;
}
.stButton > button:hover {
    background: #4A6EEE !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Pipeline steps ── */
.pipeline-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    margin-bottom: 2rem;
}
.step-card {
    background: #161820;
    border: 1px solid #252836;
    border-radius: 10px;
    padding: 1.1rem 1.2rem;
    position: relative;
    transition: border-color 0.3s;
}
.step-card.active  { border-color: #5B7FFF; background: #191D2E; }
.step-card.done    { border-color: #22C984; background: #131D1A; }
.step-card.pending { opacity: 0.45; }

.step-num {
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 0.35rem;
}
.step-card.active  .step-num { color: #5B7FFF; }
.step-card.done    .step-num { color: #22C984; }
.step-card.pending .step-num { color: #4A5068; }

.step-icon { font-size: 1.3rem; margin-bottom: 0.4rem; }
.step-name {
    font-size: 0.82rem;
    font-weight: 600;
    color: #C8CCDD;
    margin-bottom: 0.2rem;
}
.step-desc {
    font-size: 0.72rem;
    color: #555B78;
    line-height: 1.5;
}

/* ── Results ── */
.result-section {
    background: #161820;
    border: 1px solid #252836;
    border-radius: 12px;
    margin-bottom: 1.2rem;
    overflow: hidden;
}
.result-header {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    padding: 0.9rem 1.4rem;
    background: #1A1D29;
    border-bottom: 1px solid #252836;
}
.result-badge {
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.2rem 0.6rem;
    border-radius: 4px;
    background: #22303E;
    color: #5B7FFF;
}
.result-badge.green  { background: #1A2E24; color: #22C984; }
.result-badge.yellow { background: #2B2718; color: #F5C542; }
.result-badge.red    { background: #2B1B1B; color: #FF6B6B; }

.result-title {
    font-size: 0.88rem;
    font-weight: 600;
    color: #D0D4E8;
}
.result-body {
    padding: 1.2rem 1.4rem;
    font-size: 0.87rem;
    color: #9CA3BF;
    line-height: 1.75;
    white-space: pre-wrap;
    font-family: 'Inter', sans-serif;
    max-height: 380px;
    overflow-y: auto;
}
.result-body::-webkit-scrollbar { width: 4px; }
.result-body::-webkit-scrollbar-track { background: transparent; }
.result-body::-webkit-scrollbar-thumb { background: #2A2E42; border-radius: 4px; }

.report-body {
    padding: 1.4rem 1.6rem;
    font-size: 0.9rem;
    color: #C8CCDD;
    line-height: 1.85;
    white-space: pre-wrap;
    font-family: 'Inter', sans-serif;
    max-height: 520px;
    overflow-y: auto;
}

/* ── Status bar ── */
.status-bar {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    font-size: 0.8rem;
    color: #5B7FFF;
    margin-bottom: 1.5rem;
    font-weight: 500;
}
.status-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: #5B7FFF;
    animation: pulse 1.4s ease-in-out infinite;
}
@keyframes pulse {
    0%,100% { opacity:1; transform:scale(1); }
    50%      { opacity:0.4; transform:scale(0.75); }
}

/* ── Divider ── */
.section-divider {
    border: none;
    border-top: 1px solid #1E2130;
    margin: 2rem 0;
}

/* ── Error ── */
.error-box {
    background: #1E1418;
    border: 1px solid #6B2D2D;
    border-radius: 10px;
    padding: 1.1rem 1.4rem;
    color: #FF8080;
    font-size: 0.87rem;
}
</style>
""", unsafe_allow_html=True)

# ── Session state init ─────────────────────────────────────────────────────
if "results" not in st.session_state:
    st.session_state.results = None
if "running" not in st.session_state:
    st.session_state.running = False
if "current_step" not in st.session_state:
    st.session_state.current_step = -1
if "error" not in st.session_state:
    st.session_state.error = None

# ── Hero ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-eyebrow">Multi-Agent Research System</div>
  <h1 class="hero-title">Deep Research,<br><span>Automated.</span></h1>
  <p class="hero-subtitle">
    Enter any topic. Four specialized agents — search, reader, writer, and critic —
    collaborate to produce a reviewed research report.
  </p>
</div>
""", unsafe_allow_html=True)

# ── Pipeline step definitions ──────────────────────────────────────────────
STEPS = [
    ("01", "🔍", "Search Agent",  "Finds recent, reliable web sources on the topic"),
    ("02", "📄", "Reader Agent",  "Scrapes the most relevant URL for deep content"),
    ("03", "✍️",  "Writer Chain", "Drafts a structured research report"),
    ("04", "🔎", "Critic Chain",  "Reviews and scores the report for quality"),
]

def render_pipeline(current_step: int):
    cols = st.columns(4)
    for i, (num, icon, name, desc) in enumerate(STEPS):
        if current_step == -1:
            state_cls = "pending"
        elif i < current_step:
            state_cls = "done"
        elif i == current_step:
            state_cls = "active"
        else:
            state_cls = "pending"

        with cols[i]:
            st.markdown(f"""
            <div class="step-card {state_cls}">
              <div class="step-num">{num}</div>
              <div class="step-icon">{icon}</div>
              <div class="step-name">{name}</div>
              <div class="step-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

# ── Input area ─────────────────────────────────────────────────────────────
st.markdown('<div class="input-card">', unsafe_allow_html=True)

col_input, col_btn = st.columns([5, 1], vertical_alignment="bottom")
with col_input:
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Advances in quantum error correction, 2024–2025",
        label_visibility="collapsed",
    )
with col_btn:
    run_btn = st.button("Run Research", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# ── Pipeline progress tracker ──────────────────────────────────────────────
pipeline_placeholder = st.empty()
status_placeholder   = st.empty()
results_placeholder  = st.empty()

# ── Initial idle state ─────────────────────────────────────────────────────
with pipeline_placeholder.container():
    render_pipeline(-1)

# ── Run pipeline ───────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic to continue.")
    else:
        st.session_state.results  = None
        st.session_state.error    = None
        st.session_state.running  = True

        try:
            # Monkey-patch pipeline to get step-by-step updates
            import pipeline as _pipeline_module

            partial_state = {}

            def _step_search():
                with pipeline_placeholder.container():
                    render_pipeline(0)
                with status_placeholder.container():
                    st.markdown('<div class="status-bar"><span class="status-dot"></span> Search agent is querying the web…</div>', unsafe_allow_html=True)

            def _step_reader():
                with pipeline_placeholder.container():
                    render_pipeline(1)
                with status_placeholder.container():
                    st.markdown('<div class="status-bar"><span class="status-dot"></span> Reader agent is scraping top resources…</div>', unsafe_allow_html=True)

            def _step_writer():
                with pipeline_placeholder.container():
                    render_pipeline(2)
                with status_placeholder.container():
                    st.markdown('<div class="status-bar"><span class="status-dot"></span> Writer is drafting the report…</div>', unsafe_allow_html=True)

            def _step_critic():
                with pipeline_placeholder.container():
                    render_pipeline(3)
                with status_placeholder.container():
                    st.markdown('<div class="status-bar"><span class="status-dot"></span> Critic is reviewing the draft…</div>', unsafe_allow_html=True)

            # Wrap original pipeline function with step callbacks
            from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

            state = {}

            # Step 1 – Search
            _step_search()
            search_agent = build_search_agent()
            search_result = search_agent.invoke({
                "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
            })
            state["search_results"] = search_result['messages'][-1].content

            # Step 2 – Reader
            _step_reader()
            reader_agent = build_reader_agent()
            reader_result = reader_agent.invoke({
                "messages": [("user",
                    f"Based on the following search results about '{topic}', "
                    f"pick the most relevant URL and scrape it for deeper content.\n\n"
                    f"Search Results:\n{state['search_results'][:800]}"
                )]
            })
            state['scraped_content'] = reader_result['messages'][-1].content

            # Step 3 – Writer
            _step_writer()
            research_combined = (
                f"SEARCH RESULTS:\n{state['search_results']}\n\n"
                f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
            )
            state["report"] = writer_chain.invoke({
                "topic":    topic,
                "research": research_combined
            })

            # Step 4 – Critic
            _step_critic()
            state["feedback"] = critic_chain.invoke({
                "report": state['report']
            })

            # Done
            with pipeline_placeholder.container():
                render_pipeline(4)   # all done
            status_placeholder.empty()

            st.session_state.results = state

        except Exception as e:
            st.session_state.error = str(e)
            status_placeholder.empty()

        st.session_state.running = False

# ── Render results ──────────────────────────────────────────────────────────
if st.session_state.error:
    st.markdown(f'<div class="error-box">⚠️ Pipeline error: {st.session_state.error}</div>', unsafe_allow_html=True)

if st.session_state.results:
    r = st.session_state.results
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
    st.markdown('<div style="font-size:0.7rem;font-weight:700;letter-spacing:0.15em;text-transform:uppercase;color:#5B7FFF;margin-bottom:1.2rem;">Research Output</div>', unsafe_allow_html=True)

    # Search results
    with st.expander("🔍  Search Results", expanded=False):
        st.markdown(f'<div class="result-body">{r.get("search_results","—")}</div>', unsafe_allow_html=True)

    # Scraped content
    with st.expander("📄  Scraped Content", expanded=False):
        st.markdown(f'<div class="result-body">{r.get("scraped_content","—")}</div>', unsafe_allow_html=True)

    # Report – always open
    st.markdown("""
    <div class="result-section">
      <div class="result-header">
        <span class="result-badge green">Report</span>
        <span class="result-title">Final Research Report</span>
      </div>
    </div>
    """, unsafe_allow_html=True)
    report_text = r.get("report", "")
    if hasattr(report_text, "content"):
        report_text = report_text.content
    st.markdown(f'<div class="result-section"><div class="report-body">{report_text}</div></div>', unsafe_allow_html=True)

    # Critic feedback – always open
    st.markdown("""
    <div class="result-section">
      <div class="result-header">
        <span class="result-badge yellow">Critique</span>
        <span class="result-title">Critic's Review & Feedback</span>
      </div>
    </div>
    """, unsafe_allow_html=True)
    feedback_text = r.get("feedback", "")
    if hasattr(feedback_text, "content"):
        feedback_text = feedback_text.content
    st.markdown(f'<div class="result-section"><div class="result-body" style="max-height:none">{feedback_text}</div></div>', unsafe_allow_html=True)

    # Download
    st.markdown('<div style="height:1.2rem"></div>', unsafe_allow_html=True)
    full_output = f"# Research Report: {topic}\n\n## Report\n{report_text}\n\n## Critic Feedback\n{feedback_text}"
    st.download_button(
        label="⬇  Download Report (.md)",
        data=full_output,
        file_name=f"research_{topic[:40].replace(' ','_')}.md",
        mime="text/markdown",
    )