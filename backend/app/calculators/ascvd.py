import math
from app.schemas.calculator import ASCVDInput, ASCVDResult, RiskCategory


class ASCVDCalculator:
    name = "ascvd"
    description = "10-year ASCVD risk estimator (race-neutral 2021)"

    @staticmethod
    def calculate(input_data: ASCVDInput) -> ASCVDResult:
        age = input_data.age
        is_male = input_data.sex == "male"
        total_chol = input_data.total_cholesterol
        hdl = input_data.hdl_cholesterol
        systolic_bp = input_data.systolic_bp
        on_bp_treatment = input_data.on_bp_treatment
        has_diabetes = input_data.diabetes
        is_smoker = input_data.smoker

        log_age = math.log(age)
        log_total_chol = math.log(total_chol)
        log_hdl = math.log(hdl)
        log_systolic_bp = math.log(systolic_bp)

        if is_male:
            coef_age = 17.114
            coef_age_sq = 0
            coef_total_chol = 0.939
            coef_hdl = -18.920
            coef_log_age = 26.193
            coef_log_age_sq = 0
            coef_log_total_chol = 0.153
            coef_log_hdl = -20.009
            coef_log_systolic_bp = 1.797
            coef_log_smoker = 7.837
            coef_log_bp_treatment = 1.795
            coef_log_diabetes = 0.658
            base_survival = 0.9144
        else:
            coef_age = 0.950
            coef_age_sq = 0
            coef_total_chol = 0.308
            coef_hdl = -13.578
            coef_log_age = 29.291
            coef_log_age_sq = 0
            coef_log_total_chol = -3.651
            coef_log_hdl = 13.177
            coef_log_systolic_bp = 2.019
            coef_log_smoker = 7.574
            coef_log_bp_treatment = 1.917
            coef_log_diabetes = 0.661
            base_survival = 0.9665

        mean_predictors = (
            coef_age * log_age +
            coef_total_chol * log_total_chol +
            coef_hdl * log_hdl
        )

        if on_bp_treatment:
            mean_predictors += coef_log_systolic_bp * log_systolic_bp + coef_log_bp_treatment
        else:
            mean_predictors += coef_log_systolic_bp * log_systolic_bp

        if is_smoker:
            mean_predictors += coef_log_smoker

        if has_diabetes:
            mean_predictors += coef_log_diabetes

        coef_age_log = coef_log_age / coef_age
        coef_total_chol_log = coef_log_total_chol / coef_age
        coef_hdl_log = coef_log_hdl / coef_age
        coef_log_systolic_bp_log = coef_log_systolic_bp / coef_age

        if on_bp_treatment:
            coef_log_bp_treatment_log = coef_log_bp_treatment / coef_age
        else:
            coef_log_bp_treatment_log = 0

        if is_smoker:
            coef_log_smoker_log = coef_log_smoker / coef_age
        else:
            coef_log_smoker_log = 0

        coef_log_diabetes_log = coef_log_diabetes / coef_age

        variance_predictors = (
            0.02415 +
            coef_total_chol_log ** 2 * 0.00126 +
            coef_hdl_log ** 2 * 0.00119 +
            coef_log_systolic_bp_log ** 2 * 0.00126 +
            coef_log_bp_treatment_log ** 2 * 0.00126 +
            coef_log_smoker_log ** 2 * 0.00936 +
            coef_log_diabetes_log ** 2 * 0.00126
        )

        survival_10yr = base_survival ** math.exp(mean_predictors - variance_predictors / 2)
        risk_percent = (1 - survival_10yr) * 100

        risk_percent = max(0.1, min(99.0, risk_percent))

        if risk_percent < 5:
            category = RiskCategory.LOW
            interpretation = "Low 10-year ASCVD risk (<5%). Lifestyle modifications recommended."
        elif risk_percent < 7.5:
            category = RiskCategory.BORDERLINE
            interpretation = "Borderline 10-year ASCVD risk (5-7.5%). Consider risk factor modification."
        elif risk_percent < 20:
            category = RiskCategory.INTERMEDIATE
            interpretation = "Intermediate 10-year ASCVD risk (7.5-20%). Consider statin therapy based on risk enhancers."
        else:
            category = RiskCategory.HIGH
            interpretation = "High 10-year ASCVD risk (≥20%). Aggressive risk factor modification and statin therapy indicated."

        return ASCVDResult(
            ten_year_risk_percent=round(risk_percent, 2),
            risk_category=category,
            interpretation=interpretation
        )
