from fastapi import APIRouter, Body, status, HTTPException
from chatbot.chatbot_service import train_on_whatsapp_export_by_path_service, train_on_corpus_by_path_service, train_on_list_service, train_on_lists_by_json_service

router = APIRouter()


# definiert Endpunkt zum direkten Trainieren mit einzelner Liste
@router.post("/list")
def train_list(training_list: list[str] = Body(
    openapi_examples={
        "default": { # definiert Default-Paths (kann ersetzt oder erweitert werden)
            "value": [
                "Are you a plant?",
                "No, I'm the pot below the plant!",
            ]
        }
    }
)):
    if not training_list or len(training_list) < 2:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="List should have at least two items")

    return train_on_list_service(training_list)



# definiert Endpunkt zur Entgegennahme eines oder mehrer Corpus-Datei-Paths
@router.post("/corpus")
# liest einen Array von Strings aus dem HTTP-Body als Path-Angaben 
def train_corpus(path: list[str] = Body(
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
    return train_on_corpus_by_path_service(path)



# definiert Endpunkt für Entgegennahme eines oder mehrerer Whatsapp-Chat-Exports zum Trainieren
@router.post("/whatsapp")
# liest einen String aus dem HTTP-Body als Path-Angabe
def train_whatsapp(path: list[str] = Body(
    openapi_examples={
        "default": {
            "value" : [
                "training_files/chat.txt"
            ]
        }
    }
)): 
    
    # wenn kein Dateipfad angegeben ist, wird ein Status-Code 404 zurückgegeben
    if not path:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Path should not be empty")

    # leitet path-Angabe an den Chatbot-Service weiter
    return train_on_whatsapp_export_by_path_service(path)


# definiert Endpunkt zur Entgegennahme einer oder mehrerer Pfade von JSON-Dateien mit Konversationslisten
@router.post("/lists_json")
# liest einen Array von Strings aus dem HTTP-Body als Path-Angaben 
def train_lists_json(path: list[str] = Body(
    openapi_examples={
        "default": {
            "value" : [
                "training_files/perenual_care_guide_data.json"
            ]
        }
    }
)): 
    # wenn keine Dateipfade angegeben sind, wird ein Status-Code 404 zurückgegeben
    if not path:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paths should not be empty")

    # leitet path-Angaben an den Chatbot-Service weiter
    return train_on_lists_by_json_service(path)







