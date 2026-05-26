from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./elevva.db"
    SECRET_KEY: str = "change-me"

settings = Settings()
