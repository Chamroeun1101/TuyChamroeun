# Indexer class

class Indexer:
    def __init__(self):
        self.index = {}

    def add_document(self, document):
        words = document.text.lower().split()
        for word in words:
            if word not in self.index:
                self.index[word] = set()
            self.index[word].add(document.id)

    def search(self, word):
        return self.index.get(word, set())
    