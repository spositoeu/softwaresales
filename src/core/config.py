from pydantic import BaseSettings
import os

class Config(BaseSettings):
    server_url: str = os.environ.get("SERVER_URL", "http://localhost:8000")
    database_url: str = os.environ.get("DATABASE_URL", "sqlite:///localsql.db")
    stripe_secret_key: str = os.environ.get("STRIPE_SECRET_KEY", "sk_test_...")
    stripe_publish_key: str = os.environ.get("STRIPE_PUBLISH_KEY", "ck_...")
    sendgrid_api_key: str = os.environ.get("SENDGRID_API_KEY", "...")
    s3_bucket_name: str = os.environ.get("S3_BUCKET_NAME", "...")
    jwt_secret: str = os.environ.get("JWT_SECRET", "...")

    class Config:
        env_file = ".env"

if __name__ == "__main__":
    config = Config()
    print(config)