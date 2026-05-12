from fastapi import FastAPI

app = FastAPI(
    title="CareBridge AI",
    description="Healthcare support platform API",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {"message": "CareBridge AI is running", "status": "healthy"}