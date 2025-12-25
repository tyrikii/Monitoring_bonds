from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MONGO_URI: str = "mongodb://localhost:27017"
    DB_NAME: str = "bond_market_db"
    SECRET_KEY: str = "CHANGE_ME_IN_PROD_SECRET_KEY"
    ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"

settings = Settings()
