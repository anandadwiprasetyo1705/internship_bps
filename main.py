from fastapi import FastAPI
from routers.router import api_router

app = FastAPI(title="Document Extractor API")

app.include_router(api_router)

@app.get("/")
def root():
    return {"status": "API running"}
