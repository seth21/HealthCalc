from app.schemas.calculator import DyslipidemiaInput, DyslipidemiaResult, StatinIntensity


class DyslipidemiaCalculator:
    name = "dyslipidemia"
    description = "ESC 2019 dyslipidemia management algorithm"

    RISK_CATEGORIES = {
        "very_high": {
            "lcl_target": 55,
            "reduction": "≥50% reduction from baseline",
            "notes": [
                "Documented ASCVD (secondary prevention)",
                "Diabetes with target organ damage",
                "Severe CKD (eGFR <30)",
                "Familial hypercholesterolemia with ASCVD"
            ]
        },
        "high": {
            "lcl_target": 70,
            "reduction": "≥50% reduction from baseline",
            "notes": [
                "Elevated CV risk (SCORE ≥10%)",
                "Diabetes without target organ damage (age ≥40)",
                "Moderate CKD (eGFR 30-59)",
                "Familial hypercholesterolemia without ASCVD"
            ]
        },
        "moderate": {
            "lcl_target": 100,
            "reduction": "30-50% reduction recommended",
            "notes": [
                "Moderate CV risk (SCORE 5-9%)",
                "Young diabetics (Type 1 DM, age <35; Type 2 DM, age <50)"
            ]
        },
        "low": {
            "lcl_target": 116,
            "reduction": "Lifestyle modifications primary",
            "notes": [
                "Low CV risk (SCORE <5%)",
                "Focus on lifestyle intervention"
            ]
        }
    }

    @staticmethod
    def calculate(input_data: DyslipidemiaInput) -> DyslipidemiaResult:
        risk_category = DyslipidemiaCalculator._determine_risk_category(input_data)
        risk_info = DyslipidemiaCalculator.RISK_CATEGORIES[risk_category]

        ldl_target = risk_info["lcl_target"]
        notes = risk_info["notes"].copy()

        statin_intensity = DyslipidemiaCalculator._determine_statin_intensity(
            input_data, risk_category, ldl_target
        )

        if input_data.familial_hypercholesterolemia:
            notes.append("Familial hypercholesterolemia: consider PCSK9 inhibitor if not at goal")

        if input_data.triglycerides > 200:
            notes.append("Elevated triglycerides: consider fibrate therapy if >500 mg/dL")

        return DyslipidemiaResult(
            cv_risk_category=risk_category.upper().replace("_", " "),
            ldl_target=ldl_target,
            ldl_target_unit="mg/dL",
            statin_recommendation=statin_intensity,
            treatment_goal=risk_info["reduction"],
            notes=notes
        )

    @staticmethod
    def _determine_risk_category(input_data: DyslipidemiaInput) -> str:
        if input_data.total_cv_risk == "very_high":
            return "very_high"
        if input_data.total_cv_risk == "high":
            return "high"
        if input_data.total_cv_risk == "moderate":
            return "moderate"
        return "low"

    @staticmethod
    def _determine_statin_intensity(
        input_data: DyslipidemiaInput,
        risk_category: str,
        ldl_target: float
    ) -> StatinIntensity:
        current_ldl = input_data.ldl_cholesterol
        reduction_needed = ((current_ldl - ldl_target) / current_ldl) * 100

        if risk_category in ["very_high", "high"]:
            if reduction_needed >= 50:
                return StatinIntensity.HIGH
            elif reduction_needed >= 30:
                return StatinIntensity.MODERATE
            else:
                return StatinIntensity.LOW
        elif risk_category == "moderate":
            if reduction_needed >= 40:
                return StatinIntensity.MODERATE
            elif reduction_needed >= 20:
                return StatinIntensity.LOW
            else:
                return StatinIntensity.NONE
        else:
            if reduction_needed >= 30:
                return StatinIntensity.LOW
            return StatinIntensity.NONE
