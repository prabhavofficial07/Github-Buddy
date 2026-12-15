from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routes import router

app = FastAPI()

# Frontend connection via CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.include_router(router)

# Must stay last: it serves frontend/index.html at "/"
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
