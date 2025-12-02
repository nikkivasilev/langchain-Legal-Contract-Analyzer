import pdfplumber


def extract_text_from_pdf(path: str) -> str:
    texts = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                texts.append(text)
    return "\n\n".join(texts)

if __name__ == "__main__":
    import sys
    path = sys.argv[1]
    print(extract_text_from_pdf(path)[:1000])
