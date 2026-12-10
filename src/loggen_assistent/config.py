from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    data_mappe: Path = Path("data")
    anthropic_api_key: str
    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()