from fastapi import FastAPI

app = FastAPI(
    title="DevOps Production Lab",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DevOps Production Lab",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }