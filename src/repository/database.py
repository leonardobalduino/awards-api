from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from src.repository.models.movie import Base

engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
SessionLocal = sessionmaker(bind=engine)


def init_db() -> None:
    """Create all database tables."""
    Base.metadata.create_all(engine)


def get_db_session() -> Session:
    """Create a new database session."""
    return SessionLocal()


def close_db_session(session: Session) -> None:
    """Close the given database session."""
    session.close_all()
