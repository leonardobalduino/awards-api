import csv
from pathlib import Path

from src.core.exceptions import CSVLoadError
from src.domain.entities.movie import Movie
from src.domain.repositories.movie_repository import MovieRepository


class CSVLoader:
    """Loads movie data from a CSV file into the repository."""

    def __init__(self, movie_repository: MovieRepository) -> None:
        self._repository = movie_repository

    def load(self, csv_path: str) -> None:
        path = Path(csv_path)
        if not path.exists():
            raise CSVLoadError(f"CSV file not found: {csv_path}")

        with open(csv_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file, delimiter=";")
            for row in reader:
                is_winner = row["winner"].strip().lower() == "yes"

                producers_raw = row["producers"]
                producers_raw = producers_raw.replace(" and ", ", ")
                producers_list = [p.strip() for p in producers_raw.split(",") if p.strip()]

                for producer_name in producers_list:
                    movie = Movie(
                        year=int(row["year"]),
                        movie=row["title"],
                        producer=producer_name,
                        winner=is_winner,
                    )
                    self._repository.save(movie)
