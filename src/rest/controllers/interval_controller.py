from src.business.use_cases.producer_intervals import ProducerIntervalsUseCase
from src.rest.schemas.interval_response import IntervalResponse


class IntervalController:
    """REST controller for producer interval endpoint."""

    def __init__(self, use_case: ProducerIntervalsUseCase) -> None:
        self._use_case = use_case

    def get_intervals(self) -> IntervalResponse:
        data = self._use_case.execute()
        return IntervalResponse.from_dict(data)
