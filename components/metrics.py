"""components/metrics.py"""
import streamlit as st


def render_metric_cards(roi: dict):
    st.markdown('<p class="sec-label">AUTOMATION IMPACT METRICS</p>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        (c1, "HRS SAVED / MO",   str(roi["hours_per_month"]),          "hrs/month"),
        (c2, "ANNUAL HOURS",      str(roi["annual_hours"]),             "hrs/year"),
        (c3, "EUR IMPACT / YR",   f"€{roi['eur_saved']:,.0f}",         ""),
        (c4, "FTE EQUIVALENT",    str(roi["fte_saved"]),                "FTE saved"),
    ]
    for col, lbl, val, unit in cards:
        with col:
            st.markdown(
                f'<div class="metric-card">'
                f'<div class="metric-label">{lbl}</div>'
                f'<div class="metric-value">{val}</div>'
                f'{"" if not unit else f"<div class=metric-unit>{unit}</div>"}'
                f'</div>',
                unsafe_allow_html=True,
            )
