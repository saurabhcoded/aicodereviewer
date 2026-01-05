from fastapi import FastAPI
from routes.main import apiRouter
import uvicorn

app = FastAPI(title="ai code reviewer")

app.include_router(apiRouter, prefix="/api")

@app.get("/")
def healthRoute():
    return {"status":"Healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "server:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )