from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Bakhtiari Dictionary API"
    APP_VERSION: str = "1.5.0"
    DB_PATH: Path = Path("data/bakhtiari.db")
    SUPPORTED_LANGS: tuple = ("fa", "en", "ar", "fr", "de")
    DEFAULT_LANG: str = "fa"
    CORS_ORIGINS: list = ["*"]

    # ---------- JWT ----------
    SECRET_KEY: str = "change-me-in-production-use-fly-secrets"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # ۲۴ ساعت

    # ---------- ادمین پیش‌فرض (فقط توسعه) ----------
    ADMIN_USERNAME: str = "admin"
    ADMIN_PASSWORD: str = "change-me"

    class Config:
        env_prefix = "BAKHTIARI_"

settings = Settings()
