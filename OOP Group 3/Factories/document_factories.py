from Classes.document import Document

class DocumentFactory:
    @staticmethod
    def create_text_document(doc_id, text, source=None):
        return Document(doc_id, text, source)
    
