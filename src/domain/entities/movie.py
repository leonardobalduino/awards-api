from dataclasses import dataclass


@dataclass
class Movie:
    year: int
    movie: str
    producer: str
    winner: bool
