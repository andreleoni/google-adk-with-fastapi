from fastapi import FastAPI
from api import router

app = FastAPI(title="ADK API")

app.include_router(router)