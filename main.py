from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/home")
def home():
    return JSONResponse(content={"message": "docker test"}) 