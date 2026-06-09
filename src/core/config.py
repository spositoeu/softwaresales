from pydantic import BaseSettings

class Config(BaseSettings):
    database_url: str = "postgresql://user:password@localhost/dbname"
    api_key: str = "YOUR_API_KEY"  # Replace with your actual API key
    log_level: str = "INFO"
    log_format: str = "%(asctime)s %(levelname)s %(message)s"

    class Config:
        env_file = ".env"

# Example usage:
# config = Config()
# print(config.database_url)
# print(config.api_key)