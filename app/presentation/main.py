from fastapi import FastAPI

from presentation.messages.handlers import router as chat_router


def create_app():
    app = FastAPI(
        title="Fast Api proj",
        docs_url="/api/docs",
        description="описание",
        debug=True,
    )

    app.include_router(chat_router, prefix="/chat")

    return app