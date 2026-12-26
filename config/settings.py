from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    env: str = "staging"
    base_url: str = "https://restful-booker.herokuapp.com"
    request_timeout: float = 15.0
    max_retries: int = 2

    model_config = SettingsConfigDict(
        env_file="config/.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()