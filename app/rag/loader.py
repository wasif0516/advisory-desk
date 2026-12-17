from pypdf import PdfReader

def load_pdf_text(path: str) -> str:
    reader = PdfReader(path)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)

def chunk_text(text: str, chunk_size: int = 800) -> list[str]:
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    chunks = []
    current = ""
    for line in lines:
        if current and len(current) + len(line) + 1 > chunk_size:
            chunks.append(current)
            current = line
        else:
            current = f"{current} {line}".strip()
    if current:
        chunks.append(current)
    return chunks