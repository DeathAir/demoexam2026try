import uvicorn
from fastapi import FastAPI, Depends

from api.routers import notes

app = FastAPI(
    title="AutorizAPI",
    description="Api для авторизации",
    version="1.0.0"
)


app.include_router(notes.router)


if __name__ == '__main__':
    uvicorn.run(app, host="localhost", port=8000)