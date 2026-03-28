from pydantic import BaseModel, Field, field_validator
from typing import Literal, Optional
from enum import Enum


class RiskCategory(str, Enum):
    LOW = "low"
    BORDERLINE = "borderline"
    INTERMEDIATE = "intermediate"
    HIGH = "high"


class ProbabilityLevel(str, Enum):
    UNLIKELY = "unlikely"
    PROBABLE = "probable"
    MOST_PROBABLE = "most_probable"


class StatinIntensity(str, Enum):
    HIGH = "high"
    MODERATE = "moderate"
    LOW = "low"
    NONE = "none"


class ASCVDInput(BaseModel):
    age: int = Field(..., ge=20, le=79, description="Age in years (20-79)")
    sex: Literal["male", "female"]
    total_cholesterol: float = Field(..., ge=100, le=500, description="Total cholesterol in mg/dL")
    hdl_cholesterol: float = Field(..., ge=20, le=150, description="HDL cholesterol in mg/dL")
    systolic_bp: int = Field(..., ge=90, le=200, description="Systolic blood pressure in mmHg")
    diastolic_bp: int = Field(..., ge=40, le=130, description="Diastolic blood pressure in mmHg")
    on_bp_treatment: bool = Field(default=False, description="Currently on antihypertensive treatment")
    diabetes: bool = Field(default=False, description="Has diabetes mellitus")
    smoker: bool = Field(default=False, description="Current smoker")


class ASCVDResult(BaseModel):
    ten_year_risk_percent: float = Field(..., description="10-year ASCVD risk percentage")
    risk_category: RiskCategory = Field(..., description="Risk category")
    interpretation: str = Field(..., description="Clinical interpretation")


class CKDEPIInput(BaseModel):
    age: int = Field(..., ge=18, le=120, description="Age in years")
    sex: Literal["male", "female"]
    serum_creatinine: float = Field(..., ge=0.1, le=30.0, description="Serum creatinine in mg/dL")


class CKDResult(BaseModel):
    egfr: float = Field(..., description="Estimated GFR in mL/min/1.73m²")
    ckd_stage: str = Field(..., description="CKD stage description")
    stage_number: int = Field(..., description="CKD stage number (1-5)")


class WellsInput(BaseModel):
    calculator_type: Literal["dvt", "pe"] = Field(..., description="Wells score type")
    active_cancer: bool = Field(default=False, description="Active cancer treatment")
    paralysis: bool = Field(default=False, description="Paralysis or recent immobilization")
    recently_bedridden: bool = Field(default=False, description="Recently bedridden > 3 days or major surgery within 12 weeks")
    localized_tenderness: bool = Field(default=False, description="Localized tenderness along deep venous system")
    entire_leg_swelling: bool = Field(default=False, description="Entire leg swollen")
    calf_swelling_3cm: bool = Field(default=False, description="Calf swelling > 3cm compared to asymptomatic leg")
    pitting_edema: bool = Field(default=False, description="Pitting edema in symptomatic leg")
    collateral_veins: bool = Field(default=False, description="Collateral superficial veins (non-varicose)")
    previously_documented: bool = Field(default=False, description="Previously documented DVT")
    alternative_diagnosis: bool = Field(default=False, description="Alternative diagnosis as likely or more than PE")
    tachycardia: bool = Field(default=False, description="Heart rate > 100 bpm (PE only)")
    clinical_signs_dvt: bool = Field(default=False, description="Clinical signs of DVT (PE only)")


class WellsResult(BaseModel):
    score: float = Field(..., description="Total Wells score")
    probability: ProbabilityLevel = Field(..., description="Probability classification")
    interpretation: str = Field(..., description="Clinical interpretation")
    recommended_workup: str = Field(..., description="Recommended diagnostic workup")


class DyslipidemiaInput(BaseModel):
    total_cholesterol: float = Field(..., ge=100, le=600, description="Total cholesterol in mg/dL")
    ldl_cholesterol: float = Field(..., ge=10, le=500, description="LDL cholesterol in mg/dL")
    hdl_cholesterol: float = Field(..., ge=10, le=150, description="HDL cholesterol in mg/dL")
    triglycerides: float = Field(..., ge=30, le=2000, description="Triglycerides in mg/dL")
    age: int = Field(..., ge=40, le=100, description="Age in years")
    total_cv_risk: Literal["low", "moderate", "high", "very_high"] = Field(
        default="moderate", description="Overall cardiovascular risk"
    )
    diabetes: bool = Field(default=False, description="Has diabetes")
    familial_hypercholesterolemia: bool = Field(default=False, description="Familial hypercholesterolemia")
    hypertensive: bool = Field(default=False, description="Hypertension")
    smoker: bool = Field(default=False, description="Current smoker")


