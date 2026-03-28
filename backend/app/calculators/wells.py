from app.schemas.calculator import WellsInput, WellsResult, ProbabilityLevel


class WellsCalculator:
    name = "wells"
    description = "Wells score for DVT and PE risk stratification"

    DVT_SCORES = {
        "active_cancer": 1,
        "paralysis": 1,
        "recently_bedridden": 1,
        "localized_tenderness": 1,
        "entire_leg_swelling": 1,
        "calf_swelling_3cm": 1,
        "pitting_edema": 1,
        "collateral_veins": 1,
        "previously_documented": 1,
    }

    PE_SCORES = {
        "active_cancer": 1,
        "paralysis": 1,
        "recently_bedridden": 1,
        "previously_documented": 1,
        "tachycardia": 1,
        "clinical_signs_dvt": 1,
        "alternative_diagnosis": -2.0,
    }

    @staticmethod
    def calculate(input_data: WellsInput) -> WellsResult:
        if input_data.calculator_type == "dvt":
            return WellsCalculator._calculate_dvt(input_data)
        else:
            return WellsCalculator._calculate_pe(input_data)

    @classmethod
    def _calculate_dvt(cls, input_data: WellsInput) -> WellsResult:
        score = 0.0

        if input_data.active_cancer:
            score += cls.DVT_SCORES["active_cancer"]
        if input_data.paralysis:
            score += cls.DVT_SCORES["paralysis"]
        if input_data.recently_bedridden:
            score += cls.DVT_SCORES["recently_bedridden"]
        if input_data.localized_tenderness:
            score += cls.DVT_SCORES["localized_tenderness"]
        if input_data.entire_leg_swelling:
            score += cls.DVT_SCORES["entire_leg_swelling"]
        if input_data.calf_swelling_3cm:
            score += cls.DVT_SCORES["calf_swelling_3cm"]
        if input_data.pitting_edema:
            score += cls.DVT_SCORES["pitting_edema"]
        if input_data.collateral_veins:
            score += cls.DVT_SCORES["collateral_veins"]
        if input_data.previously_documented:
            score += cls.DVT_SCORES["previously_documented"]

        if score <= 0:
            probability = ProbabilityLevel.UNLIKELY
            interpretation = "Low probability for DVT. Consider D-dimer testing to rule out."
            workup = "D-dimer test; if negative, DVT unlikely. If positive, proceed to ultrasound."
        else:
            probability = ProbabilityLevel.PROBABLE
            interpretation = "DVT is likely (score > 0). Proceed with diagnostic testing."
            workup = "Proceed directly to compression ultrasonography of the leg veins."

        return WellsResult(
            score=score,
            probability=probability,
            interpretation=interpretation,
            recommended_workup=workup
        )

    @classmethod
    def _calculate_pe(cls, input_data: WellsInput) -> WellsResult:
        score = 0.0

        if input_data.active_cancer:
            score += cls.PE_SCORES["active_cancer"]
        if input_data.paralysis:
            score += cls.PE_SCORES["paralysis"]
        if input_data.recently_bedridden:
            score += cls.PE_SCORES["recently_bedridden"]
        if input_data.previously_documented:
            score += cls.PE_SCORES["previously_documented"]
        if input_data.tachycardia:
            score += cls.PE_SCORES["tachycardia"]
        if input_data.clinical_signs_dvt:
            score += cls.PE_SCORES["clinical_signs_dvt"]
        if not input_data.alternative_diagnosis:
            score += cls.PE_SCORES["alternative_diagnosis"]

        if score <= 4:
            probability = ProbabilityLevel.UNLIKELY
            interpretation = "PE unlikely (score ≤ 4). Consider D-dimer testing."
            workup = "D-dimer test; if negative, PE unlikely. If positive, proceed to CTPA."
        elif score <= 6:
            probability = ProbabilityLevel.PROBABLE
            interpretation = "PE probable (score 4.5-6). Proceed with diagnostic imaging."
            workup = "Proceed to computed tomography pulmonary angiography (CTPA)."
        else:
            probability = ProbabilityLevel.MOST_PROBABLE
            interpretation = "PE most likely (score > 6). High clinical probability."
            workup = "Proceed to CTPA; consider bedside echocardiography if unstable."

        return WellsResult(
            score=score,
            probability=probability,
            interpretation=interpretation,
            recommended_workup=workup
        )
