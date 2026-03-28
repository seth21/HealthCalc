import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.ui_components import render_calculator_header, render_result_card


def render_page(call_api):
    render_calculator_header(
        "ASCVD Risk Calculator",
        "10-year atherosclerotic cardiovascular disease risk estimation (Race-neutral 2021 formula)",
        "❤️"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Demographics")
        age = st.number_input("Age (20-79 years)", min_value=20, max_value=79, value=55, step=1)
        sex = st.selectbox("Sex", options=["male", "female"], index=0)

    with col2:
        st.markdown("### Lipid Panel")
        total_cholesterol = st.number_input("Total Cholesterol (mg/dL)", min_value=100, max_value=500, value=200, step=1)
        hdl_cholesterol = st.number_input("HDL Cholesterol (mg/dL)", min_value=20, max_value=150, value=50, step=1)

    st.markdown("### Blood Pressure & Comorbidities")
    col3, col4, col5, col6 = st.columns(4)

    with col3:
        systolic_bp = st.number_input("Systolic BP (mmHg)", min_value=90, max_value=200, value=120, step=1)

    with col4:
        diastolic_bp = st.number_input("Diastolic BP (mmHg)", min_value=40, max_value=130, value=80, step=1)

    with col5:
        on_bp_treatment = st.checkbox("On BP Treatment")

    with col6:
        diabetes = st.checkbox("Diabetes")

    col7, col8 = st.columns(2)
    with col7:
        smoker = st.checkbox("Current Smoker")

    if st.button("Calculate ASCVD Risk", type="primary"):
        payload = {
            "age": age,
            "sex": sex,
            "total_cholesterol": total_cholesterol,
            "hdl_cholesterol": hdl_cholesterol,
            "systolic_bp": systolic_bp,
            "diastolic_bp": diastolic_bp,
            "on_bp_treatment": on_bp_treatment,
            "diabetes": diabetes,
            "smoker": smoker
        }

        result = call_api("/api/v1/calculators/ascvd", payload)

        if result:
            risk_category = result.get("risk_category", "").upper()
            
            if risk_category == "LOW":
                box_type = "success"
            elif risk_category in ["BORDERLINE", "INTERMEDIATE"]:
                box_type = "warning"
            else:
                box_type = "danger"

            render_result_card(
                primary_metric="10-Year ASCVD Risk",
                primary_value=f"{result['ten_year_risk_percent']}%",
                secondary_metrics={
                    "Risk Category": risk_category
                },
                interpretation=result["interpretation"],
                box_type=box_type
            )

    st.markdown("---")
    st.markdown("""
    **Reference**: 2021 ACC/AHA Guideline on the Assessment of Cardiovascular Risk
    
    **Disclaimer**: This calculator uses a race-neutral equation. For patients with 
    documented ASCVD, they are automatically considered high risk regardless of calculated score.
    """)
