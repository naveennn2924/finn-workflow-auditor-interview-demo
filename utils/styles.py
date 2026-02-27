"""utils/styles.py — White professional theme with FINN red accents"""
import streamlit as st

def inject_css():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@300;400;500&display=swap');

/* ── Reset & Base ───────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"], .stApp {
    font-family: 'IBM Plex Mono', 'Courier New', monospace !important;
    background-color: #F5F4F0 !important;
}

.main .block-container {
    padding: 1.5rem 2rem 3rem 2rem !important;
    max-width: 1400px !important;
}

/* ── Sidebar ────────────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 2px solid #EBEBEB !important;
    box-shadow: 4px 0 20px rgba(0,0,0,0.04) !important;
}
section[data-testid="stSidebar"] > div {
    padding: 1.5rem 1rem !important;
}

/* ── FINN Logo ──────────────────────────────────────────── */
.finn-logo-wrap {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 4px;
}
.finn-logo-box {
    width: 48px; height: 48px;
    background: #E8321A;
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    box-shadow: 0 4px 14px rgba(232,50,26,0.35);
    flex-shrink: 0;
}
.finn-logo-text {
    font-family: 'Syne', sans-serif !important;
    font-size: 26px;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 1;
    letter-spacing: -1px;
}
.finn-title {
    font-family: 'Syne', sans-serif !important;
    font-size: 1.7rem !important;
    font-weight: 800 !important;
    color: #1A1A1A !important;
    letter-spacing: -0.5px !important;
    line-height: 1.1 !important;
    margin: 0 !important;
}
.finn-subtitle {
    font-size: 10px !important;
    color: #999 !important;
    letter-spacing: 2px !important;
    margin: 2px 0 0 0 !important;
    font-family: 'IBM Plex Mono', monospace !important;
}

/* ── Header rule ────────────────────────────────────────── */
.header-rule {
    height: 2px;
    background: linear-gradient(90deg, #E8321A 0%, #EBEBEB 40%);
    margin: 14px 0 18px 0;
    border: none;
}

/* ── Section labels ─────────────────────────────────────── */
.sec-label {
    font-size: 9px !important;
    color: #AAAAAA !important;
    letter-spacing: 3px !important;
    font-weight: 500 !important;
    margin: 0 0 10px 0 !important;
    font-family: 'IBM Plex Mono', monospace !important;
}

/* ── Sidebar labels ─────────────────────────────────────── */
.sidebar-label {
    font-size: 9px !important;
    color: #BBBBBB !important;
    letter-spacing: 2.5px !important;
    margin: 0 0 8px 0 !important;
    font-family: 'IBM Plex Mono', monospace !important;
}

/* ── Text input ─────────────────────────────────────────── */
.stTextInput > label { display: none !important; }
.stTextInput input {
    background: #F5F4F0 !important;
    border: 1.5px solid #DDDBD6 !important;
    border-radius: 8px !important;
    color: #1A1A1A !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 12px !important;
    padding: 10px 14px !important;
    transition: border-color 0.2s !important;
}
.stTextInput input:focus {
    border-color: #E8321A !important;
    box-shadow: 0 0 0 3px rgba(232,50,26,0.1) !important;
    outline: none !important;
}

/* ── Select box ─────────────────────────────────────────── */
.stSelectbox > label { display: none !important; }
.stSelectbox > div > div {
    background: #F5F4F0 !important;
    border: 1.5px solid #DDDBD6 !important;
    border-radius: 8px !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 12px !important;
    color: #1A1A1A !important;
}

/* ── Text area ──────────────────────────────────────────── */
.stTextArea > label { display: none !important; }
.stTextArea textarea {
    background: #FFFFFF !important;
    border: 1.5px solid #DDDBD6 !important;
    border-radius: 10px !important;
    color: #1A1A1A !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 12px !important;
    line-height: 1.7 !important;
    padding: 14px !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04) !important;
    transition: border-color 0.2s !important;
}
.stTextArea textarea:focus {
    border-color: #E8321A !important;
    box-shadow: 0 0 0 3px rgba(232,50,26,0.08), 0 1px 4px rgba(0,0,0,0.04) !important;
    outline: none !important;
}

