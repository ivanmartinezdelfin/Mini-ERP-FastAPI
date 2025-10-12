from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    ENV: str = "dev"
    DATABASE_URL: str #ej: postgresql+psycopg://postgres:postgres@localhost:5432/mini-erp

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()