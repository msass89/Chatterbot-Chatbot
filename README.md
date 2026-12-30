# 1. Projektbeschreibung

Innerhalb des Projekts habe ich einen Chatbot mithilfe der ChatterBot-Bibliothek gebaut, mit welchem man simple Unterhaltungen über Pflanzen führen kann.

Ein Großteil der Projektarbeit bestand im Trainieren des Chatbots mit diversen Daten mithilfe der in der ChatterBot-Bibliothek enthaltenen Trainer-Klassen. Innerhalb meines Projekts waren dies konkret die `ListTrainer`-Klasse und die `CorpusTrainer`-Klasse. Die verwendeten Daten stammen aus verschiedenen Datenquellen und wurden teilweise von mir per Code bereinigt und in ein für das Chatbot-Training geeignetes Format gebracht.

Der Chatbot ist in eine simple FastAPI-API eingebettet, welche definierte Endpunkte zur Interaktion mit dem Chatbot und zur Einspeisung von Trainingsdaten enthält.

# 2. Projektziel

Das Ziel meines Projekts war es, einen persönlichen ersten Einstieg in die Entwicklung von KI-gestützten Anwendungen und ein grundlegendes Verständnis der Funktionsweise eines Chatbots zu erhalten, auf welches ich in weiterführenden Projekten in der Zukunft aufbauen kann.

# 3. Verwendete Technologien

- Python 3.9
- FastAPI
- ChatterBot-Bibliothek
- SQLite-Datenbank

# 4. Anwendungsaufbau und Komponenten

![alt text](image.png)

# 5. API-Endpunkte

| Methode | Route | Beschreibung |
|---|---|---|
| POST | `/chat/request` | Nimmt eine Chatnachricht im Body entgegen und gibt über den Chatbot-Service eine Chatbot-Antwort zurück. |
| POST | `/train/list` | Nimmt eine Liste mit mindestens zwei Strings mit möglichen Konversationen entgegen und leitet diese über den Chatbot-Service an den ListTrainer weiter. Gibt eine Erfolgs- oder Fehlermeldung über die HTTP-Response zurück. |
| POST | `/train/corpus` | Nimmt eine Liste mit Dateipfaden zu einer oder mehreren Corpus-Dateien entgegen und leitet diese über den Chatbot-Service an den CorpusTrainer weiter. Gibt eine Erfolgs- oder Fehlermeldung über die HTTP-Response zurück. |
| POST | `/train/whatsapp` | Nimmt eine Liste mit einem oder mehreren Dateipfaden zu WhatsApp-Chat-Export-Dateien entgegen und löst über den Chatbot-Service die entsprechende Bereinigungs- und Trainingslogik aus. Gibt eine Erfolgs- oder Fehlermeldung über die HTTP-Response zurück. |
| POST | `/train/lists_json` | Nimmt eine Liste mit einem oder mehreren Dateipfaden zu JSON-Dateien entgegen, welche wiederum mehrere Listen enthalten können. Diese werden über den Chatbot-Service im Bulk an den ListTrainer weitergeleitet. Gibt eine Erfolgs- oder Fehlermeldung über die HTTP-Response zurück. |

# 6. Praktische Umsetzung und Verwendung von KI

Das Projekt ist zum großen Teil in Anlehnung an das Tutorial *„Chatterbot: Build A Chatbot With Python“* auf der Internetseite Real Python entstanden:

