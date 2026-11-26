from fastapi import FastAPI
from .routers import dage
from .routers import sundhed

app = FastAPI()

app.include_router(dage.router)
app.include_router(sundhed.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}