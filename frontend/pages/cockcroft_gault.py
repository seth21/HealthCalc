import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.ui_components import render_calculator_header, render_result_card


def render_page(call_api):
    render_calculator_header(
        "Cockcroft-Gault Creatinine Clearance",
        "Estimation of kidney function for drug dosing",
        "🫘"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Patient Parameters")
        age = st.number_input("Age (years)", min_value=18, max_value=120, value=55, step=1)
        weight_kg = st.number_input("Weight (kg)", min_value=20.0, max_value=500.0, value=70.0, step=0.1, format="%.1f")
        sex = st.selectbox("Sex", options=["male", "female"], index=0)

    with col2:
        st.markdown("### Laboratory")
        serum_creatinine = st.number_input("Serum Creatinine (mg/dL)", min_value=0.1, max_value=30.0, value=1.0, step=0.1, format="%.1f")

    st.info("""
    **Clinical Note**: The Cockcroft-Gault equation is primarily used for drug dosing calculations.
    For eGFR estimation, the CKD-EPI or MDRD equations are generally preferred.
    """)

    if st.button("Calculate Creatinine Clearance", type="primary"):
        payload = {
            "age": age,
            "sex": sex,
            "weight_kg": weight_kg,
            "serum_creatinine": serum_creatinine
        }

        result = call_api("/api/v1/calculators/cockcroft-gault", payload)

        if result:
            crcl = result.get("crcl", 0)
            
            if crcl >= 60:
                box_type = "success"
            elif crcl >= 30:
                box_type = "warning"
            else:
                box_type = "danger"

            render_result_card(
                primary_metric="Creatinine Clearance",
                primary_value=f"{crcl} mL/min",
                secondary_metrics={
                    "Adjusted CrCl": f"{result['crcl_adjusted']} mL/min/1.73m²",
                    "Kidney Function": result["kidney_function"]
                },
                interpretation=f"""
                The estimated creatinine clearance is {crcl} mL/min, indicating {result['kidney_function']}.
                
                **Formula**: CrCl = [(140 - age) × weight × (0.85 if female)] / (72 × SCr)
                """,
                box_type=box_type
            )

    st.markdown("---")
    st.markdown("""
    **Reference**: Cockcroft DW, Gault MH. Nephron 1976; 16:31-41
    
    **Drug Dosing Implications**:
    - CrCl ≥90: Normal dosing
    - CrCl 60-89: May require dose adjustment
    - CrCl 30-59: Significant dose reduction often needed
    - CrCl 15-29: Very limited drugs, severe restrictions
    - CrCl <15: Dialysis considerations, very limited drugs
    
    **Common drugs requiring dose adjustment**: 
    - Antibiotics (aminoglycosides, vancomycin, fluoroquinolones)
    - Anticoagulants (DOACs, heparin)
    - Metformin
    - Many chemotherapeutic agents
    """)
