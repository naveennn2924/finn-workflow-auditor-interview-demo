"""components/sidebar.py"""
import streamlit as st
from data.presets import PRESET_WORKFLOWS, CATEGORIES


def render_sidebar() -> tuple[str, str]:
    """Returns (api_key, provider)"""
    with st.sidebar:
        # ── FINN Logo in sidebar ──────────────────────────────────────────
        st.markdown("""
        <div style="display:flex;align-items:center;gap:10px;margin-bottom:20px;">
            <div style="width:36px;height:36px;background:#E8321A;border-radius:8px;
                        display:flex;align-items:center;justify-content:center;
                        box-shadow:0 3px 10px rgba(232,50,26,0.3);flex-shrink:0;">
                <span style="font-family:'Syne',sans-serif;font-size:20px;font-weight:800;color:#fff;line-height:1;">F</span>
            </div>
            <div>
                <div style="font-family:'Syne',sans-serif;font-size:13px;font-weight:700;color:#1A1A1A;letter-spacing:-0.3px;">FINN</div>
                <div style="font-size:9px;color:#AAAAAA;letter-spacing:1.5px;margin-top:-1px;">WORKFLOW AUDITOR</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── LLM Config ────────────────────────────────────────────────────
        st.markdown('<p class="sidebar-label">LLM CONFIGURATION</p>', unsafe_allow_html=True)

        provider = st.selectbox(
            "Provider",
            ["OpenAI (GPT-4o)", "Anthropic (Claude)"],
            key="llm_provider",
            label_visibility="collapsed",
        )

        placeholder = "sk-..." if "OpenAI" in provider else "sk-ant-..."
        api_key = st.text_input(
            "API Key",
            type="password",
            placeholder=placeholder,
            key="api_key_input",
            label_visibility="collapsed",
        )

        if api_key:
            st.markdown('<p style="font-size:10px;color:#1E8A3E;margin:2px 0;">✓ Key entered</p>', unsafe_allow_html=True)
        else:
            docs = "platform.openai.com/api-keys" if "OpenAI" in provider else "console.anthropic.com"
            st.markdown(f'<p class="hint">Get key → {docs}</p>', unsafe_allow_html=True)

        st.markdown('<div style="height:16px;"></div>', unsafe_allow_html=True)

        # ── Workflow Library ──────────────────────────────────────────────
        st.markdown('<p class="sidebar-label">WORKFLOW LIBRARY — 12 PRESETS</p>', unsafe_allow_html=True)

        for category, keys in CATEGORIES.items():
            cat_colors = {
                "Customer Journey":      "#E8321A",
                "Fleet & Operations":    "#E07B00",
                "Finance & Billing":     "#1E8A3E",
                "Marketing & Retention": "#6B3EE8",
                "HR & Internal":         "#1E78A8",
            }
            dot_color = cat_colors.get(category, "#999")

            with st.expander(f"● {category}  ({len(keys)})", expanded=(category == "Customer Journey")):
                for key in keys:
                    wf = PRESET_WORKFLOWS[key]
                    col_a, col_b = st.columns([2, 5])
                    with col_a:
                        if st.button(
                            f"{wf['icon']} Load",
                            key=f"sb_{key}",
                            use_container_width=True,
                        ):
                            st.session_state.workflow_input = wf["workflow"]
                            st.session_state.audit_result = None
                            st.session_state.roi = None
                            st.session_state.active_preset = key
                            st.rerun()
                    with col_b:
                        st.markdown(
                            f'<div class="preset-row">'
                            f'<div class="preset-name">{wf["label"]}</div>'
                            f'<div class="preset-desc">{wf["steps"]} steps · {wf["description"]}</div>'
                            f'</div>',
                            unsafe_allow_html=True,
                        )

        st.markdown('<div style="height:16px;"></div>', unsafe_allow_html=True)

        # ── FINN Context ──────────────────────────────────────────────────
        st.markdown('<p class="sidebar-label">FINN FACTS</p>', unsafe_allow_html=True)
        st.markdown("""
        <div style="font-size:10px;color:#AAAAAA;line-height:2.2;">
        📍 Munich · Founded 2019<br>
        🚗 25,000+ active subscriptions<br>
        🏢 ~30 car brands in fleet<br>
        📦 20,000+ cars · 15 fleet operators<br>
        🛠 Retool · Make · LeapingAI<br>
        ⏱ Was: 50h/day manual KYC checks
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div style="height:12px;"></div>', unsafe_allow_html=True)
        st.markdown(
            '<p style="font-size:9px;color:#DDDDDD;text-align:center;letter-spacing:1.5px;">BAAM INTERVIEW DEMO · 2025</p>',
            unsafe_allow_html=True,
        )

    return api_key, provider
