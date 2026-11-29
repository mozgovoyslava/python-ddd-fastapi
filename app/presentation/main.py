from fastapi import FastAPI

from presentation.lifespan import lifespan
from presentation.messages.handlers import router as chat_router
from presentation.websockets import router as chat_ws_router

def create_app():
    app = FastAPI(
        title="Fast Api proj",
        docs_url="/api/docs",
        description="описание",
        debug=True,
        lifespan=lifespan,
    )

    app.include_router(chat_router, prefix="/chat")
    app.include_router(chat_ws_router, prefix="/chat")

    return app
