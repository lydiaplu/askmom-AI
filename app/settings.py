from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    OPENAI_MODEL: str
    EMBED_MODEL: str
    CHROMA_DIR: str
    SERVICE_TOKEN: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )
        

@lru_cache()
def get_settings() -> Settings:
    return Settings()  # type: ignore