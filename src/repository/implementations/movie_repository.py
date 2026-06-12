from sqlalchemy.orm import Session

from src.domain.entities.movie import Movie
from src.domain.repositories.movie_repository import MovieRepository
from src.repository.database import SessionLocal
from src.repository.models.movie import MovieModel


class MovieRepositoryImpl(MovieRepository):
    """SQLAlchemy-based implementation of MovieRepository."""

    def __init__(self, db_session: Session | None = None) -> None:
        self._session = db_session or SessionLocal()

    def _to_entity(self, model: MovieModel) -> Movie:
        return Movie(
            year=model.year,
            movie=model.movie,
            producer=model.producer,
            winner=model.winner,
        )

    def save(self, movie: Movie) -> None:
        model = MovieModel(
            year=movie.year,
            movie=movie.movie,
            producer=movie.producer,
            winner=movie.winner,
        )
        self._session.add(model)
        self._session.commit()

    def find_all(self) -> list[Movie]:
        models = self._session.query(MovieModel).all()
        return [self._to_entity(m) for m in models]

    def find_winners(self) -> list[Movie]:
        models = self._session.query(MovieModel).filter_by(winner=True).all()
        return [self._to_entity(m) for m in models]

    def find_producers_with_wins(self) -> list[str]:
        results = self._session.query(MovieModel.producer).filter_by(winner=True).distinct().all()
        return [r[0] for r in results]
