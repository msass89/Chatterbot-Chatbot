from chatterbot import ChatBot
from trainer.list_trainer import ChatpotListTrainer
from trainer.corpus_trainer import ChatpotCorpusTrainer
from training_files.cleaner import clean_whatsapp_chat
from fastapi import status, HTTPException

# definiert den Chatbot
chatbot = ChatBot(
    "Chatpot",
    database_uri="sqlite:///C:/Portfolio Projekte/Chatbot-Projekt/backend/data/db.sqlite3" # definiert den Pfad zu den Trainingsdaten
)


# nimmt eine Useranfrage entgegen und gibt über die Built-in Methode get_response eine Antwort zurück
def get_response(request):
    return {"response": f"🪴 {chatbot.get_response(request)}"}


# nimmt Pfad für Whatsapp Chat entgegen, bereinigt die Datei und leitet sie an den List Trainer weiter
def train_on_whatsapp_chat(WHATSAPP_CHAT_PATH):
    cleaned_chat = clean_whatsapp_chat(WHATSAPP_CHAT_PATH)
    list_trainer = ChatpotListTrainer(chatbot)
    list_trainer.train(cleaned_chat)
    return { "message": f"Chatbot trained on {WHATSAPP_CHAT_PATH} successfully"}


# nimmt Pfade für Corpus-Dateien entgegen und leitet diese an den Corpus Trainer weiter
def train_on_corpus_files(CORPUS_FILE_PATHS):
    corpus_trainer = ChatpotCorpusTrainer(chatbot)
    for path in CORPUS_FILE_PATHS:
        corpus_trainer.train_on_corpus_file(path)
    return { "message": f"Chatbot trained successfully"}
