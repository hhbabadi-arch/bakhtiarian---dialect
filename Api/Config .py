
from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Bakhtiari Dictionary API"
    APP_VERSION: str = "1.4.0"
    DB_PATH: Path = Path("data/bakhtiari.db")
    SUPPORTED_LANGS: tuple = ("fa", "en", "ar", "fr", "de")
    DEFAULT_LANG: str = "fa"
    CORS_ORIGINS: list = ["*"]

    class Config:
        env_prefix = "BAKHTIARI_"

settings = Settings()
