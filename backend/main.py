from fastapi import FastAPI
from controller.chat import router as chat_router

# entry point of the app
app = FastAPI(
    title="Chatbot API",
    description="ChatterBot API",
    version="1.0.0"
)

# Chat-Router
app.include_router(
    chat_router,
    prefix="/controller/chat",
    tags=["Chat"]
)