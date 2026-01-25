from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Grocery Decision Agent API"
    app_version: str = "0.1.0"
    database_url: str = "sqlite:///./supermarkt_agent.db"
    
    class Config:
        env_file = ".env"

settings = Settings()
