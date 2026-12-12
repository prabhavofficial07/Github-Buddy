from fastapi import FastAPI
from app.routes import router


app = FastAPI()
app.include_router(router)

#home page and conneting the APIs
@app.get('/')
def home():
    return{"message":"Welcome To Github-Buddy"}
