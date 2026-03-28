# HealthCalc Technical Specification

## 1. Overview

**Project Name**: HealthCalc  
**Type**: Clinical Calculator API & Dashboard  
**Core Functionality**: Provide validated medical calculators via REST API with a modern web interface  
**Target Users**: Healthcare professionals, researchers, medical students  
**Version**: 1.0.0

## 2. Technical Architecture

### Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Backend | FastAPI | REST API |
| Database | PostgreSQL | Usage logging |
| Frontend | Streamlit | Web UI |
| ORM | SQLAlchemy (async) | Database access |
| Validation | Pydantic v2 | Request/response schemas |

### Architecture Diagram

```
┌─────────────┐     HTTP/JSON     ┌─────────────┐     SQL     ┌────────────┐
│  Streamlit  │ ◄──────────────► │   FastAPI   │ ◄──────────► │ PostgreSQL │
│  Frontend   │                  │   Backend   │              │  Database  │
└─────────────┘                  └─────────────┘              └────────────┘
```

## 3. Clinical Calculators

### 3.1 ASCVD Risk Estimator

**Endpoint**: `POST /api/v1/calculators/ascvd`  
**Guidelines**: 2021 ACC/AHA Race-neutral equation

**Input Schema**:
```python
{
    "age": int (20-79),
    "sex": Literal["male", "female"],
    "total_cholesterol": float (mg/dL),
    "hdl_cholesterol": float (mg/dL),
    "systolic_bp": int (mmHg),
    "diastolic_bp": int (mmHg),
    "on_bp_treatment": bool,
    "diabetes": bool,
    "smoker": bool
}
```

**Output Schema**:
```python
{
    "ten_year_risk_percent": float,
    "risk_category": Literal["low", "borderline", "intermediate", "high"],
    "interpretation": str
}
```

**Risk Categories**:
| Category | Risk Range |
|----------|------------|
| Low | < 5% |
| Borderline | 5-7.5% |
| Intermediate | 7.5-20% |
| High | ≥ 20% |

### 3.2 CKD-EPI eGFR

**Endpoint**: `POST /api/v1/calculators/ckd-epi`  
**Guidelines**: 2021 Race-neutral CKD-EPI equation

**Formula**:
```
eGFR = 142 × min(Scr/κ,1)^α × max(Scr/κ,1)^-1.200 × 0.9938^Age × 1.012 [if female]
```

**Parameters**:
| Sex | κ | α |
|-----|---|---|
| Female | 0.7 | -0.241 |
| Male | 0.9 | -0.302 |

**CKD Stages**:
| Stage | eGFR (mL/min/1.73m²) |
|-------|---------------------|
| G1 | ≥ 90 |
| G2 | 60-89 |
| G3a | 45-59 |
| G3b | 30-44 |
| G4 | 15-29 |
| G5 | < 15 |

### 3.3 Wells Score

**Endpoint**: `POST /api/v1/calculators/wells`  
**Guidelines**: Wells 2000 criteria

#### DVT Criteria:
| Criterion | Points |
|-----------|--------|
| Active cancer | 1 |
| Paralysis or recent immobilization | 1 |
| Recently bedridden > 3 days or major surgery within 12 weeks | 1 |
| Localized tenderness along deep venous system | 1 |
| Entire leg swollen | 1 |
| Calf swelling > 3cm compared to asymptomatic leg | 1 |
| Pitting edema in symptomatic leg | 1 |
| Collateral superficial veins (non-varicose) | 1 |
| Previously documented DVT | 1 |

#### PE Criteria:
| Criterion | Points |
|-----------|--------|
| Clinical signs of DVT | 1 |
| PE more likely than alternative diagnosis | -2 |
| Heart rate > 100 bpm | 1 |
| Active cancer | 1 |
| Paralysis or recent immobilization | 1 |
| Recently bedridden > 3 days or major surgery within 12 weeks | 1 |
| Previously documented DVT | 1 |

#### Interpretation:
**DVT**:
- Score ≤ 0: DVT "unlikely" → D-dimer testing
- Score > 0: DVT "likely" → Compression ultrasonography

**PE**:
- Score ≤ 4: PE "unlikely" → D-dimer testing
- Score 4.5-6: PE "possible" → CTPA
- Score > 6: PE "likely" → CTPA ± echocardiography

### 3.4 Dyslipidemia (ESC 2019)

