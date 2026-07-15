from fastapi import FastAPI

from app.api.routes import router


app = FastAPI(

    title="Personalized Networking Assistant",

    description=(
        "AI-powered networking assistant "
        "for generating conversation starters, "
        "fact checking, history tracking, "
        "and feedback collection."
    ),

    version="1.0.0"

)



app.include_router(router)



@app.get("/")
def home():

    return {

        "message":
        "Personalized Networking Assistant API",

        "status":
        "running",

        "version":
        "1.0.0"

    }