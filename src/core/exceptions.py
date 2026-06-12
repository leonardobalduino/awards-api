class ApplicationError(Exception):
    """Base application error."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(self.message)


class CSVLoadError(ApplicationError):
    """Raised when CSV file cannot be loaded or parsed."""


class DatabaseError(ApplicationError):
    """Raised when a database operation fails."""


class ProducerIntervalError(ApplicationError):
    """Raised when interval calculation fails."""
