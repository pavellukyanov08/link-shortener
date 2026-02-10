from pydantic import BaseModel
import os
from dotenv import load_dotenv


load_dotenv()


class Settings(BaseModel):
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///shortener.db")
    base_url: str = os.getenv("BASE_URL", "http://localhost:8000")


def get_settings() -> Settings:
    return Settings()


settings = get_settings()