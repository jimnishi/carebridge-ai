from fastapi import FastAPI
from app.routers import users

app = FastAPI(
    title="CareBridge AI",
    description="Healthcare support platform API",
    version="0.1.0"
)

app.include_router(users.router)

@app.get("/")
async def root():
    return {"message": "CareBridge AI is running", "status": "healthy"}