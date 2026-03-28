import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.ui_components import render_calculator_header, render_result_card


def render_page(call_api):
    render_calculator_header(
        "Wells Score",
        "Clinical prediction rule for DVT and pulmonary embolism risk stratification",
        "🩻"
    )

    calculator_type = st.selectbox(
        "Select Wells Score Type",
        options=[("dvt", "Deep Vein Thrombosis (DVT)"), ("pe", "Pulmonary Embolism (PE)")],
        format_func=lambda x: x[1],
        index=0
    )[0]

    st.markdown("### Clinical Criteria")

    if calculator_type == "dvt":
        col1, col2 = st.columns(2)
        with col1:
            active_cancer = st.checkbox("Active cancer treatment")
            paralysis = st.checkbox("Paralysis or recent immobilization")
            recently_bedridden = st.checkbox("Recently bedridden > 3 days or major surgery within 12 weeks")
            localized_tenderness = st.checkbox("Localized tenderness along deep venous system")
            entire_leg_swelling = st.checkbox("Entire leg swollen")
        
        with col2:
            calf_swelling = st.checkbox("Calf swelling > 3cm compared to asymptomatic leg")
            pitting_edema = st.checkbox("Pitting edema in symptomatic leg")
            collateral_veins = st.checkbox("Collateral superficial veins (non-varicose)")
            previously_documented = st.checkbox("Previously documented DVT")
        
        payload_base = {
            "calculator_type": "dvt",
            "active_cancer": active_cancer,
            "paralysis": paralysis,
            "recently_bedridden": recently_bedridden,
            "localized_tenderness": localized_tenderness,
            "entire_leg_swelling": entire_leg_swelling,
            "calf_swelling_3cm": calf_swelling,
            "pitting_edema": pitting_edema,
            "collateral_veins": collateral_veins,
            "previously_documented": previously_documented,
            "tachycardia": False,
            "clinical_signs_dvt": False,
            "alternative_diagnosis": False
        }
    else:
        col1, col2 = st.columns(2)
        with col1:
            active_cancer = st.checkbox("Active cancer treatment")
            paralysis = st.checkbox("Paralysis or recent immobilization")
            recently_bedridden = st.checkbox("Recently bedridden > 3 days or major surgery within 12 weeks")
            previously_documented = st.checkbox("Previously documented DVT")
            tachycardia = st.checkbox("Heart rate > 100 bpm")
        
        with col2:
            clinical_signs_dvt = st.checkbox("Clinical signs of DVT")
            alternative_diagnosis = st.checkbox("Alternative diagnosis as likely or more than PE")

        st.info("Note: In PE Wells score, absence of an alternative diagnosis better than PE adds -2 points")
        
        payload_base = {
            "calculator_type": "pe",
            "active_cancer": active_cancer,
            "paralysis": paralysis,
            "recently_bedridden": recently_bedridden,
            "previously_documented": previously_documented,
            "tachycardia": tachycardia,
            "clinical_signs_dvt": clinical_signs_dvt,
            "alternative_diagnosis": alternative_diagnosis,
            "localized_tenderness": False,
            "entire_leg_swelling": False,
            "calf_swelling_3cm": False,
            "pitting_edema": False,
            "collateral_veins": False
        }

    if st.button("Calculate Wells Score", type="primary"):
        result = call_api("/api/v1/calculators/wells", payload_base)

        if result:
            probability = result.get("probability", "").upper().replace("_", " ")
            
            if probability == "UNLIKELY":
                box_type = "success"
            elif probability == "PROBABLE":
                box_type = "warning"
            else:
                box_type = "danger"

            render_result_card(
                primary_metric=f"Wells Score ({calculator_type.upper()})",
                primary_value=f"{result['score']} points",
                secondary_metrics={
                    "Probability": probability
                },
                interpretation=f"{result['interpretation']}\n\n**Recommended Workup**: {result['recommended_workup']}",
                box_type=box_type
            )

    st.markdown("---")
    st.markdown("""
    **Reference**: Wells PS, et al. Thrombosis and Haemostasis 2000; 83:416-420
    
    **DVT Interpretation**:
    - Score ≤ 0: DVT "unlikely" → D-dimer testing
    - Score > 0: DVT "likely" → Compression ultrasonography
    
    **PE Interpretation**:
    - Score ≤ 4: PE "unlikely" → D-dimer testing
    - Score 4.5-6: PE "possible" → CTPA
    - Score > 6: PE "likely" → CTPA ± echocardiography
    """)