**Endpoint**: `POST /api/v1/calculators/dyslipidemia`  
**Guidelines**: 2019 ESC/EAS Guidelines

**LDL-C Targets**:
| Risk Category | LDL-C Target | Reduction |
|--------------|--------------|-----------|
| Very High | < 55 mg/dL | ≥ 50% |
| High | < 70 mg/dL | ≥ 50% |
| Moderate | < 100 mg/dL | 30-50% |
| Low | < 116 mg/dL | Lifestyle only |

**Statin Intensity**:
| Intensity | LDL Reduction |
|-----------|---------------|
| High | ≥ 50% |
| Moderate | 30-50% |
| Low | < 30% |
| None | Lifestyle only |

### 3.5 CHA₂DS₂-VASc

**Endpoint**: `POST /api/v1/calculators/cha2ds2-vasc`  
**Guidelines**: ESC 2020 AF Guidelines

| Factor | Points |
|--------|--------|
| Age ≥75 | 2 |
| Age 65-74 | 1 |
| Female sex | 1 |
| Congestive heart failure | 1 |
| Hypertension | 1 |
| Diabetes mellitus | 1 |
| Prior stroke/TIA/thromboembolism | 2 |
| Vascular disease (MI, PAD, aortic plaque) | 1 |

**Management**:
| Score | Recommendation |
|-------|---------------|
| 0 (male) | No antithrombotic |
| 1 (male) | Consider anticoagulation |
| ≥2 | Oral anticoagulation recommended |

### 3.6 HAS-BLED

**Endpoint**: `POST /api/v1/calculators/has-bled`  
**Guidelines**: ESC 2020 AF Guidelines

| Factor | Points |
|--------|--------|
| Hypertension (SBP > 160 mmHg) | 1 |
| Abnormal renal or liver function | 1 |
| Prior stroke | 1 |
| Prior bleeding or predisposition | 1 |
| Labile INR | 1 |
| Elderly (> 65 years) | 1 |
| Drugs (antiplatelets/NSAIDs) or alcohol > 8 drinks/week | 1 |

**Bleeding Risk**:
| Score | Risk Level | Major Bleed Rate |
|-------|------------|------------------|
| 0 | Low | 0.9/100 pt-years |
| 1 | Low-Moderate | 2.9/100 pt-years |
| 2 | Moderate | 4.1/100 pt-years |
| 3 | High | 6.0/100 pt-years |
| ≥4 | Very High | 10.1/100 pt-years |

### 3.7 BMI & BSA

**Endpoint**: `POST /api/v1/calculators/bmi-bsa`

**Formulas**:
```
BMI = weight(kg) / height(m)²

BSA (DuBois) = 0.007184 × weight^0.425 × height^0.725

Ideal Weight (Devine) = 50 + 2.3 × ((height_inches - 60) / 2) [male]
Ideal Weight (Devine) = 45.5 + 2.2 × ((height_inches - 60) / 2) [female]

Adjusted Weight (for obese) = Ideal Weight + 0.4 × (Actual Weight - Ideal Weight)
```

**BMI Categories**:
| Category | BMI (kg/m²) |
|----------|-------------|
| Underweight | < 18.5 |
| Normal | 18.5 - 24.9 |
| Overweight | 25 - 29.9 |
| Obese | ≥ 30 |

### 3.8 Cockcroft-Gault

**Endpoint**: `POST /api/v1/calculators/cockcroft-gault`

**Formula**:
```
CrCl = [(140 - age) × weight(kg) × (0.85 if female)] / (72 × SCr mg/dL)
```

**BSA-Adjusted CrCl**:
```
CrCl_adj = (CrCl / BSA) × 1.73
```

## 4. Database Schema

### Table: api_usage_logs

```sql
CREATE TABLE api_usage_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    calculator_name VARCHAR(50) NOT NULL,
    input_params JSONB NOT NULL,
    result JSONB NOT NULL,
    calculation_time_ms FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_calculator_name ON api_usage_logs(calculator_name);
CREATE INDEX idx_created_at ON api_usage_logs(created_at);
```

**Privacy Note**: No PII is stored. Only clinical parameters are logged with timestamps for anonymous usage analytics.

