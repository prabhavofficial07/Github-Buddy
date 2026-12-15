from fastapi import FastAPI
from app.routes import router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()


"""
FrontEnd Connection via CORS

"""

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.include_router(router)

#home page and conneting the APIs
@app.get('/')
def home():
    return{"message":"Welcome To Github-Buddy"}
