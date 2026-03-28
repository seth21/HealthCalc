from app.schemas.calculator import HASBLEDInput, HASBLEDResult


class HASBLEDCalculator:
    name = "hasbled"
    description = "HAS-BLED score for bleeding risk in atrial fibrillation"

    @staticmethod
    def calculate(input_data: HASBLEDInput) -> HASBLEDResult:
        score = 0

        if input_data.hypertension:
            score += 1

        if input_data.abnormal_renal_liver:
            score += 1

        if input_data.stroke:
            score += 1

        if input_data.bleeding:
            score += 1

        if input_data.lab_inr_unstable:
            score += 1

        if input_data.elderly:
            score += 1

        if input_data.drugs_alcohol:
            score += 1

        if score == 0:
            bleeding_risk = "Low"
            interpretation = "Acceptable risk for anticoagulation. Continue monitoring."
            major_bleed_rate = 0.9
        elif score == 1:
            bleeding_risk = "Low-Moderate"
            interpretation = "Reasonable to anticoagulate with caution. Regular follow-up recommended."
            major_bleed_rate = 2.9
        elif score == 2:
            bleeding_risk = "Moderate"
            interpretation = "Consider alternatives to anticoagulation. If anticoagulating, use lower-intensity regimen."
            major_bleed_rate = 4.1
        elif score == 3:
            bleeding_risk = "High"
            interpretation = "Careful risk-benefit assessment needed. If anticoagulating, close monitoring essential."
            major_bleed_rate = 6.0
        else:
            bleeding_risk = "Very High"
            interpretation = "Extreme caution with anticoagulation. Consider left atrial appendage occlusion."
            major_bleed_rate = 10.1

        return HASBLEDResult(
            score=score,
            bleeding_risk=bleeding_risk,
            interpretation=interpretation,
            major_bleed_rate=major_bleed_rate
        )