## 5. API Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/health` | Health check with version info |
| GET | `/api/v1/calculators` | List all available calculators |
| POST | `/api/v1/calculators/ascvd` | ASCVD 10-year risk |
| POST | `/api/v1/calculators/ckd-epi` | CKD-EPI eGFR |
| POST | `/api/v1/calculators/wells` | Wells score (DVT/PE) |
| POST | `/api/v1/calculators/dyslipidemia` | ESC dyslipidemia treatment |
| POST | `/api/v1/calculators/cha2ds2-vasc` | AF stroke risk |
| POST | `/api/v1/calculators/has-bled` | Bleeding risk |
| POST | `/api/v1/calculators/bmi-bsa` | BMI and BSA |
| POST | `/api/v1/calculators/cockcroft-gault` | Creatinine clearance |

## 6. Frontend Components

### Pages
- Each calculator has its own dedicated page
- Sidebar navigation for calculator selection
- Input forms with real-time validation
- Result display with risk stratification color coding
- Interpretation guides and clinical notes
- Reference guidelines for each calculator

### UI Features
- Modern, clean design with medical blue color scheme (#0066CC)
- Responsive layout for various screen sizes
- Color-coded risk levels:
  - 🟢 Green: Low risk / Normal
  - 🟡 Yellow: Borderline / Moderate risk
  - 🔴 Red: High risk / Abnormal
- Disclaimer notices on all pages

## 7. Testing Strategy

### Unit Tests
- Calculator formula accuracy validation
- Input validation edge cases
- Boundary condition testing
- Sex-specific calculations

### Test Coverage
| Calculator | Test Cases |
|------------|------------|
| ASCVD | Low/High risk patients |
| CKD-EPI | Normal, moderate, severe CKD |
| Wells | DVT/PE probability levels |
| Dyslipidemia | All risk categories |
| CHA₂DS₂-VASc | High score, low score |
| HAS-BLED | High, low bleeding risk |
| BMI/BSA | Normal, obese patients |
| Cockcroft-Gault | Normal, reduced CrCl |

## 8. Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | postgresql+asyncpg://postgres:postgres@localhost:5432/healthcalc |
| `LOG_REQUESTS` | Enable API request logging | true |
| `CORS_ORIGINS` | Allowed CORS origins | ["http://localhost:8501", "http://localhost:3000"] |
| `APP_NAME` | Application name | HealthCalc API |
| `APP_VERSION` | Application version | 1.0.0 |

## 9. Performance Requirements

- API response time: < 100ms for calculations
- Concurrent users: Support 100+ simultaneous connections
- Database queries: Async with connection pooling (pool_size=10, max_overflow=20)
- Stateless API design for horizontal scaling

## 10. Security Considerations

1. **Input Validation**: All inputs validated via Pydantic schemas
2. **SQL Injection**: Protected via SQLAlchemy ORM
3. **CORS**: Configured for specific allowed origins
4. **Logging**: No PII stored; only clinical parameters
5. **Rate Limiting**: Not implemented (future enhancement)

## 11. Future Enhancements

- [ ] User authentication and authorization
- [ ] Additional clinical calculators
- [ ] PDF report generation
- [ ] API rate limiting
- [ ] Admin dashboard for usage analytics
- [ ] Export usage data to CSV/Excel
- [ ] Docker Compose deployment
- [ ] Kubernetes Helm chart

## 12. Dependencies

### Backend
```
fastapi==0.109.0
uvicorn[standard]==0.27.0
sqlalchemy[asyncio]==2.0.25
asyncpg==0.29.0
pydantic==2.5.3
pydantic-settings==2.1.0
python-dotenv==1.0.0
```

### Frontend
```
streamlit==1.30.0
requests==2.31.0
```

### Development
```
pytest==7.4.0
pytest-cov==4.1.0
```

## 13. Glossary

| Term | Definition |
|------|------------|
| ASCVD | Atherosclerotic Cardiovascular Disease |
| eGFR | Estimated Glomerular Filtration Rate |
| CKD | Chronic Kidney Disease |
| DVT | Deep Vein Thrombosis |
| PE | Pulmonary Embolism |
| BSA | Body Surface Area |
| BMI | Body Mass Index |
| CrCl | Creatinine Clearance |
| LDL-C | Low-Density Lipoprotein Cholesterol |
| HDL-C | High-Density Lipoprotein Cholesterol |
| AF | Atrial Fibrillation |
| DOAC | Direct Oral Anticoagulant |
