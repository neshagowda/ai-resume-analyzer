import pdfplumber

def extract_text_from_pdf(file_stream):
    """Reads all pages of an uploaded PDF and returns plain text."""
    text = ""
    with pdfplumber.open(file_stream) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()
