import pytest

from src.domain.entities.movie import Movie
from src.repository.implementations.movie_repository import MovieRepositoryImpl


def test_csv_loading_and_persistence(csv_loader, loaded_data):
    """Test that CSV data is loaded into the database."""
    repo = MovieRepositoryImpl()
    all_movies = repo.find_all()
    winners = [m for m in all_movies if m.winner]

    assert len(all_movies) > 0, "Movies should be loaded from CSV"
    assert len(winners) > 0, "There should be winning movies"


def test_csv_loading_specific_winners(csv_loader, loaded_data):
    """Test that specific known winners are loaded correctly."""
    repo = MovieRepositoryImpl()
    winners = repo.find_winners()
    winner_movies = {w.movie for w in winners}

    # These are known winners from the CSV data
    assert "Can't Stop the Music" in winner_movies
    assert "Mommie Dearest" in winner_movies
    assert "Inchon" in winner_movies


def test_csv_missing_file(csv_loader):
    """Test that loading a non-existent CSV raises an error."""
    from src.core.exceptions import CSVLoadError

    with pytest.raises(CSVLoadError):
        csv_loader.load("/nonexistent/path/data.csv")


def test_csv_loader_creates_movie_entities(csv_loader, loaded_data):
    """Test that loaded CSV data creates proper Movie entities."""
    repo = MovieRepositoryImpl()
    movies = repo.find_all()

    assert all(isinstance(m, Movie) for m in movies)
    assert all(hasattr(m, "year") for m in movies)
    assert all(hasattr(m, "movie") for m in movies)
    assert all(hasattr(m, "producer") for m in movies)
    assert all(hasattr(m, "winner") for m in movies)
