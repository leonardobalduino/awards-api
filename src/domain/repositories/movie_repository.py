from abc import abstractmethod
from typing import Protocol

from src.domain.entities.movie import Movie


class MovieRepository(Protocol):
    """Contract for movie repository operations."""

    @abstractmethod
    def save(self, movie: Movie) -> None:
        """Save a movie to the repository."""

    @abstractmethod
    def find_all(self) -> list[Movie]:
        """Find all movies in the repository."""

    @abstractmethod
    def find_winners(self) -> list[Movie]:
        """Find all winning movies."""

    @abstractmethod
    def find_producers_with_wins(self) -> list[str]:
        """Find all producers who have won at least one award."""
