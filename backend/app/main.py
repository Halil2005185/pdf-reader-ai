import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.init_db import init_db
from app.middleware.cors import setup_cors
from app.routes import chat_routes, course_routes, document_routes, study_routes

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # creates missing tables on startup
    yield


app = FastAPI(title="PDF Reader AI", lifespan=lifespan)

setup_cors(app)

app.include_router(course_routes.router)
app.include_router(document_routes.router)
app.include_router(chat_routes.router)
app.include_router(study_routes.router)


@app.get("/")
def root():
    return {"message": "PDF Reader AI API"}
