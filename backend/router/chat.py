from fastapi import APIRouter, Body
from chatbot.chatbot import get_response

router = APIRouter() # definiert den FastApi router

@router.post("/request") # definiert den Endpunkt für Chat-Abfragen
def chat_request(request: str = Body()): # liest Chatanfrage aus dem Body des HTTP requests als string
    response = get_response(request) # leitet die Chatanfrage an den Chatbot weiter und speichert die Antwort in eine Variable
    return response # leitet die Antwort per HTTP response zurück an den Chatbot