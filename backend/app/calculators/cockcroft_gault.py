from app.schemas.calculator import CockcroftGaultInput, CockcroftGaultResult


class CockcroftGaultCalculator:
    name = "cockcroft_gault"
    description = "Cockcroft-Gault creatinine clearance calculator"

    @staticmethod
    def calculate(input_data: CockcroftGaultInput) -> CockcroftGaultResult:
        age = input_data.age
        weight_kg = input_data.weight_kg
        serum_creatinine = input_data.serum_creatinine
        is_female = input_data.sex == "female"

        height_cm = 170

        if is_female:
            crcl = ((140 - age) * weight_kg * 0.85) / (72 * serum_creatinine)
        else:
            crcl = ((140 - age) * weight_kg) / (72 * serum_creatinine)

        bsa = 0.007184 * (weight_kg ** 0.425) * (height_cm ** 0.725)
        bsa_standard = 1.73
        crcl_adjusted = (crcl / bsa) * bsa_standard

        if crcl >= 90:
            kidney_function = "Normal (≥90 mL/min)"
        elif crcl >= 60:
            kidney_function = "Mildly Decreased (60-89 mL/min)"
        elif crcl >= 30:
            kidney_function = "Moderately Decreased (30-59 mL/min)"
        elif crcl >= 15:
            kidney_function = "Severely Decreased (15-29 mL/min)"
        else:
            kidney_function = "Kidney Failure (<15 mL/min)"

        return CockcroftGaultResult(
            crcl=round(crcl, 1),
            crcl_adjusted=round(crcl_adjusted, 1),
            kidney_function=kidney_function
        )
