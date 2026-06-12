import csv
import tempfile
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

        with tempfile.NamedTemporaryFile(delete=True) as temp_csv:
            with open(path, "r", encoding="utf-8") as original_csv:
                for line in original_csv:
                    fixed_line = line.replace(",", ";")
                    temp_csv.write(fixed_line.encode("utf-8"))

            temp_csv.flush()
            temp_csv.seek(0)

            with open(temp_csv.name, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f, delimiter=";")
                for row in reader:
                    movie = Movie(
                        year=int(row.get("year", 0)),
                        movie=row.get("title", ""),
                        producer=row.get("producers", ""),
                        winner=row.get("winner", "").lower() in ("yes", "true", "1"),
                    )
                    self._repository.save(movie)
