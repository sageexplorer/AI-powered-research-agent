from lib.documents import Corpus, Document

# Create a simplified version without pdfplumber dependency
class PDFLoader:
    """
    Stub loader for PDF files.
    """
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
    
    def load(self) -> Corpus:
        # Return empty corpus since we're not using this in the retrieve_game tool
        return Corpus()
