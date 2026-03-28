from app.schemas.calculator import CHA2DS2VAScInput, CHA2DS2VAScResult


class CHA2DS2VAScCalculator:
    name = "cha2ds2vasc"
    description = "CHA2DS2-VASc score for atrial fibrillation stroke risk"

    @staticmethod
    def calculate(input_data: CHA2DS2VAScInput) -> CHA2DS2VAScResult:
        score = 0

        if input_data.age >= 75:
            score += 2
        elif input_data.age_65_74 or input_data.age >= 65:
            score += 1

        if input_data.female:
            score += 1

        if input_data.chf:
            score += 1

        if input_data.hypertension:
            score += 1

        if input_data.diabetes:
            score += 1

        if input_data.stroke_tia_thromboembolism:
            score += 2

        if input_data.vascular_disease:
            score += 1

        if score == 0:
            stroke_risk = "Low"
            interpretation = "No antithrombotic therapy recommended; consider anticoagulation based on patient preference."
            anticoag_recommended = False
        elif score == 1:
            stroke_risk = "Low-Moderate"
            interpretation = "Oral anticoagulation should be considered based on bleeding risk and patient preference."
            anticoag_recommended = False
        else:
            stroke_risk = "Moderate-High"
            interpretation = "Oral anticoagulation recommended. Direct oral anticoagulants (DOACs) preferred over warfarin."
            anticoag_recommended = True

        return CHA2DS2VAScResult(
            score=score,
            stroke_risk=stroke_risk,
            interpretation=interpretation,
            anticoagulation_recommended=anticoag_recommended
        )
