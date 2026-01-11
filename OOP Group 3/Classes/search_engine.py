from .indexer import Indexer
from .query_processor import QueryProcessor
from .vectorizer import TFIDFVectorizer

class SearchEngine:
    def __init__(self):
        self.indexer = Indexer()
        self.query_processor = QueryProcessor()
        self.vectorizer = TFIDFVectorizer()
        self.documents = {}

    def add_document(self, document):
        self.documents[document.id] = document
        self.indexer.add_document(document)

    def finalize_indexing(self): #(Call this after adding all documents to build vectors)
        docs_list = list(self.documents.values())
        self.vectorizer.fit(docs_list)
        
        # Create vector for each document
        for doc in docs_list:
            vector = self.vectorizer.transform_document(doc.text)
            doc.set_vector(vector)

    def search(self, query):
        tokens = self.query_processor.process(query)
        if not tokens:
            return []
        #Convert query to vector
        query_vector = self.vectorizer.transform_query(" ".join(tokens))
        # Calculate similarity scores using dot product
        scores = {}
        for doc in self.documents.values():
            if doc.vector:  # Only score documents that have vectors
                similarity = query_vector * doc.vector  # Uses __mul__ for dot product
                if similarity > 0:
                    scores[doc.id] = similarity
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return [(self.documents[doc_id], score) for doc_id, score in ranked]
    