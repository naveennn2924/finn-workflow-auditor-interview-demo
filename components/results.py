"""components/results.py"""
import streamlit as st
from utils.scoring import score_meta, sort_steps, TOOL_ICONS


def render_results(result: dict, roi: dict):
    # ── Workflow header ───────────────────────────────────────────────────
    title   = result.get("workflow_title", "Audit Result")
    summary = result.get("summary", "")
    qw      = result.get("top_quick_win", "")

    qw_html = f'<div class="quick-win-badge">⚡ QUICK WIN: {qw}</div>' if qw else ""

    st.markdown(
        f'<div class="wf-header">'
        f'<div class="wf-title">{title}</div>'
        f'<div class="wf-summary">{summary}</div>'
        f'{qw_html}'
        f'</div>',
        unsafe_allow_html=True,
    )

    # ── Steps ─────────────────────────────────────────────────────────────
    st.markdown('<p class="sec-label">STEPS RANKED BY AUTOMATION PRIORITY</p>', unsafe_allow_html=True)

    for step in sort_steps(result.get("steps", [])):
        score  = step.get("automation_score", 0)
        meta   = score_meta(score)
        name   = step.get("name", "Unnamed step")
        desc   = step.get("description", "")
        actor  = step.get("actor", "unknown")
        curr   = step.get("currently", "manual")
        rec    = step.get("recommendation", "")
        tools  = step.get("tools", [])
        freq   = step.get("frequency_score", "-")
        effort = step.get("effort_score", "-")
        saved  = step.get("estimated_time_saved_hours_per_month", 0)

        # status tag
        tag_cls = {"automated": "tag-automated", "partial": "tag-partial"}.get(curr, "tag-manual")
        status_tag = f'<span class="tag {tag_cls}">{curr.upper()}</span>'
        actor_tag  = f'<span class="tag tag-actor">👤 {actor.upper()}</span>'

        tool_html = "".join(
            f'<span class="tool-tag">{TOOL_ICONS.get(t,"🔧")} {t}</span>' for t in tools
        )
        saved_html = (
            f'<span style="font-size:10px;color:#CCC;float:right;margin-top:5px;">~{saved}h/mo saved</span>'
            if saved else ""
        )

        st.markdown(
            f'<div class="step-card" style="border-left: 3px solid {meta["hex"]};">'
            f'  <div style="display:flex;gap:14px;align-items:flex-start;">'
            # Score pill
            f'    <div class="score-pill" style="background:{meta["bg"]};border:1.5px solid {meta["border"]};">'
            f'      <div class="score-num" style="color:{meta["hex"]};">{score:.1f}</div>'
            f'      <div class="score-lbl" style="color:{meta["hex"]};">{meta["label"]}</div>'
            f'    </div>'
            # Content
            f'    <div style="flex:1;min-width:0;">'
            f'      <div style="font-family:\'Syne\',sans-serif;font-size:13px;font-weight:700;'
            f'                  color:#1A1A1A;margin-bottom:5px;">{name}</div>'
            f'      <div style="margin-bottom:6px;">{status_tag}{actor_tag}</div>'
            f'      <div style="font-size:11px;color:#888;margin-bottom:8px;line-height:1.5;">{desc}</div>'
            f'      <div class="rec-block">💡 {rec}</div>'
            f'      <div>{tool_html}{saved_html}</div>'
            f'    </div>'
            # Breakdown
            f'    <div class="score-breakdown">FREQ<br>{freq}/5<br><br>EFFORT<br>{effort}/5</div>'
            f'  </div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    # ── ROI summary ───────────────────────────────────────────────────────
    roi_text = result.get("roi_summary", "")
    if roi_text:
        st.markdown(
            f'<div class="roi-box">'
            f'  <div class="roi-box-label">ROI SUMMARY</div>'
            f'  <div class="roi-box-text">{roi_text}</div>'
            f'  <div class="roi-footnote">Based on €35/hr blended agent cost · '
            f'{roi["annual_hours"]}h annual savings · {roi["fte_saved"]} FTE equivalent</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