[Real Python – Chatterbot: Build A Chatbot With Python](https://realpython.com/build-a-chatbot-python-chatterbot/)

Neben dem dort verwendeten Code habe ich selbstständig Erweiterungen vorgenommen.

Alternativ zu der im Tutorial vorgeschlagenen Chatbot-Interaktion über die Konsole habe ich den Chatbot innerhalb einer FastAPI-Backend-Architektur eingebunden. Grundvoraussetzung zur Nutzung von FastAPI war zunächst die Installation von `uv` als Alternative zum `pip`-Package-Manager.

Hilfreich war dabei die offizielle `uv`-Dokumentation (*„Installing uv“*):

[uv – Installing uv](https://docs.astral.sh/uv/getting-started/installation/)

Bei der Installation und der Startkonfiguration der FastAPI-Anwendung war des Weiteren die FastAPI-Dokumentation hilfreich. Dies waren insbesondere die Artikel *„Tutorial – User Guide“* und *„First Steps“*:

- [FastAPI – Tutorial: User Guide](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI – First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/)

KI habe ich hier hauptsächlich zum Start des Projekts als Ideengeber für die Findung einer sinnvollen Projekt- und Ordnerstruktur verwendet. Die KI war insbesondere hilfreich bei der Erklärung des Zwecks von virtuellen Umgebungen innerhalb von Python-Projekten und bei der Verwendung der Datei `__init__.py`.

Zum Trainieren des Chatbots musste ich eine Instanz der ChatterBot-`ListTrainer`-Klasse erzeugen. Die ListTrainer-Klasse nimmt Listen mit möglichen Frage-Antwort-Paaren entgegen und speichert diese in der SQLite-Datenbank mit den Trainingsdaten ab.

Im Tutorial wurde eine WhatsApp-Chat-Export-Datei bereitgestellt (als `chat.txt` im Ordner `training_files` hinterlegt), zusammen mit einer Anleitung, wie man diese Datei bereinigt und entsprechend in eine Liste umwandeln kann, damit diese vom ListTrainer verarbeitet werden kann. Den auf der Tutorial-Seite zur Verfügung gestellten Code habe ich eigenständig noch weiter modifiziert und erweitert. Der entsprechende Bereinigungscode ist im Ordner `training_files` in der Datei `cleaner.py` hinterlegt.

Des Weiteren habe ich zum Trainieren des Chatbots ChatterBot-Corpus-Dateien verwendet. Diese sind auf GitHub im folgenden Repository zu finden:

[GitHub – ChatterBot Corpus](https://github.com/gunthercox/chatterbot-corpus)

Die dort zur Verfügung gestellten Corpus-Dateien können mithilfe der CorpusTrainer-Klasse zum Trainieren des Chatbots genutzt werden.

Außerdem habe ich weitere Daten aus den Care-Guide-Daten der Perenual Plant API bezogen:

[Perenual Plant API](https://perenual.com/)

Hier war KI vor allem darin hilfreich, mir zu erklären, wie ich die Daten aus der API innerhalb meines Codes über die `requests`-Methode in mein Projekt bekomme, um mit diesen im Anschluss weiterarbeiten zu können. Der entsprechende Code ist in der Datei `perenual_care_guide_data.py` enthalten. Dieser Code erzeugt beim direkten Ausführen eine gleichnamige JSON-Datei mit mehreren Listen. Diese können wiederum anschließend über den Endpunkt `/train/lists_json` in die Trainingsdaten des Chatbots eingespeist werden.

Neben den bereits zuvor erwähnten Anwendungsfällen habe ich KI während des Projekts hauptsächlich zum Debugging verwendet.

# 7. Fazit und Ausblick

Durch das Projekt konnte ich einen ersten Einblick in die Entwicklung von Chatbots und KI-gestützten Anwendungen gewinnen und auch meine generellen Python-Kenntnisse weiter verbessern.

Mit insgesamt ca. 1.300 Trainingsdaten in meiner Trainingsdatenbank sind bereits erste grundlegende Unterhaltungen mit dem Chatbot möglich, auch wenn dies immer noch zu wenig für wirklich überzeugende Unterhaltungen ist und auch nicht immer alle Antworten des Chatbots tatsächlich Sinn ergeben.

Weitere Verbesserungen der Chatbot-Performance könnten durch das Einspeisen weiterer Trainingsdaten oder durch die Anbindung an ein kleines LLM-Modell über einen Ollama-Client erreicht werden.

Obwohl das Bauen eines Chatbots mit der ChatterBot-Bibliothek sehr hilfreich war, um erste Kenntnisse über den Bau von Chatbots sowie die Erkundung geeigneter Datenquellen und deren Formatierung zu erlangen, würde ich in zukünftigen Projekten eher auf die LangChain-Bibliothek zurückgreifen.

Während ChatterBot nur das Trainieren mit einfachen Frage-Antwort-Paaren zulässt und daher eher für die Entwicklung sehr simpler Chatbots geeignet ist, unterstützt LangChain auch die Anbindung größerer LLMs wie beispielsweise OpenAI oder den Zugriff des Chatbots auf externe Datenquellen wie Internetseiten oder PDF-Dokumente.