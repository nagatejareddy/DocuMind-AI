class ChatMemory:

    def __init__(self):
        self.history = []

    def save(self, question, answer):
        self.history.append(
            {
                "question": question,
                "answer": answer,
            }
        )

    def load(self):
        return self.history

    def clear(self):
        self.history = []