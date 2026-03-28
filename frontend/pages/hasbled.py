import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.ui_components import render_calculator_header, render_result_card


def render_page(call_api):
    render_calculator_header(
        "HAS-BLED Score",
        "Bleeding risk assessment in atrial fibrillation patients on anticoagulation",
        "🩸"
    )

    st.markdown("### Bleeding Risk Factors")

    col1, col2 = st.columns(2)
    with col1:
        hypertension = st.checkbox("Hypertension (H) - Uncontrolled SBP > 160 mmHg")
        abnormal_renal_liver = st.checkbox("Abnormal Renal/Liver Function (A)")
        stroke = st.checkbox("Prior Stroke (S)")
        bleeding = st.checkbox("Prior Bleeding (B)")

    with col2:
        lab_inr_unstable = st.checkbox("Labile INR (L)")
        elderly = st.checkbox("Elderly - Age > 65 years (E)")
        drugs_alcohol = st.checkbox("Drugs/Alcohol (D) - NSAIDs, antiplatelets, or >8 drinks/week")

    st.markdown("---")
    st.markdown("""
    **HAS-BLED Scoring**:
    - H: Hypertension (1 point)
    - A: Abnormal renal or liver function (1 point)
    - S: Prior stroke (1 point)
    - B: Prior bleeding or predisposition (1 point)
    - L: Labile INR (1 point)
    - E: Elderly (>65 years) (1 point)
    - D: Drugs (antiplatelets/NSAIDs) or alcohol >8 drinks/week (1 point)
    """)

    if st.button("Calculate HAS-BLED Score", type="primary"):
        payload = {
            "hypertension": hypertension,
            "abnormal_renal_liver": abnormal_renal_liver,
            "stroke": stroke,
            "bleeding": bleeding,
            "lab_inr_unstable": lab_inr_unstable,
            "elderly": elderly,
            "drugs_alcohol": drugs_alcohol
        }

        result = call_api("/api/v1/calculators/has-bled", payload)

        if result:
            score = result.get("score", 0)
            major_bleed = result.get("major_bleed_rate", 0)

            if score <= 1:
                box_type = "success"
            elif score == 2:
                box_type = "warning"
            else:
                box_type = "danger"

            render_result_card(
                primary_metric="HAS-BLED Score",
                primary_value=str(score),
                secondary_metrics={
                    "Bleeding Risk": result["bleeding_risk"],
                    "Major Bleed Rate": f"{major_bleed}/100 pt-years"
                },
                interpretation=f"{result['interpretation']}\n\nEstimated major bleeding rate: {major_bleed}% per 100 patient-years.",
                box_type=box_type
            )

    st.markdown("---")
    st.markdown("""
    **Reference**: Pisters R, et al. Chest 2010; 138:1093-1095
    
    **Interpretation**:
    - Score 0-1: Acceptable bleeding risk; continue anticoagulation monitoring
    - Score 2: Moderate bleeding risk; caution with anticoagulation
    - Score ≥3: High bleeding risk; careful risk-benefit assessment needed
    
    **Note**: High HAS-BLED does not mean anticoagulation should be withheld - it indicates need for closer monitoring.
    """)
