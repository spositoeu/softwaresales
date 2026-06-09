from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Database
    database_url: str = "postgresql+asyncpg://user:password@localhost/softwaresales"

    # Auth
    secret_key: str = "change-me-in-production"
    google_client_id: str = ""
    google_client_secret: str = ""

    # Stripe
    stripe_secret_key: str = ""
    stripe_webhook_secret: str = ""
    stripe_public_key: str = ""

    # Storage S3
    s3_endpoint_url: str = ""
    s3_bucket: str = "softwaresales-installers"
    aws_access_key_id: str = ""
    aws_secret_access_key: str = ""

    # Email
    smtp_host: str = "smtp.sendgrid.net"
    smtp_port: int = 587
    smtp_user: str = "apikey"
    smtp_password: str = ""
    email_from: str = "noreply@softwaresales.com"

    # App
    frontend_url: str = "http://localhost:3000"
    environment: str = "development"
    debug: bool = False

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
