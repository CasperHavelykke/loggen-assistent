from fastapi import FastAPI

from .routers import chat, dage, sundhed

app = FastAPI()

app.include_router(dage.router)
app.include_router(sundhed.router)
app.include_router(chat.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}
