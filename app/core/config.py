from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "CareBridge AI"
    DATABASE_URL: str = "postgresql://user:password@localhost/carebridge"
    SECRET_KEY: str = "change-this-in-production"
    
    class Config:
        env_file = ".env"

settings = Settings()