/* ── Buttons ────────────────────────────────────────────── */
.stButton > button {
    background: #FFFFFF !important;
    border: 1.5px solid #DDDBD6 !important;
    color: #555 !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 11px !important;
    border-radius: 7px !important;
    padding: 6px 12px !important;
    transition: all 0.18s !important;
    font-weight: 400 !important;
}
.stButton > button:hover {
    border-color: #E8321A !important;
    color: #E8321A !important;
    background: #FEF0ED !important;
    box-shadow: 0 2px 8px rgba(232,50,26,0.12) !important;
}
/* Primary RUN AUDIT button */
.stButton > button[kind="primary"] {
    background: #E8321A !important;
    border-color: #E8321A !important;
    color: #FFFFFF !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    letter-spacing: 2px !important;
    padding: 12px 20px !important;
    border-radius: 10px !important;
    box-shadow: 0 4px 16px rgba(232,50,26,0.3) !important;
    margin-top: 8px !important;
}
.stButton > button[kind="primary"]:hover {
    background: #C42A15 !important;
    border-color: #C42A15 !important;
    color: #FFFFFF !important;
    box-shadow: 0 6px 20px rgba(232,50,26,0.4) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:disabled {
    opacity: 0.4 !important;
    cursor: not-allowed !important;
}

/* ── Metric cards ───────────────────────────────────────── */
.metric-card {
    background: #FFFFFF;
    border: 1.5px solid #EBEBEB;
    border-radius: 12px;
    padding: 18px 14px;
    text-align: center;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    transition: box-shadow 0.2s;
}
.metric-card:hover { box-shadow: 0 4px 16px rgba(0,0,0,0.08); }
.metric-label {
    font-size: 9px;
    color: #AAAAAA;
    letter-spacing: 2px;
    margin-bottom: 8px;
    font-family: 'IBM Plex Mono', monospace;
}
.metric-value {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #E8321A;
    line-height: 1;
}
.metric-unit { font-size: 10px; color: #CCCCCC; margin-top: 3px; }

/* ── Workflow header card ────────────────────────────────── */
.wf-header {
    background: #FFFFFF;
    border: 1.5px solid #EBEBEB;
    border-radius: 12px;
    padding: 20px 22px;
    margin-bottom: 14px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.wf-title {
    font-family: 'Syne', sans-serif !important;
    font-size: 1.15rem;
    font-weight: 700;
    color: #1A1A1A;
    margin-bottom: 6px;
    letter-spacing: -0.3px;
}
.wf-summary { font-size: 12px; color: #666; line-height: 1.65; }
.quick-win-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    margin-top: 12px;
    background: #EDFAF1;
    border: 1.5px solid #A8E6BB;
    border-radius: 6px;
    padding: 5px 12px;
    font-size: 11px;
    color: #1E8A3E;
    font-weight: 500;
}

/* ── Step cards ─────────────────────────────────────────── */
.step-card {
    background: #FFFFFF;
    border: 1.5px solid #EBEBEB;
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 10px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
    transition: box-shadow 0.2s, transform 0.2s;
}
.step-card:hover {
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
    transform: translateY(-1px);
}

/* ── Score pill ─────────────────────────────────────────── */
.score-pill {
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-width: 60px;
    padding: 8px 10px;
    border-radius: 10px;
    text-align: center;
}
.score-num {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    line-height: 1;
}
.score-lbl { font-size: 8px; letter-spacing: 1.5px; margin-top: 2px; font-weight: 600; }

/* ── Tags ───────────────────────────────────────────────── */
.tag {
    display: inline-block;
    font-size: 9px;
    padding: 2px 8px;
    border-radius: 4px;
    letter-spacing: 1px;
    margin-right: 5px;
    font-weight: 500;
    font-family: 'IBM Plex Mono', monospace;
}
.tag-manual   { background:#FEF0ED; border:1px solid #F9C4BB; color:#E8321A; }
.tag-automated{ background:#EDFAF1; border:1px solid #A8E6BB; color:#1E8A3E; }
.tag-partial  { background:#FEF6ED; border:1px solid #F9DDAA; color:#E07B00; }
.tag-actor    { background:#F0F0F0; border:1px solid #DDDBD6; color:#888; }

/* ── Recommendation block ───────────────────────────────── */
.rec-block {
    background: #FAFAF8;
    border-left: 3px solid #DDDBD6;
    border-radius: 0 6px 6px 0;
    padding: 8px 12px;
    font-size: 11px;
    color: #555;
    line-height: 1.6;
    margin: 8px 0 10px 0;
}

/* ── Tool tags ──────────────────────────────────────────── */
.tool-tag {
    display: inline-block;
    font-size: 10px;
    padding: 3px 9px;
    background: #F5F4F0;
    border: 1px solid #DDDBD6;
    border-radius: 4px;
    color: #555;
    margin-right: 5px;
    margin-top: 3px;
    font-family: 'IBM Plex Mono', monospace;
    transition: all 0.15s;
}

/* ── ROI box ────────────────────────────────────────────── */
.roi-box {
    background: #FEF0ED;
    border: 1.5px solid #F9C4BB;
    border-radius: 12px;
    padding: 18px 20px;
    margin-top: 14px;
}
.roi-box-label { font-size: 9px; color: #E8321A; letter-spacing: 2.5px; margin-bottom: 6px; font-weight: 600; }
.roi-box-text  { font-size: 12px; color: #6B2A20; line-height: 1.65; }
.roi-footnote  { font-size: 10px; color: #CCA099; margin-top: 8px; }

/* ── Active preset badge ────────────────────────────────── */
.preset-active {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #FEF0ED;
    border: 1.5px solid #F9C4BB;
    border-radius: 7px;
    padding: 5px 12px;
    font-size: 11px;
    color: #E8321A;
    margin-bottom: 8px;
}

/* ── Empty state ────────────────────────────────────────── */
.empty-state {
    background: #FFFFFF;
    border: 2px dashed #DDDBD6;
    border-radius: 14px;
    padding: 70px 20px;
    text-align: center;
}
.empty-icon  { font-size: 36px; margin-bottom: 14px; opacity: 0.3; }
.empty-text  { font-size: 11px; color: #CCCCCC; letter-spacing: 2px; line-height: 2; }

/* ── Sidebar preset rows ────────────────────────────────── */
.preset-row {
    padding: 7px 0;
    border-bottom: 1px solid #F0EFEB;
}
.preset-name { font-size: 11px; color: #333; font-weight: 500; line-height: 1.3; }
.preset-desc { font-size: 10px; color: #AAAAAA; margin-top: 2px; line-height: 1.4; }

/* ── Info hint text ─────────────────────────────────────── */
.hint { font-size: 10px; color: #BBBBBB; margin: 3px 0; font-family: 'IBM Plex Mono', monospace; }
.warn { font-size: 10px; color: #E07B00; margin: 3px 0; }

/* ── Score breakdown mini ───────────────────────────────── */
.score-breakdown { font-size: 9px; color: #BBBBBB; text-align: right; line-height: 2; }

/* ── Expander ───────────────────────────────────────────── */
div[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1.5px solid #EBEBEB !important;
    border-radius: 10px !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04) !important;
}

/* ── Spinner ────────────────────────────────────────────── */
.stSpinner > div { border-top-color: #E8321A !important; }

/* ── Scrollbar ──────────────────────────────────────────── */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: #F5F4F0; }
::-webkit-scrollbar-thumb { background: #DDDBD6; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #E8321A; }

/* ── Remove Streamlit chrome ────────────────────────────── */
#MainMenu, footer, header { visibility: hidden !important; }
</style>
""", unsafe_allow_html=True)
