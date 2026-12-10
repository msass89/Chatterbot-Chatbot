from chatterbot.trainers import ListTrainer

# trainiert den Chatbot auf spezielle vordefinierte Fragen
class ChatpotListTrainer(ListTrainer):
    def __init__(self, chatbot):
        super().__init__(chatbot)

    # nimmt Liste entgegen und trainiert chatbot darauf
    def train_on_list(self, list):
        self.train(list)
