import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.calculators.ascvd import ASCVDCalculator
from app.calculators.ckd_epi import CKDEPICalculator
from app.calculators.wells import WellsCalculator
from app.calculators.dyslipidemia import DyslipidemiaCalculator
from app.calculators.cha2ds2vasc import CHA2DS2VAScCalculator
from app.calculators.hasbled import HASBLEDCalculator
from app.calculators.bmi_bsa import BMICalculator
from app.calculators.cockcroft_gault import CockcroftGaultCalculator
from app.schemas.calculator import (
    ASCVDInput, CKDEPIInput, WellsInput,
    DyslipidemiaInput, CHA2DS2VAScInput, HASBLEDInput,
    BMIInput, CockcroftGaultInput
)


class TestASCVDCalculator:
    def test_low_risk_patient(self):
        input_data = ASCVDInput(
            age=45, sex="male", total_cholesterol=180, hdl_cholesterol=60,
            systolic_bp=115, diastolic_bp=75, on_bp_treatment=False,
            diabetes=False, smoker=False
        )
        result = ASCVDCalculator.calculate(input_data)
        assert result.ten_year_risk_percent < 7.5
        assert result.risk_category.value in ["low", "borderline"]

    def test_high_risk_patient(self):
        input_data = ASCVDInput(
            age=65, sex="male", total_cholesterol=250, hdl_cholesterol=35,
            systolic_bp=150, diastolic_bp=90, on_bp_treatment=True,
            diabetes=True, smoker=True
        )
        result = ASCVDCalculator.calculate(input_data)
        assert result.ten_year_risk_percent >= 7.5


class TestCKDEPICalculator:
    def test_normal_gfr(self):
        input_data = CKDEPIInput(
            age=40, sex="male", serum_creatinine=1.0
        )
        result = CKDEPICalculator.calculate(input_data)
        assert result.egfr >= 90
        assert result.stage_number == 1

    def test_moderate_ckd(self):
        input_data = CKDEPIInput(
            age=70, sex="female", serum_creatinine=1.5
        )
        result = CKDEPICalculator.calculate(input_data)
        assert result.egfr < 90
        assert result.stage_number >= 2

    def test_severe_ckd(self):
        input_data = CKDEPIInput(
            age=60, sex="male", serum_creatinine=3.0
        )
        result = CKDEPICalculator.calculate(input_data)
        assert result.egfr < 30
        assert result.stage_number >= 4


class TestWellsCalculator:
    def test_dvt_low_probability(self):
        input_data = WellsInput(
            calculator_type="dvt",
            active_cancer=False, paralysis=False, recently_bedridden=False,
            localized_tenderness=False, entire_leg_swelling=False,
            calf_swelling_3cm=False, pitting_edema=False,
            collateral_veins=False, previously_documented=False,
            tachycardia=False, clinical_signs_dvt=False,
            alternative_diagnosis=False
        )
        result = WellsCalculator.calculate(input_data)
        assert result.score == 0
        assert result.probability.value == "unlikely"

    def test_dvt_high_probability(self):
        input_data = WellsInput(
            calculator_type="dvt",
            active_cancer=True, paralysis=True, recently_bedridden=True,
            localized_tenderness=True, entire_leg_swelling=True,
            calf_swelling_3cm=True, pitting_edema=True,
            collateral_veins=True, previously_documented=True,
            tachycardia=False, clinical_signs_dvt=False,
            alternative_diagnosis=False
        )
        result = WellsCalculator.calculate(input_data)
        assert result.score == 9
        assert result.probability.value == "probable"

    def test_pe_unlikely(self):
        input_data = WellsInput(
            calculator_type="pe",
            active_cancer=False, paralysis=False, recently_bedridden=False,
            localized_tenderness=False, entire_leg_swelling=False,
            calf_swelling_3cm=False, pitting_edema=False,
            collateral_veins=False, previously_documented=False,
            tachycardia=False, clinical_signs_dvt=False,
            alternative_diagnosis=True
        )
        result = WellsCalculator.calculate(input_data)
        assert result.score == -2
        assert result.probability.value == "unlikely"


class TestDyslipidemiaCalculator:
    def test_very_high_risk(self):
        input_data = DyslipidemiaInput(
            total_cholesterol=280, ldl_cholesterol=180, hdl_cholesterol=40,
            triglycerides=200, age=60, total_cv_risk="very_high",
            diabetes=False, familial_hypercholesterolemia=False,
            hypertensive=True, smoker=False
        )
        result = DyslipidemiaCalculator.calculate(input_data)
        assert result.ldl_target == 55
        assert result.cv_risk_category == "VERY HIGH"


class TestCHA2DS2VAScCalculator:
    def test_high_score(self):
        input_data = CHA2DS2VAScInput(
            age=78, sex="male", chf=True, hypertension=True,
            diabetes=True, stroke_tia_thromboembolism=True,
            vascular_disease=True, age_65_74=False, female=False
        )
        result = CHA2DS2VAScCalculator.calculate(input_data)
        assert result.score >= 7
        assert result.anticoagulation_recommended is True

    def test_low_score(self):
        input_data = CHA2DS2VAScInput(
            age=55, sex="male", chf=False, hypertension=False,
            diabetes=False, stroke_tia_thromboembolism=False,
            vascular_disease=False, age_65_74=False, female=False
        )
        result = CHA2DS2VAScCalculator.calculate(input_data)
        assert result.score == 0
        assert result.anticoagulation_recommended is False


class TestHASBLEDCalculator:
    def test_high_bleeding_risk(self):
        input_data = HASBLEDInput(
            hypertension=True, abnormal_renal_liver=True, stroke=True,
            bleeding=True, lab_inr_unstable=True, elderly=True,
            drugs_alcohol=True
        )
        result = HASBLEDCalculator.calculate(input_data)
        assert result.score >= 6
        assert result.bleeding_risk == "Very High"

    def test_low_bleeding_risk(self):
        input_data = HASBLEDInput(
            hypertension=False, abnormal_renal_liver=False, stroke=False,
            bleeding=False, lab_inr_unstable=False, elderly=False,
            drugs_alcohol=False
        )
        result = HASBLEDCalculator.calculate(input_data)
        assert result.score == 0
        assert result.bleeding_risk == "Low"


class TestBMICalculator:
    def test_normal_bmi(self):
        input_data = BMIInput(weight_kg=70, height_cm=175)
        result = BMICalculator.calculate(input_data)
        assert 18.5 <= result.bmi <= 24.9
        assert result.bsa > 0

    def test_obese_bmi(self):
        input_data = BMIInput(weight_kg=120, height_cm=175)
        result = BMICalculator.calculate(input_data)
        assert result.bmi >= 30


class TestCockcroftGaultCalculator:
    def test_normal_crcl(self):
        input_data = CockcroftGaultInput(
            age=40, sex="male", weight_kg=80, serum_creatinine=1.0
        )
        result = CockcroftGaultCalculator.calculate(input_data)
        assert result.crcl >= 60

    def test_reduced_crcl(self):
        input_data = CockcroftGaultInput(
            age=80, sex="female", weight_kg=60, serum_creatinine=1.5
        )
        result = CockcroftGaultCalculator.calculate(input_data)
        assert result.crcl < 60


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
