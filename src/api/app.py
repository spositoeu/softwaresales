from fastapi import FastAPI, HTTPException
from src.core.config import settings
from src.api.routes import router

app = FastAPI(
    title=settings.app_title,
    description=settings.app_description,
    version=settings.app_version,
    debug=settings.debug,
)

@app.get("/")
async def root():
    return {"message": "Welcome to SoftwareSales API"}

app.include_router(router)

# Example of error handling
@app.get("/error")
async def error_example():
    raise HTTPException(status_code=500, detail="This is a test error")