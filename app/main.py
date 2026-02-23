from fastapi import FastAPI

from app.api.router import api_router

app = FastAPI(title="Government Complaint System API")
app.include_router(api_router)


@app.get("/health")
def health():
    return {"status": "ok"}
