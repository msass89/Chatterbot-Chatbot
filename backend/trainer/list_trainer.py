from chatterbot.trainers import ListTrainer

# trainiert den Chatbot auf spezielle vordefinierte Fragen
class ChatpotListTrainer(ListTrainer):
    def __init__(self, chatbot):
        super().__init__(chatbot)

        # ChatterBot behandelt das erste List-Item als Aussage und das zweite List-Item als akzeptable Antwort
        self.train([
            "Hi",
            "Welcome, friend 🤗",
        ])
        self.train([
            "Are you a plant?",
            "No, I'm the pot below the plant!",
        ])

    # nimmt Liste entgegen und trainiert chatbot darauf
    def train_on_list(self, list):
        self.train(list)
