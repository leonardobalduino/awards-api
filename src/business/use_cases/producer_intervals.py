from src.business.services.producer_interval_service import ProducerIntervalService


class ProducerIntervalsUseCase:
    """Use case for getting producer award intervals."""

    def __init__(self, producer_interval_service: ProducerIntervalService) -> None:
        self._service = producer_interval_service

    def execute(self) -> dict:
        result = self._service.get_intervals()

        return {
            "min": [
                {
                    "producer": i.producer,
                    "interval": i.interval,
                    "previousWin": i.previous_win,
                    "followingWin": i.following_win,
                }
                for i in result["min"]
            ],
            "max": [
                {
                    "producer": i.producer,
                    "interval": i.interval,
                    "previousWin": i.previous_win,
                    "followingWin": i.following_win,
                }
                for i in result["max"]
            ],
        }
