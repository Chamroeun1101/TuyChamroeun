# Document Class

class Document:
    def __init__(self, doc_id, text, source=None, vector=None):
        self.id = doc_id
        self.text = text
        self.source = source    # filename or source info
        self.vector = vector

    def set_vector(self, vector):
        self.vector = vector