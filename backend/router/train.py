from fastapi import APIRouter, Body, status, HTTPException
from chatbot.chatbot import train_on_whatsapp_chat, train_on_corpus_files

router = APIRouter()

# definiert Endpukt für ListTraining
@router.post("/whatsapp-file")
# liest einen String aus dem HTTP-Body als Path-Angabe
def train_on_list_by_file_path(path: str = Body(
    openapi_examples={
        "default": {
            "value" : "training_files/chat.txt"
        }
    }
)): 
    
    # wenn kein Dateipfad angegeben ist, wird ein Status-Code 404 zurückgegeben
    if not path:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Path should not be empty")

    # leitet path-Angabe an den Chatbot-Service weiter
    response = train_on_whatsapp_chat(path)
    return response 


# definiert Endpunkt für Corpus-Dateien Trainer
@router.post("/corpus")
# liest einen Array von Strings aus dem HTTP-Body als Path-Angaben 
def train_on_corpus_file_by_paths(path: list[str] = Body(
    openapi_examples={
        "default": { # definiert Default-Paths (kann ersetzt oder erweitert werden)
            "value": [
                "training_files/corpus_files/conversations.yml",
                "training_files/corpus_files/greetings.yml",
                "training_files/corpus_files/humor.yml"
            ]
        }
    }
)): 
    # wenn keine Dateipfade angegeben sind, wird ein Status-Code 404 zurückgegeben
    if not path:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paths should not be empty")

    # leitet path-Angaben an den Chatbot-Service weiter
    response = train_on_corpus_files(path)
    return response 