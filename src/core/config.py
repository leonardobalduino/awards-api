from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    csv_file_path: str = "data/movielist.csv"

    class Config:
        env_file = ".env"


_settings: Settings | None = None


def get_settings() -> Settings:
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings
