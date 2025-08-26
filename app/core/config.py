from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://workout_user:workout_pass@db:5432/workout_db"

    class Config:
        env_file = ".env"

settings = Settings()