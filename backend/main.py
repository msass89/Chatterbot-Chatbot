from fastapi import FastAPI
from router.chat import router as chat_router
from router.train import router as train_router

# Einstiegspunkt für die App als FastAPI Api
app = FastAPI(
    title="Chatbot API",
    description="ChatterBot API"
)

# definiert den Chat-Router
app.include_router(
    chat_router,
    prefix="/chat",
    tags=["Chat"]
)

# definiert den Trainings-Router
app.include_router(
    train_router,
    prefix="/train",
    tags=["Training"]
)