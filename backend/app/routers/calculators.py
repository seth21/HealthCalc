import time
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models.api_log import APILog
from app.schemas.calculator import (
    ASCVDInput, ASCVDResult,
    CKDEPIInput, CKDResult,
    WellsInput, WellsResult,
    DyslipidemiaInput, DyslipidemiaResult,
    CHA2DS2VAScInput, CHA2DS2VAScResult,
    HASBLEDInput, HASBLEDResult,
    BMIInput, BMIResult,
    CockcroftGaultInput, CockcroftGaultResult,
    HealthResponse
)
from app.calculators import (
    ASCVDCalculator,
    CKDEPICalculator,
    WellsCalculator,
    DyslipidemiaCalculator,
    CHA2DS2VAScCalculator,
    HASBLEDCalculator,
    BMICalculator,
    CockcroftGaultCalculator
)
from app.config import get_settings

router = APIRouter(prefix="/api/v1", tags=["calculators"])
settings = get_settings()


async def log_calculation(
    calculator_name: str,
    input_params: dict,
    result: dict,
    calculation_time_ms: float,
    db: AsyncSession
):
    log_entry = APILog(
        calculator_name=calculator_name,
        input_params=input_params,
        result=result,
        calculation_time_ms=calculation_time_ms
    )
    db.add(log_entry)
    await db.commit()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="healthy",
        version=settings.app_version,
        calculators=[
            "ascvd", "ckd_epi", "wells", "dyslipidemia",
            "cha2ds2vasc", "hasbled", "bmi_bsa", "cockcroft_gault"
        ]
    )


@router.get("/calculators")
async def list_calculators():
    return {
        "calculators": [
            {"name": "ascvd", "description": ASCVDCalculator.description},
            {"name": "ckd_epi", "description": CKDEPICalculator.description},
            {"name": "wells", "description": WellsCalculator.description},
            {"name": "dyslipidemia", "description": DyslipidemiaCalculator.description},
            {"name": "cha2ds2vasc", "description": CHA2DS2VAScCalculator.description},
            {"name": "hasbled", "description": HASBLEDCalculator.description},
            {"name": "bmi_bsa", "description": BMICalculator.description},
            {"name": "cockcroft_gault", "description": CockcroftGaultCalculator.description},
        ]
    }


@router.post("/calculators/ascvd", response_model=ASCVDResult)
async def calculate_ascvd(
    input_data: ASCVDInput,
    db: AsyncSession = Depends(get_db)
):
    start_time = time.time()
    try:
        result = ASCVDCalculator.calculate(input_data)
        calc_time = (time.time() - start_time) * 1000

        if settings.log_requests:
            await log_calculation(
                "ascvd",
                input_data.model_dump(),
                result.model_dump(),
                calc_time,
                db
            )

        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/calculators/ckd-epi", response_model=CKDResult)
async def calculate_ckd_epi(
    input_data: CKDEPIInput,
    db: AsyncSession = Depends(get_db)
):
    start_time = time.time()
    try:
        result = CKDEPICalculator.calculate(input_data)
        calc_time = (time.time() - start_time) * 1000

        if settings.log_requests:
            await log_calculation(
                "ckd_epi",
                input_data.model_dump(),
                result.model_dump(),
                calc_time,
                db
            )

        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/calculators/wells", response_model=WellsResult)
async def calculate_wells(
    input_data: WellsInput,
    db: AsyncSession = Depends(get_db)
):
    start_time = time.time()
    try:
        result = WellsCalculator.calculate(input_data)
        calc_time = (time.time() - start_time) * 1000

        if settings.log_requests:
            await log_calculation(
                "wells",
                input_data.model_dump(),
                result.model_dump(),
                calc_time,
                db
            )

        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/calculators/dyslipidemia", response_model=DyslipidemiaResult)
async def calculate_dyslipidemia(
    input_data: DyslipidemiaInput,
    db: AsyncSession = Depends(get_db)
):
    start_time = time.time()
    try:
        result = DyslipidemiaCalculator.calculate(input_data)
        calc_time = (time.time() - start_time) * 1000

        if settings.log_requests:
            await log_calculation(
                "dyslipidemia",
                input_data.model_dump(),
                result.model_dump(),
                calc_time,
                db
            )

        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/calculators/cha2ds2-vasc", response_model=CHA2DS2VAScResult)
async def calculate_cha2ds2vasc(
    input_data: CHA2DS2VAScInput,
    db: AsyncSession = Depends(get_db)
):
    start_time = time.time()
    try:
        result = CHA2DS2VAScCalculator.calculate(input_data)
        calc_time = (time.time() - start_time) * 1000

        if settings.log_requests:
            await log_calculation(
                "cha2ds2vasc",
                input_data.model_dump(),
                result.model_dump(),
                calc_time,
                db
            )

        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/calculators/has-bled", response_model=HASBLEDResult)
async def calculate_hasbled(
    input_data: HASBLEDInput,
    db: AsyncSession = Depends(get_db)
):
    start_time = time.time()
    try:
        result = HASBLEDCalculator.calculate(input_data)
        calc_time = (time.time() - start_time) * 1000

        if settings.log_requests:
            await log_calculation(
                "hasbled",
                input_data.model_dump(),
                result.model_dump(),
                calc_time,
                db
            )

        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/calculators/bmi-bsa", response_model=BMIResult)
async def calculate_bmi(
    input_data: BMIInput,
    db: AsyncSession = Depends(get_db)
):
    start_time = time.time()
    try:
        result = BMICalculator.calculate(input_data)
        calc_time = (time.time() - start_time) * 1000

        if settings.log_requests:
            await log_calculation(
                "bmi_bsa",
                input_data.model_dump(),
                result.model_dump(),
                calc_time,
                db
            )

        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/calculators/cockcroft-gault", response_model=CockcroftGaultResult)
async def calculate_cockcroft_gault(
    input_data: CockcroftGaultInput,
    db: AsyncSession = Depends(get_db)
):
    start_time = time.time()
    try:
        result = CockcroftGaultCalculator.calculate(input_data)
        calc_time = (time.time() - start_time) * 1000

        if settings.log_requests:
            await log_calculation(
                "cockcroft_gault",
                input_data.model_dump(),
                result.model_dump(),
                calc_time,
                db
            )

        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
