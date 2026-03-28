# HealthCalc - Clinical Calculators API

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A comprehensive FastAPI backend with Streamlit frontend providing validated clinical calculators for healthcare professionals.

## 🎯 Features

### Clinical Calculators

| Calculator | Description | Guidelines |
|------------|-------------|------------|
| **ASCVD Risk** | 10-year cardiovascular risk | 2021 Race-neutral equation |
| **CKD-EPI eGFR** | Kidney function estimation | 2021 Race-free equation |
| **Wells Score** | DVT & PE risk stratification | Wells 2000 criteria |
| **Dyslipidemia** | Lipid treatment algorithm | ESC 2019 Guidelines |
| **CHA₂DS₂-VASc** | Atrial fibrillation stroke risk | ESC 2020 Guidelines |
| **HAS-BLED** | Bleeding risk assessment | ESC 2020 Guidelines |
| **BMI & BSA** | Body metrics calculation | DuBois formula |
| **Cockcroft-Gault** | Drug dosing clearance | Cockcroft-Gault 1976 |

### Key Features

- **RESTful API** built with FastAPI
- **Modern UI** with Streamlit
- **PostgreSQL** for anonymous usage logging
- **Async architecture** for high performance
- **Comprehensive tests** with pytest
- **Input validation** with Pydantic

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- PostgreSQL 14+ (or Docker)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/seth21/HealthCalc.git
   cd HealthCalc
   ```

2. **Setup Database**
   ```bash
   # Option A: Docker (Optionally, create a specific network with --network mynet)
   docker run -d \
      --name postgres_db \
      -p 5432:5432 \
      -e POSTGRES_PASSWORD=postgres \
      -e POSTGRES_DB=healthcalc \
      postgres:15
   
   # Option B: Manual
   createdb healthcalc
   ```

3. **Setup Backend**
   ```bash
   cd backend
   
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Configure environment
   cp .env.example .env
   # Edit .env with your database credentials
   
   # Run server
   python run.py
   ```
   API available at: http://localhost:8000
   API docs at: http://localhost:8000/docs

4. **Setup Frontend**
   ```bash
   cd frontend
   
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Run Streamlit
   streamlit run app.py
   ```
   Frontend available at: http://localhost:8501

## 📡 API Reference

### Base URL
```
http://localhost:8000/api/v1
```

### Endpoints

#### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "calculators": ["ascvd", "ckd_epi", "wells", "dyslipidemia", "cha2ds2vasc", "hasbled", "bmi_bsa", "cockcroft_gault"]
}
```

#### List Calculators
```http
GET /calculators
```

**Response:**
```json
{
  "calculators": [
    {"name": "ascvd", "description": "10-year ASCVD risk estimator..."},
    {"name": "ckd_epi", "description": "CKD-EPI 2021 race-neutral eGFR..."}
  ]
}
```

#### Calculate ASCVD Risk
```http
POST /calculators/ascvd
Content-Type: application/json

{
  "age": 55,
  "sex": "male",
  "total_cholesterol": 200,
  "hdl_cholesterol": 50,
  "systolic_bp": 120,
  "diastolic_bp": 80,
  "on_bp_treatment": false,
  "diabetes": false,
  "smoker": false
}
```

**Response:**
```json
{
  "ten_year_risk_percent": 5.2,
  "risk_category": "borderline",
  "interpretation": "Borderline 10-year ASCVD risk (5-7.5%). Consider risk factor modification."
}
```

### Example: Using cURL

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Calculate eGFR
curl -X POST http://localhost:8000/api/v1/calculators/ckd-epi \
  -H "Content-Type: application/json" \
  -d '{"age": 55, "sex": "male", "serum_creatinine": 1.0}'

# Calculate Wells Score for DVT
curl -X POST http://localhost:8000/api/v1/calculators/wells \
  -H "Content-Type: application/json" \
  -d '{
    "calculator_type": "dvt",
    "active_cancer": false,
    "paralysis": false,
    "recently_bedridden": false,
    "localized_tenderness": true,
    "entire_leg_swelling": true,
    "calf_swelling_3cm": true,
    "pitting_edema": true,
    "collateral_veins": false,
    "previously_documented": false,
    "tachycardia": false,
    "clinical_signs_dvt": false,
    "alternative_diagnosis": false
  }'
```

## 🧪 Testing

```bash
# Run all tests
cd tests
pytest test_calculators.py -v

# Run with coverage
pytest --cov=backend tests/
```

## 📁 Project Structure

```
HealthCalc/
├── backend/
│   ├── app/
│   │   ├── calculators/       # Calculator implementations
│   │   │   ├── ascvd.py
│   │   │   ├── ckd_epi.py
│   │   │   ├── wells.py
│   │   │   ├── dyslipidemia.py
│   │   │   ├── cha2ds2vasc.py
│   │   │   ├── hasbled.py
│   │   │   ├── bmi_bsa.py
│   │   │   └── cockcroft_gault.py
│   │   ├── routers/          # API endpoints
│   │   ├── schemas/          # Pydantic models
│   │   ├── models/           # SQLAlchemy models
│   │   ├── middleware/       # Logging middleware
│   │   ├── config.py         # Configuration
│   │   └── database.py       # Database setup
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── app.py                # Main Streamlit app
│   ├── pages/                # Calculator pages
│   ├── components/           # UI components
│   └── requirements.txt
├── tests/
│   └── test_calculators.py
├── SPEC.md                   # Technical specification
├── LICENSE.md                # MIT License
└── README.md
```

## 🔒 Security & Privacy

- **No PII stored**: Only clinical parameters logged
- **Input validation**: All inputs validated with Pydantic
- **CORS configured**: Only allowed origins can access API
- **No patient identifiers**: Anonymous usage metrics only

## ⚠️ Disclaimer

**Medical Disclaimer**: These calculators are for educational and research purposes only. They are not intended to replace clinical judgment or serve as medical advice. Always apply professional medical knowledge when making clinical decisions. The developers assume no liability for outcomes resulting from the use of these tools.

## 📚 References

- [2013 ACC/AHA Guideline on Cardiovascular Risk Assessment](https://doi.org/10.1161/01.cir.0000437741.48606.98)
- [CKD-EPI Creatinine Equation 2021](https://kidney.org/ckd-epi-creatinine-equation-2021)
- [Wells Score for DVT/PE](https://doi.org/10.1055/s-0038-1651495)
- [2019 ESC/EAS Dyslipidemia Guidelines](https://doi.org/10.1093/eurheartj/ehz455)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see [LICENSE.md](LICENSE.md) for details.

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/your-username/HealthCalc/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-username/HealthCalc/discussions)

---

Built with ❤️ for healthcare professionals
