from app.schemas.calculator import BMIInput, BMIResult


class BMICalculator:
    name = "bmi_bsa"
    description = "BMI and Body Surface Area calculator"

    @staticmethod
    def calculate(input_data: BMIInput) -> BMIResult:
        weight_kg = input_data.weight_kg
        height_cm = input_data.height_cm

        height_m = height_cm / 100

        bmi = weight_kg / (height_m ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        bsa = 0.007184 * (weight_kg ** 0.425) * (height_cm ** 0.725)

        height_inches = height_cm / 2.54
        if input_data.sex == "female":
            ideal_weight = 45.5 + 2.2 * ((height_inches - 60) / 2)
        else:
            ideal_weight = 50 + 2.3 * ((height_inches - 60) / 2)

        if bmi >= 30:
            adjusted_weight = ideal_weight + 0.4 * (weight_kg - ideal_weight)
        else:
            adjusted_weight = weight_kg

        return BMIResult(
            bmi=round(bmi, 1),
            bmi_category=category,
            bsa=round(bsa, 2),
            ideal_weight_kg=round(ideal_weight, 1),
            adjusted_weight_kg=round(adjusted_weight, 1)
        )