class DyslipidemiaResult(BaseModel):
    cv_risk_category: str = Field(..., description="Cardiovascular risk category")
    ldl_target: float = Field(..., description="Target LDL-C in mg/dL")
    ldl_target_unit: str = Field(default="mg/dL", description="Unit for LDL target")
    statin_recommendation: StatinIntensity = Field(..., description="Recommended statin intensity")
    treatment_goal: str = Field(..., description="Treatment goal description")
    notes: list[str] = Field(default_factory=list, description="Clinical notes")


class CHA2DS2VAScInput(BaseModel):
    age: int = Field(..., ge=18, le=120, description="Age in years")
    sex: Literal["male", "female"]
    chf: bool = Field(default=False, description="Congestive heart failure")
    hypertension: bool = Field(default=False, description="Hypertension")
    diabetes: bool = Field(default=False, description="Diabetes mellitus")
    stroke_tia_thromboembolism: bool = Field(default=False, description="Prior stroke, TIA, or thromboembolism")
    vascular_disease: bool = Field(default=False, description="Vascular disease (MI, PAD, aortic plaque)")
    age_65_74: bool = Field(default=False, description="Age 65-74")
    female: bool = Field(default=False, description="Female sex")


class CHA2DS2VAScResult(BaseModel):
    score: int = Field(..., description="CHA2DS2-VASc score")
    stroke_risk: str = Field(..., description="Stroke risk level")
    interpretation: str = Field(..., description="Clinical interpretation")
    anticoagulation_recommended: bool = Field(..., description="Whether anticoagulation is recommended")


class HASBLEDInput(BaseModel):
    hypertension: bool = Field(default=False, description="Uncontrolled hypertension (SBP > 160)")
    abnormal_renal_liver: bool = Field(default=False, description="Abnormal renal or liver function")
    stroke: bool = Field(default=False, description="Prior stroke")
    bleeding: bool = Field(default=False, description="Prior bleeding or predisposition")
    lab_inr_unstable: bool = Field(default=False, description="Labile INR or high INR")
    elderly: bool = Field(default=False, description="Age > 65")
    drugs_alcohol: bool = Field(default=False, description="Drugs (antiplateles/NSAIDs) or alcohol > 8 drinks/week")


class HASBLEDResult(BaseModel):
    score: int = Field(..., description="HAS-BLED score")
    bleeding_risk: str = Field(..., description="Bleeding risk level")
    interpretation: str = Field(..., description="Clinical interpretation")
    major_bleed_rate: float = Field(..., description="Estimated major bleeding rate per 100 patient-years")


class BMIInput(BaseModel):
    weight_kg: float = Field(..., ge=20, le=500, description="Weight in kilograms")
    height_cm: float = Field(..., ge=50, le=300, description="Height in centimeters")


class BMIResult(BaseModel):
    bmi: float = Field(..., description="Body Mass Index")
    bmi_category: str = Field(..., description="BMI category")
    bsa: float = Field(..., description="Body Surface Area (DuBois formula) in m²")
    ideal_weight_kg: float = Field(..., description="Ideal body weight in kg")
    adjusted_weight_kg: float = Field(..., description="Adjusted body weight in kg for obese patients")


class CockcroftGaultInput(BaseModel):
    age: int = Field(..., ge=18, le=120, description="Age in years")
    sex: Literal["male", "female"]
    weight_kg: float = Field(..., ge=20, le=500, description="Weight in kilograms")
    serum_creatinine: float = Field(..., ge=0.1, le=30.0, description="Serum creatinine in mg/dL")


class CockcroftGaultResult(BaseModel):
    crcl: float = Field(..., description="Creatinine Clearance in mL/min")
    crcl_adjusted: float = Field(..., description="Adjusted CrCl for BSA (mL/min/1.73m²)")
    kidney_function: str = Field(..., description="Kidney function classification")


class HealthResponse(BaseModel):
    status: str
    version: str
    calculators: list[str]
