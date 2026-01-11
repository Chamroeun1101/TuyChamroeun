# QueryProcessor

class QueryProcessor:
    stop_words = {"the", "is", "and", "a", "an", "of", "to", "in", "on"}

    def process(self, text):
        text = text.lower()
        tokens = text.split()
        return [w for w in tokens if w not in self.stop_words]