import streamlit as st
import requests
from typing import Optional

API_BASE_URL = "http://localhost:8000"


def check_api_health() -> bool:
    try:
        response = requests.get(f"{API_BASE_URL}/api/v1/health", timeout=5)
        return response.status_code == 200
    except:
        return False


def call_api(endpoint: str, payload: dict) -> Optional[dict]:
    try:
        response = requests.post(
            f"{API_BASE_URL}{endpoint}",
            json=payload,
            timeout=30
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API Error: {response.status_code}")
            return None
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to API. Please ensure the backend is running on port 8000.")
        return None
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return None


st.set_page_config(
    page_title="HealthCalc - Clinical Calculators",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #0066CC;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .result-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #aaa;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
    }
    .stButton > button {
        background-color: #0066CC;
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 8px;
        font-weight: 600;
        width: 100%;
    }
    .stButton > button:hover {
        background-color: #0052a3;
    }
    .info-box {
        background-color: #f0f7ff;
        color: #000000;
        border-left: 4px solid #0066CC;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        color: #000000;
        margin: 1rem 0;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        color: #000000;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .danger-box {
        background-color: #f8d7da;
        color: #000000;
        border-left: 4px solid #dc3545;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


PAGES = {
    "ASCVD Risk Calculator": "pages/ascvd.py",
    "CKD-EPI eGFR Calculator": "pages/ckd_epi.py",
    "Wells Score": "pages/wells.py",
    "Dyslipidemia (ESC 2019)": "pages/dyslipidemia.py",
    "CHA₂DS₂-VASc Score": "pages/cha2ds2vasc.py",
    "HAS-BLED Score": "pages/hasbled.py",
    "BMI & BSA Calculator": "pages/bmi_bsa.py",
    "Cockcroft-Gault CrCl": "pages/cockcroft_gault.py",
}

with st.sidebar:
    st.markdown("### 🩺 HealthCalc")
    st.markdown("Clinical calculators for healthcare professionals")
    
    st.markdown("---")
    
    selected_page = st.selectbox(
        "Select Calculator",
        options=list(PAGES.keys()),
        index=0
    )
    
    st.markdown("---")
    
    if check_api_health():
        st.success("✓ API Connected")
    else:
        st.error("✗ API Offline")
        st.caption("Start backend: `cd backend && python run.py`")
    
    st.markdown("---")
    st.markdown("""
    **Disclaimer**: These calculators are for educational purposes only. 
    Always apply clinical judgment when making medical decisions.
    """)

if selected_page == "ASCVD Risk Calculator":
    from pages.ascvd import render_page
elif selected_page == "CKD-EPI eGFR Calculator":
    from pages.ckd_epi import render_page
elif selected_page == "Wells Score":
    from pages.wells import render_page
elif selected_page == "Dyslipidemia (ESC 2019)":
    from pages.dyslipidemia import render_page
elif selected_page == "CHA₂DS₂-VASc Score":
    from pages.cha2ds2vasc import render_page
elif selected_page == "HAS-BLED Score":
    from pages.hasbled import render_page
elif selected_page == "BMI & BSA Calculator":
    from pages.bmi_bsa import render_page
elif selected_page == "Cockcroft-Gault CrCl":
    from pages.cockcroft_gault import render_page

try:
    render_page(call_api)
except Exception as e:
    st.error(f"Error loading page: {str(e)}")
