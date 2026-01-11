from PyPDF2 import PdfReader
from docx import Document as DocxDocument
def read_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
    
def read_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def read_docx(path):
    doc = DocxDocument(path)
    return "\n".join(p.text for p in doc.paragraphs)

