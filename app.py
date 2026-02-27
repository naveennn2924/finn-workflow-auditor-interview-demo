"""
FINN AI Workflow Auditor v2
Run: streamlit run app.py
"""

import streamlit as st

st.set_page_config(
    page_title="FINN Workflow Auditor",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)

from utils.styles import inject_css
from utils.llm import run_audit
from utils.scoring import compute_roi
from data.presets import PRESET_WORKFLOWS, CATEGORIES
from components.sidebar import render_sidebar
from components.results import render_results
from components.metrics import render_metric_cards
from components.empty_state import render_empty_state

inject_css()

# ── Session state ────────────────────────────────────────────────────────────
for k, v in [
    ("audit_result", None),
    ("roi", None),
    ("workflow_input", ""),
    ("active_preset", None),
]:
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ──────────────────────────────────────────────────────────────────
api_key, provider = render_sidebar()

# ── Header ───────────────────────────────────────────────────────────────────
col_logo, col_titles, col_provider = st.columns([1, 9, 3])

with col_logo:
    st.markdown("""
    <div class="finn-logo-wrap" style="margin-top:6px;">
        <div class="finn-logo-box">
            <span class="finn-logo-text">F</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col_titles:
    st.markdown(
        '<h1 class="finn-title">Workflow Auditor</h1>'
        '<p class="finn-subtitle">AI-POWERED AUTOMATION INTELLIGENCE · FINN OPERATIONS</p>',
        unsafe_allow_html=True,
    )

with col_provider:
    prov_short = "GPT-4o" if "OpenAI" in provider else "Claude 3.5"
    prov_color = "#10A37F" if "OpenAI" in provider else "#E8321A"
    st.markdown(
        f'<div style="text-align:right;margin-top:10px;">'
        f'<span style="font-size:10px;color:#CCCCCC;letter-spacing:1px;">USING </span>'
        f'<span style="font-size:11px;font-weight:700;color:{prov_color};">{prov_short}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

st.markdown('<hr class="header-rule">', unsafe_allow_html=True)

# ── Two-column layout ────────────────────────────────────────────────────────
left, right = st.columns([5, 7], gap="large")

with left:
    # Active preset banner
    if st.session_state.active_preset:
        wf = PRESET_WORKFLOWS[st.session_state.active_preset]
        c1, c2 = st.columns([6, 2])
        with c1:
            st.markdown(
                f'<div class="preset-active">'
                f'{wf["icon"]} <strong>{wf["label"]}</strong> '
                f'<span style="color:#F9C4BB;font-size:9px;">· {wf["category"]}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with c2:
            if st.button("✕ Clear", key="clear"):
                st.session_state.workflow_input = ""
                st.session_state.active_preset = None
                st.session_state.audit_result = None
                st.session_state.roi = None
                st.rerun()
    else:
        st.markdown(
            '<p class="hint">← Load a preset from the sidebar, or type your own workflow below</p>',
            unsafe_allow_html=True,
        )

    # Text area
    workflow_text = st.text_area(
        "workflow",
        value=st.session_state.workflow_input,
        height=220,
        label_visibility="collapsed",
        placeholder=(
            "Describe any FINN workflow using → as a step separator.\n\n"
            "Example:\n"
            "Customer submits damage report via portal "
            "→ Agent checks insurance coverage manually "
            "→ Agent phones repair shop to book slot "
            "→ Agent emails customer with confirmation "
            "→ Agent logs update in CRM"
        ),
        key="wf_area",
    )
    st.session_state.workflow_input = workflow_text

    # Footer row: step count + warning + run button
    steps_n = len([s for s in workflow_text.split("→") if s.strip()])
    col_info, col_btn = st.columns([3, 4])
    with col_info:
        st.markdown(f'<p class="hint">📊 {steps_n} step{"s" if steps_n != 1 else ""} detected</p>', unsafe_allow_html=True)
        if not api_key:
            st.markdown('<p class="warn">⚠ Add API key in sidebar</p>', unsafe_allow_html=True)
    with col_btn:
        if st.button(
            "⚙  RUN AUDIT →",
            disabled=(not workflow_text.strip() or not api_key),
            use_container_width=True,
            type="primary",
            key="run",
        ):
            with st.spinner(f"Analysing with {provider}..."):
                result, err = run_audit(workflow_text, api_key, provider)
            if err:
                st.error(err)
            else:
                st.session_state.audit_result = result
                st.session_state.roi = compute_roi(result)
                st.rerun()

    # How it works
    with st.expander("ℹ  How the auditor works"):
        st.markdown("""
**3-step AI pipeline**

1. **Parse** — LLM decomposes the workflow into discrete steps with actors and automation state

2. **Score** — Each step rated on Frequency (1–5) + Manual Effort (1–5) → Automation Score (avg)

3. **Recommend** — Matched to FINN's stack: Make/Zapier, Retool, LeapingAI, LLM, Textract, RAG...

---
**Score key:**  🔴 Critical (4.5+) · 🟠 High (3.5+) · 🟡 Medium (2.5+) · 🟢 Low (<2.5)

**ROI formula:**  hrs saved/month × 12 × €35/hr blended rate → annual € impact + FTE equivalent
        """)

    # ── Quick-load icon grid ──────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<p class="sec-label">QUICK LOAD — ALL 12 PRESETS</p>', unsafe_allow_html=True)

    for cat, keys in CATEGORIES.items():
        st.markdown(
            f'<p style="font-size:9px;color:#CCCCCC;letter-spacing:1.5px;margin:10px 0 4px 0;">'
            f'{cat.upper()}</p>',
            unsafe_allow_html=True,
        )
        cols = st.columns(len(keys))
        for i, key in enumerate(keys):
            wf = PRESET_WORKFLOWS[key]
            is_active = st.session_state.active_preset == key
            with cols[i]:
                label = f"{wf['icon']}"
                if st.button(label, key=f"ql_{key}", help=wf["label"], use_container_width=True):
                    st.session_state.workflow_input = wf["workflow"]
                    st.session_state.audit_result = None
                    st.session_state.roi = None
                    st.session_state.active_preset = key
                    st.rerun()

# ── Right column ──────────────────────────────────────────────────────────────
with right:
    if st.session_state.audit_result:
        render_metric_cards(st.session_state.roi)
        st.markdown("<br>", unsafe_allow_html=True)
        render_results(st.session_state.audit_result, st.session_state.roi)
    else:
        render_empty_state()
