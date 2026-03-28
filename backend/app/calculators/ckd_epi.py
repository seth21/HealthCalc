from app.schemas.calculator import CKDEPIInput, CKDResult


class CKDEPICalculator:
    name = "ckd_epi"
    description = "CKD-EPI 2021 race-neutral eGFR equation"

    @staticmethod
    def calculate(input_data: CKDEPIInput) -> CKDResult:
        age = input_data.age
        is_female = input_data.sex == "female"
        serum_creatinine = input_data.serum_creatinine

        kappa = 0.7 if is_female else 0.9
        alpha = -0.241 if is_female else -0.302
        female_multiplier = 1.012 if is_female else 1.0

        if serum_creatinine <= 0:
            egfr = 0.0
        else:
            min_ratio = min(serum_creatinine / kappa, 1)
            max_ratio = max(serum_creatinine / kappa, 1)
            
            egfr = 142 * (min_ratio ** alpha) * (max_ratio ** -1.200) * (0.9938 ** age) * female_multiplier

        egfr = round(egfr, 1)

        if egfr >= 90:
            ckd_stage = "G1: Normal or High"
            stage_number = 1
        elif egfr >= 60:
            ckd_stage = "G2: Mildly Decreased"
            stage_number = 2
        elif egfr >= 45:
            ckd_stage = "G3a: Mildly to Moderately Decreased"
            stage_number = 3
        elif egfr >= 30:
            ckd_stage = "G3b: Moderately to Severely Decreased"
            stage_number = 3
        elif egfr >= 15:
            ckd_stage = "G4: Severely Decreased"
            stage_number = 4
        else:
            ckd_stage = "G5: Kidney Failure"
            stage_number = 5

        return CKDResult(
            egfr=egfr,
            ckd_stage=ckd_stage,
            stage_number=stage_number
        )
