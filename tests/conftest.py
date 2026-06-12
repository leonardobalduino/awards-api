import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from fastapi.testclient import TestClient

from src.business.services.csv_loader import CSVLoader
from src.core.container import container
from src.main import create_app
from src.repository.database import engine, init_db
from src.repository.models.movie import MovieModel


@pytest.fixture(scope="session", autouse=True)
def setup_db():
    """Initialize the database tables once for the test session."""
    init_db()
    yield
    # Clean up after all tests
    MovieModel.__table__.drop(engine)


@pytest.fixture
def client(setup_db):
    """Create a FastAPI test client."""
    app = create_app()
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def csv_loader(setup_db):
    """Create a CSV loader instance."""
    repo = container.movie_repository()
    return CSVLoader(repo)


@pytest.fixture
def loaded_data(csv_loader):
    """Load the CSV data into the database."""
    csv_path = os.path.join(str(Path(__file__).parent.parent), "data", "movielist.csv")
    csv_loader.load(csv_path)
    return csv_path
