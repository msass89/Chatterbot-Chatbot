from fastapi import APIRouter, Body
from chatbot.chatbot_service import get_chatbot_response

router = APIRouter() # definiert den FastApi router

# definiert den Endpunkt für Chat-Anfragen
@router.post("/request") 
def chat_request(request: str = Body()): 
    response = get_chatbot_response(request) 
    return response 