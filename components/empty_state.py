"""components/empty_state.py"""
import streamlit as st


def render_empty_state():
    st.markdown("""
    <div class="empty-state">
        <div class="empty-icon">⚙️</div>
        <div class="empty-text">
            LOAD ONE OF THE 12 PRESETS FROM THE SIDEBAR<br>
            OR TYPE ANY WORKFLOW IN THE INPUT BOX<br>
            THEN CLICK  RUN AUDIT →<br><br>
            <span style="font-size:9px;color:#E0DFDB;">
            CUSTOMER JOURNEY · FLEET & OPS · FINANCE · MARKETING · HR
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)
