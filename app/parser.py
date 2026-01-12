import fitz  # PyMuPDF
from unstructured.partition.auto import partition
from typing import List, Dict, Any

class DocumentParser:
    def __init__(self):
        pass

    def parse_pdf(self, file_path: str) -> str:
        """Extract text from PDF using PyMuPDF."""
        text = ""
        with fitz.open(file_path) as doc:
            for page in doc:
                text += page.get_text()
        return text

    def parse_with_unstructured(self, file_path: str) -> List[Dict[str, Any]]:
        """Parse document using Unstructured for table/image/text elements."""
        elements = partition(filename=file_path)
        return [el.to_dict() for el in elements]

# Example usage stub
if __name__ == "__main__":
    parser = DocumentParser()
    print("Parser initialized.")
