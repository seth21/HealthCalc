import streamlit as st


def render_calculator_header(title: str, description: str, icon: str = "📋"):
    st.markdown(f"""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 style="font-size: 2.2rem; color: #0066CC; margin-bottom: 0.5rem;">
            {icon} {title}
        </h1>
        <p style="color: #666; font-size: 1rem;">{description}</p>
    </div>
    """, unsafe_allow_html=True)


def render_result_card(primary_metric: str, primary_value: str, secondary_metrics: dict = None, 
                       interpretation: str = None, box_type: str = "default"):
    if box_type == "success":
        box_class = "success-box"
    elif box_type == "warning":
        box_class = "warning-box"
    elif box_type == "danger":
        box_class = "danger-box"
    else:
        box_class = "info-box"
    
    st.markdown(f'<div class="result-card"><div class="metric-label">{primary_metric}</div><div class="metric-value">{primary_value}</div></div>', unsafe_allow_html=True)
    
    if secondary_metrics:
        cols = st.columns(len(secondary_metrics))
        for idx, (label, value) in enumerate(secondary_metrics.items()):
            with cols[idx]:
                st.metric(label=label, value=value)
    
    if interpretation:
        st.markdown(f'<div class="{box_class}"><strong>Interpretation:</strong><br>{interpretation}</div>', unsafe_allow_html=True)


def render_info_section(title: str, content: str):
    st.markdown(f"**{title}**")
    st.info(content)


def render_input_section(title: str = "Patient Parameters"):
    st.markdown(f"### {title}")
