import re # importiert das re-Modul zur Unterstützung von regular Expression patterns



# Methoden definieren verschiedene Regex-Patterns zum Reinigen von WhatsApp Chatdaten
# r"..." ist ein raw string literal -> Backslashes werden nicht als escape characters (z.B. \n ) behandelt
# \s steht für Whitespaces (" ")
# \w steht für Buchstaben (A-Z, a-z), Zahlen (0-9) oder Underscores (_)
# \d steht für Ziffern (0-9)
# [...] steht für entweder oder
# + steht für ein oder mehrere



# nimmt eine ungereinigte Chatdatei entgegen und gibt sie bereinigt zurück
def clean_whatsapp_chat(chat_export_file):
    message_tuple = remove_chat_metadata(chat_export_file)
    cleaned_message_tuple = tuple(filter(lambda x : remove_non_message_text(x), message_tuple))
    grouped_list = group_messages_by_user(cleaned_message_tuple)
    return grouped_list


# öffnet die Chatdatei, ersetzt das zuvor definierte Datumspattern mit "" und gibt sie als Tuple zurück
def remove_chat_metadata(chat_export_file):
    pattern = get_whatsapp_cleaning_pattern() 

    with open(chat_export_file, "r") as corpus_file: 
        content = corpus_file.read()
    cleaned_corpus = re.sub(pattern, "", content) 

    return tuple(cleaned_corpus.split("\n"))


# definiert den Regex-Pattern der Datumsangaben am Anfang von Chat-Nachrichten
# definiert zum Beispiel den Pattern für "1/15/26, 15:04 - " für die Chatnachricht "1/15/26, 15:04 - Martin: I let you"
def get_whatsapp_cleaning_pattern():
    date_time = r"(\d+/\d+/\d+,\s\d+:\d+)"  # sucht zum Beispiel nach dem Pattern "1/15/26, 14:50"
    dash_whitespace = r"\s-\s"  # sucht nach dem Pattern " - "

    return date_time + dash_whitespace


# gruppiert mehrere Nachrichten ein und des selben Users in ein List-Item
def group_messages_by_user(message_tuple):
    username_pattern = r"^([\w\s]+):\s"  # z.B. "Martin: "
    grouped_list = list()
    previous_username = ""
    for i in range(len(message_tuple)):
        if i != 0 and message_tuple[i].startswith(previous_username):
            previous_username = re.match(username_pattern, message_tuple[i]).group()
            clean_message = " " + re.sub(username_pattern, "", message_tuple[i])
            grouped_list[len(grouped_list)-1] += clean_message
        else:
            previous_username = re.match(username_pattern, message_tuple[i]).group()
            clean_message = re.sub(username_pattern, "", message_tuple[i])
            grouped_list.append(clean_message)

    return grouped_list
        

# filtert die erste Zeile (1/15/26, 14:50 - Messages and calls are end-to-end encrypted....)
# filtert Zeilen mit "<Media omitted>"
def remove_non_message_text(text_line):
    if "Messages and calls are end-to-end encrypted" in text_line:
        return False
    elif "<Media omitted>" in text_line:
        return False
    else:
        return True


# if __name__ == "__main__":
#     message_tuple = remove_chat_metadata("backend/training_files/chat.txt")
#     cleaned_message_tuple = tuple(filter(lambda x : remove_non_message_text(x), message_tuple))
#     grouped_list = group_messages_by_user(cleaned_message_tuple)
#     print(message_tuple)
#     print(cleaned_message_tuple)
#     print(grouped_list)