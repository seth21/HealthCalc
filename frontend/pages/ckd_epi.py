import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.ui_components import render_calculator_header, render_result_card


def render_page(call_api):
    render_calculator_header(
        "CKD-EPI eGFR Calculator",
        "Estimated glomerular filtration rate using the 2021 race-neutral CKD-EPI equation",
        "🫘"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Patient Parameters")
        age = st.number_input("Age (years)", min_value=18, max_value=120, value=55, step=1)
        sex = st.selectbox("Sex", options=["male", "female"], index=0)

    with col2:
        st.markdown("### Laboratory")
        serum_creatinine = st.number_input("Serum Creatinine (mg/dL)", min_value=0.1, max_value=30.0, value=1.0, step=0.1, format="%.1f")

    if st.button("Calculate eGFR", type="primary"):
        payload = {
            "age": age,
            "sex": sex,
            "serum_creatinine": serum_creatinine
        }

        result = call_api("/api/v1/calculators/ckd-epi", payload)

        if result:
            stage = result.get("stage_number", 0)
            
            if stage <= 2:
                box_type = "success"
            elif stage == 3:
                box_type = "warning"
            else:
                box_type = "danger"

            render_result_card(
                primary_metric="eGFR",
                primary_value=f"{result['egfr']} mL/min/1.73m²",
                secondary_metrics={
                    "CKD Stage": f"Stage {result['stage_number']}",
                    "Classification": result['ckd_stage']
                },
                interpretation=f"Based on the CKD-EPI 2021 race-neutral equation, the patient's eGFR is {result['egfr']} mL/min/1.73m², corresponding to {result['ckd_stage']}.",
                box_type=box_type
            )

    st.markdown("---")
    st.markdown("""
    **Reference**: Inker LA, et al. N Engl J Med 2021; 385:1737-1749
    
    **CKD Stages**:
    - G1: ≥90 mL/min (Normal)
    - G2: 60-89 mL/min (Mildly decreased)
    - G3a: 45-59 mL/min (Mildly to moderately decreased)
    - G3b: 30-44 mL/min (Moderately to severely decreased)
    - G4: 15-29 mL/min (Severely decreased)
    - G5: <15 mL/min (Kidney failure)
    """)
