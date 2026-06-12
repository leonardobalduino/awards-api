from dataclasses import dataclass

from src.domain.entities.movie import Movie
from src.domain.repositories.movie_repository import MovieRepository


@dataclass
class ProducerInterval:
    producer: str
    interval: int
    previous_win: int
    following_win: int


class ProducerIntervalService:
    """Calculates award intervals for producers."""

    def __init__(self, movie_repository: MovieRepository) -> None:
        self._repository = movie_repository

    def get_intervals(self) -> dict[str, list[ProducerInterval]]:
        winners = self._repository.find_winners()
        producer_years = self._group_wins_by_producer(winners)

        all_intervals: list[ProducerInterval] = []

        for producer, years in producer_years.items():
            if len(years) < 2:
                continue
            years_sorted = sorted(years)
            for i in range(len(years_sorted) - 1):
                prev_year = years_sorted[i]
                next_year = years_sorted[i + 1]
                interval = next_year - prev_year
                all_intervals.append(
                    ProducerInterval(
                        producer=producer,
                        interval=interval,
                        previous_win=prev_year,
                        following_win=next_year,
                    )
                )

        if not all_intervals:
            return {"min": [], "max": []}

        min_interval = min(i.interval for i in all_intervals)
        max_interval = max(i.interval for i in all_intervals)

        min_producers = [i for i in all_intervals if i.interval == min_interval]
        max_producers = [i for i in all_intervals if i.interval == max_interval]

        return {
            "min": min_producers,
            "max": max_producers,
        }

    @staticmethod
    def _group_wins_by_producer(winners: list[Movie]) -> dict[str, list[int]]:
        producer_years: dict[str, list[int]] = {}
        for movie in winners:
            if movie.producer not in producer_years:
                producer_years[movie.producer] = []
            producer_years[movie.producer].append(movie.year)
        return producer_years
