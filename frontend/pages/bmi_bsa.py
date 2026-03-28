import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.ui_components import render_calculator_header, render_result_card


def render_page(call_api):
    render_calculator_header(
        "BMI & Body Surface Area Calculator",
        "Body mass index and DuBois body surface area calculations",
        "⚖️"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Measurements")
        weight_kg = st.number_input("Weight (kg)", min_value=20.0, max_value=500.0, value=75.0, step=0.1, format="%.1f")
        height_cm = st.number_input("Height (cm)", min_value=50.0, max_value=300.0, value=175.0, step=0.1, format="%.1f")

    with col2:
        st.markdown("### Quick Reference")
        st.markdown("""
        | Category | BMI (kg/m²) |
        |---------|-------------|
        | Underweight | < 18.5 |
        | Normal | 18.5 - 24.9 |
        | Overweight | 25 - 29.9 |
        | Obese | ≥ 30 |
        """)

    if st.button("Calculate BMI & BSA", type="primary"):
        payload = {
            "weight_kg": weight_kg,
            "height_cm": height_cm
        }

        result = call_api("/api/v1/calculators/bmi-bsa", payload)

        if result:
            bmi = result.get("bmi", 0)
            category = result.get("bmi_category", "").lower()

            if category == "normal weight":
                box_type = "success"
            elif category == "underweight":
                box_type = "warning"
            else:
                box_type = "warning"

            st.markdown(f"""
            <div class="result-card">
                <div class="metric-label">Body Mass Index</div>
                <div class="metric-value">{bmi} kg/m²</div>
                <div style="margin-top: 1rem; font-size: 1.2rem;">
                    <strong>Category:</strong> {result['bmi_category']}
                </div>
            </div>
            """, unsafe_allow_html=True)

            col3, col4, col5 = st.columns(3)
            with col3:
                st.metric("Body Surface Area", f"{result['bsa']} m²")
            with col4:
                st.metric("Ideal Weight", f"{result['ideal_weight_kg']} kg")
            with col5:
                st.metric("Adjusted Weight", f"{result['adjusted_weight_kg']} kg")

            interpretation = f"""
            The patient's BMI of {bmi} kg/m² falls in the '{result['bmi_category']}' category.
            
            **Formulas used**:
            - BMI = weight(kg) / height(m)²
            - BSA (DuBois) = 0.007184 × weight^0.425 × height^0.725
            - Ideal Weight (Devine) varies by sex based on height
            """
            st.info(interpretation)

    st.markdown("---")
    st.markdown("""
    **Reference**: DuBois D, DuBois EF. Arch Intern Med 1916; 17:863-871
    
    **Clinical Applications of BSA**:
    - Chemotherapy dosing
    - Glucocorticoid dosing
    - Cardiac output estimation (Fick principle)
    - Burn surface area estimation
    """)
