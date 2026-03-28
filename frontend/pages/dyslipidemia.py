import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.ui_components import render_calculator_header, render_result_card


def render_page(call_api):
    render_calculator_header(
        "Dyslipidemia Management",
        "ESC 2019 Guidelines lipid treatment algorithm",
        "💊"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Lipid Panel")
        total_cholesterol = st.number_input("Total Cholesterol (mg/dL)", min_value=100, max_value=600, value=220, step=1)
        ldl_cholesterol = st.number_input("LDL Cholesterol (mg/dL)", min_value=10, max_value=500, value=140, step=1)
        hdl_cholesterol = st.number_input("HDL Cholesterol (mg/dL)", min_value=10, max_value=150, value=45, step=1)
        triglycerides = st.number_input("Triglycerides (mg/dL)", min_value=30, max_value=2000, value=150, step=1)

    with col2:
        st.markdown("### Patient Factors")
        age = st.number_input("Age (years)", min_value=40, max_value=100, value=55, step=1)
        total_cv_risk = st.selectbox(
            "Cardiovascular Risk",
            options=["low", "moderate", "high", "very_high"],
            index=1,
            format_func=lambda x: x.replace("_", " ").title()
        )
        
        st.markdown("### Comorbidities")
        col3, col4 = st.columns(2)
        with col3:
            diabetes = st.checkbox("Diabetes")
            hypertensive = st.checkbox("Hypertension")
        
        with col4:
            smoker = st.checkbox("Smoker")
            familial_hc = st.checkbox("Familial Hypercholesterolemia")

    if st.button("Calculate Treatment Goals", type="primary"):
        payload = {
            "total_cholesterol": total_cholesterol,
            "ldl_cholesterol": ldl_cholesterol,
            "hdl_cholesterol": hdl_cholesterol,
            "triglycerides": triglycerides,
            "age": age,
            "total_cv_risk": total_cv_risk,
            "diabetes": diabetes,
            "familial_hypercholesterolemia": familial_hc,
            "hypertensive": hypertensive,
            "smoker": smoker
        }

        result = call_api("/api/v1/calculators/dyslipidemia", payload)

        if result:
            risk = result.get("cv_risk_category", "").lower()
            
            if risk in ["very high", "high"]:
                box_type = "danger"
            elif risk == "moderate":
                box_type = "warning"
            else:
                box_type = "success"

            statin_map = {
                "high": "High-intensity statin (≥50% LDL reduction)",
                "moderate": "Moderate-intensity statin (30-50% LDL reduction)",
                "low": "Low-intensity statin (<30% LDL reduction)",
                "none": "Lifestyle modifications only"
            }

            notes_html = "<br>".join([f"• {note}" for note in result.get("notes", [])])

            st.markdown(f"""
            <div class="result-card">
                <div class="metric-label">LDL-C Target</div>
                <div class="metric-value">{result['ldl_target']} mg/dL</div>
                <div style="margin-top: 1rem; font-size: 1rem;">
                    <strong>CV Risk:</strong> {result['cv_risk_category']}<br>
                    <strong>Treatment Goal:</strong> {result['treatment_goal']}<br>
                    <strong>Statin Intensity:</strong> {statin_map.get(result['statin_recommendation'], 'N/A')}
                </div>
            </div>
            """, unsafe_allow_html=True)

            if notes_html:
                st.markdown(f'<div class="info-box"><strong>Clinical Notes:</strong><br>{notes_html}</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    **Reference**: 2019 ESC/EAS Guidelines for the management of dyslipidaemias
    
    **LDL-C Targets**:
    - Very high risk: <55 mg/dL (or ≥50% reduction)
    - High risk: <70 mg/dL (or ≥50% reduction)
    - Moderate risk: <100 mg/dL
    - Low risk: <116 mg/dL
    
    **High-intensity statins**: Atorvastatin 40-80mg, Rosuvastatin 20-40mg
    **Moderate-intensity statins**: Atorvastatin 10-20mg, Rosuvastatin 5-10mg
    """)
