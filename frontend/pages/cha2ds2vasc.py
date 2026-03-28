import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.ui_components import render_calculator_header, render_result_card


def render_page(call_api):
    render_calculator_header(
        "CHA₂DS₂-VASc Score",
        "Stroke risk stratification in atrial fibrillation",
        "❤️"
    )

    st.markdown("### Patient Factors")

    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age (years)", min_value=18, max_value=120, value=65, step=1)
        sex = st.selectbox("Sex", options=["male", "female"], index=0)
        chf = st.checkbox("Congestive Heart Failure (C)")
        hypertension = st.checkbox("Hypertension (H)")

    with col2:
        diabetes = st.checkbox("Diabetes Mellitus (D)")
        stroke_tia = st.checkbox("Prior Stroke, TIA, or Thromboembolism (S)")
        vascular_disease = st.checkbox("Vascular Disease (V)")
        age_65_74 = st.checkbox("Age 65-74 years")

    female = sex == "female"

    st.markdown("---")
    st.markdown("""
    **CHA₂DS₂-VASc Scoring**:
    - C: Congestive heart failure (1 point)
    - H: Hypertension (1 point)  
    - A₂: Age ≥75 years (2 points)
    - D: Diabetes mellitus (1 point)
    - S₂: Prior stroke/TIA/thromboembolism (2 points)
    - V: Vascular disease (1 point)
    - A: Age 65-74 years (1 point)
    - Sc: Female sex (1 point)
    """)

    if st.button("Calculate CHA₂DS₂-VASc Score", type="primary"):
        payload = {
            "age": age,
            "sex": sex,
            "chf": chf,
            "hypertension": hypertension,
            "diabetes": diabetes,
            "stroke_tia_thromboembolism": stroke_tia,
            "vascular_disease": vascular_disease,
            "age_65_74": age_65_74,
            "female": female
        }

        result = call_api("/api/v1/calculators/cha2ds2-vasc", payload)

        if result:
            score = result.get("score", 0)
            anticoag = result.get("anticoagulation_recommended", False)

            if score == 0:
                box_type = "success"
            elif score == 1:
                box_type = "warning"
            else:
                box_type = "danger"

            render_result_card(
                primary_metric="CHA₂DS₂-VASc Score",
                primary_value=str(score),
                secondary_metrics={
                    "Stroke Risk": result["stroke_risk"],
                    "Anticoagulation": "Yes ✓" if anticoag else "No"
                },
                interpretation=result["interpretation"],
                box_type=box_type
            )

    st.markdown("---")
    st.markdown("""
    **Reference**: Lip GY, et al. Chest 2010; 138:1093-1095
    
    **Management**:
    - Score 0 (male) / 1 (female): No antithrombotic therapy
    - Score 1 (male): Consider anticoagulation based on patient preference
    - Score ≥2: Oral anticoagulation recommended (DOACs preferred)
    
    **Note**: HAS-BLED score should be calculated concurrently to assess bleeding risk.
    """)
