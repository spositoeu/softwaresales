from fastapi import FastAPI
from src.api.config import get_settings
from src.utils.logging import setup_logging

app = FastAPI()

def init_app():
    app.config = get_settings()
    setup_logging(app=app)

init_app()