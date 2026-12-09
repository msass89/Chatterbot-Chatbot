from chatterbot import ChatBot
from trainer.list_trainer import ChatpotListTrainer
from trainer.corpus_trainer import ChatpotCorpusTrainer
from training_files.cleaner import clean_whatsapp_chat
import json

# definiert den Chatbot
chatbot = ChatBot(
    "Chatpot",
    database_uri="sqlite:///C:/Portfolio Projekte/Chatbot-Projekt/backend/data/db.sqlite3" # definiert den Pfad zu den Trainingsdaten
)


# nimmt eine Useranfrage entgegen und gibt über die Built-in Methode get_response eine Antwort zurück
def get_chatbot_response(request):
    return {"response": f"🪴 {chatbot.get_response(request)}"}



# nimmt einzele Liste mit Konversation entgegen und leitet diese an den ListTrainer weiter
def train_on_list_service(training_list):
    list_trainer = ChatpotListTrainer(chatbot)
    list_trainer.train_on_list(training_list)
    return { "message": f"Chatbot trained on {training_list} successfully"}



# nimmt einen oder mehrere Pfade für Corpus-Dateien entgegen und leitet diese an den Corpus Trainer weiter
def train_on_corpus_by_path_service(corpus_file_path_list):
    corpus_trainer = ChatpotCorpusTrainer(chatbot)

    not_found_files = list()
    
    for path in corpus_file_path_list:
        try:
            corpus_trainer.train_on_corpus_file(path)
        except FileNotFoundError:
            not_found_files.append(path)

    if len(not_found_files) == 0:
        return { "message": f"Chatbot trained successfully"}
    else:
        files = ", ".join(not_found_files)
        return { "message": f"File {files} not found"}



# nimmt Pfad für Whatsapp Chat Export entgegen, bereinigt die Datei und leitet sie an den List Trainer weiter
def train_on_whatsapp_export_by_path_service(whatsapp_export_path_list):
    list_trainer = ChatpotListTrainer(chatbot)

    not_found_files = list()

    for path in whatsapp_export_path_list:
        try:
            cleaned_chat = clean_whatsapp_chat(path)
            list_trainer.train_on_list(cleaned_chat)
        except FileNotFoundError:
            not_found_files.append(path)

    if len(not_found_files) == 0:
        return { "message": f"Chatbot trained on {whatsapp_export_path_list} successfully"}
    else:
        files = ", ".join(not_found_files)
        return { "message": f"File {files} not found"}



# liest aus einer oder mehrerer JSON-Dateien eine oder mehrere Listen aus und leitet diese an den ListTrainer weiter
def train_on_lists_by_json_service(json_paths_list):
    list_trainer = ChatpotListTrainer(chatbot)

    not_found_files = list()
    no_list_found = list()

    for path in json_paths_list:
        try:
            with open(path, "r") as file: 
                data = json.load(file)
            for item in data:
                if not isinstance(item, list):
                    raise TypeError
                list_trainer.train_on_list(item)
        except FileNotFoundError:
            not_found_files.append(path)
        except TypeError:
            no_list_found.append(path)

    if len(not_found_files) == 0 and len(no_list_found) == 0:
        return { "message": f"Chatbot trained on {len(data)} list items successfully"}
    else:
        message = ""

        if len(no_list_found) != 0:
            message += "No list in " + ", ".join(no_list_found) + " found. "

        if len(not_found_files) != 0:
            message += "File " + ", ".join(not_found_files) + " not found."
        
        return { "message": message}