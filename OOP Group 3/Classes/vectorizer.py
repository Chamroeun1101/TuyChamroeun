from Classes.vector import Vector

class TFIDFVectorizer:
    def __init__(self):
        self.word_to_index = {}
        self.doc_freq = {}
        self.total_docs = 0

    def fit(self, documents):
        """Learn vocabulary and document frequencies"""
        self.total_docs = len(documents)
        
        # Build vocabulary
        for doc in documents:
            words = set(doc.text.lower().split())
            for word in words:
                self.doc_freq[word] = self.doc_freq.get(word, 0) + 1
                
                if word not in self.word_to_index:
                    self.word_to_index[word] = len(self.word_to_index)
        
    def transform_document(self, text):
        """Convert text to TF-IDF vector"""
        words = text.lower().split()
        
        # Term frequency
        tf = {}
        for word in words:
            tf[word] = tf.get(word, 0) + 1
        
        # Normalize TF
        for word in tf:
            tf[word] = tf[word] / len(words)
        
        # Create vector with TF-IDF values
        vector_size = len(self.word_to_index)
        values = [0.0] * vector_size
        
        for word, tf_val in tf.items():
            if word in self.word_to_index:
                idx = self.word_to_index[word]
                # IDF calculation
                idf = 1.0  # Default if word not in training
                if word in self.doc_freq:
                    idf = 1 + (self.total_docs / (1 + self.doc_freq[word]))
                values[idx] = tf_val * idf
        
        return Vector(values)
    
    def transform_query(self, text):
        """Convert query text to vector (similar to document but different weighting)"""
        return self.transform_document(text)