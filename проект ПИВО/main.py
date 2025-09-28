from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World", "status": "OK"}

@app.get("/health")
async def health_check():
    return JSONResponse({"status": "healthy"})

# Добавьте ваши существующие эндпоинты сюда