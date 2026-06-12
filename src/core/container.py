from dependency_injector import containers, providers

from src.business.services.csv_loader import CSVLoader
from src.business.services.producer_interval_service import ProducerIntervalService
from src.business.use_cases.producer_intervals import ProducerIntervalsUseCase
from src.core.config import get_settings
from src.domain.repositories.base import BaseRepository
from src.repository.database import get_db_session
from src.repository.implementations.movie_repository import MovieRepositoryImpl


class Container(containers.DeclarativeContainer):

    settings = providers.Singleton(get_settings)

    db_session = providers.Factory(get_db_session)

    base_repository: providers.Singleton[BaseRepository] = providers.Singleton(BaseRepository)

    movie_repository = providers.Singleton(
        MovieRepositoryImpl,
        db_session=db_session,
    )

    csv_loader = providers.Singleton(
        CSVLoader,
        movie_repository=movie_repository,
    )

    producer_interval_service = providers.Singleton(
        ProducerIntervalService,
        movie_repository=movie_repository,
    )

    producer_intervals_use_case = providers.Singleton(
        ProducerIntervalsUseCase,
        producer_interval_service=producer_interval_service,
    )


container = Container()
