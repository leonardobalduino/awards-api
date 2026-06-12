from fastapi import APIRouter, Depends

from src.business.use_cases.producer_intervals import ProducerIntervalsUseCase
from src.core.container import container
from src.rest.controllers.interval_controller import IntervalController
from src.rest.schemas.interval_response import IntervalResponse

router = APIRouter()


def get_use_case() -> ProducerIntervalsUseCase:
    return container.producer_intervals_use_case()


@router.get(
    "/producers/awards/intervals",
    response_model=IntervalResponse,
    status_code=200,
)
def get_producer_intervals(
    use_case: ProducerIntervalsUseCase = Depends(get_use_case),
) -> IntervalResponse:
    controller = IntervalController(use_case)
    response = controller.get_intervals()
    return response
