from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

T = TypeVar("T")


class BaseRepository(ABC, Generic[T]):
    """Base repository interface for dependency inversion."""

    @abstractmethod
    def save(self, item: T) -> None:
        """Save an item to the repository."""

    @abstractmethod
    def find_all(self) -> list[T]:
        """Find all items in the repository."""

    @abstractmethod
    def find_by(self, **kwargs: Any) -> list[T]:
        """Find items by criteria."""
