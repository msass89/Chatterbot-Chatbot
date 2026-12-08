from chatterbot.trainers import ChatterBotCorpusTrainer

# trainiert den Chatbot mit Corpus Files
# Corpus Files werden auf https://github.com/gunthercox/chatterbot-corpus bereitgestellt
class ChatpotCorpusTrainer(ChatterBotCorpusTrainer):
    def __init__(self, chatbot):
        super().__init__(chatbot)

    # nimmt Pfad zu Corpus-Datei und trainiert Chatbot darauf
    def train_on_corpus_file(self, corpus_file_path):
        self.train(corpus_file_path)