import os
from Factories.document_factories import DocumentFactory
from Utils.file_readers import read_txt, read_pdf, read_docx

# FileDocumentLoader

class FileDocumentLoader:
    @staticmethod
    def load(file_path, doc_id):
        if file_path.endswith(".txt"):
            text = read_txt(file_path)
        elif file_path.endswith(".pdf"):
            text = read_pdf(file_path)
        elif file_path.endswith(".docx"):
            text = read_docx(file_path)
        else:
            raise ValueError("Unsupported file format")
        
        filename = os.path.basename(file_path)
        return DocumentFactory.create_text_document(doc_id, text, filename)