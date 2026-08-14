import os
import re
import pypdf

def extract_text_from_pdf(file_path: str) -> str:
    """Extracts text content from a PDF file with fallback text extraction."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    text = ""
    try:
        reader = pypdf.PdfReader(file_path)
        for page_num, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text and page_text.strip():
                text += f"\n--- Page {page_num + 1} ---\n" + page_text
    except Exception as e:
        print(f"pypdf extraction warning on {file_path}: {e}")
        
    # Fallback raw byte string extraction if pypdf returned empty
    if not text.strip():
        try:
            with open(file_path, "rb") as f:
                content = f.read()
                # Find all printable ASCII text strings in PDF
                strings = re.findall(b"[\x20-\x7E]{4,}", content)
                extracted_lines = [s.decode("ascii", errors="ignore") for s in strings if not s.startswith(b"/") and not s.startswith(b"%")]
                if extracted_lines:
                    text = "\n".join(extracted_lines)
        except Exception as ex:
            print(f"Fallback text extraction error: {ex}")
            
    return text.strip()
