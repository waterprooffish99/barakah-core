from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="forbid",
        case_sensitive=False,
    )

    app_name: str = Field(default="BarakahCore")
    app_env: str = Field(default="development")
    app_debug: bool = Field(default=False)

    database_url: str = Field(default="postgresql+psycopg://postgres:postgres@localhost:5432/barakah_core")

    jwt_secret_key: str = Field(default="replace-this-with-at-least-32-characters", min_length=32)
    jwt_algorithm: str = Field(default="HS256")
    jwt_access_token_expire_minutes: int = Field(default=30)
    jwt_issuer: str = Field(default="barakah-core")
    jwt_audience: str = Field(default="barakah-core-api")
    gemini_api_key: str | None = Field(default=None)


settings = Settings()
