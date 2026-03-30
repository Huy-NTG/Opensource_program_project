from langchain_community.document_loaders import PDFPlumberLoader

def load_pdf(file_path: str):
    loader = PDFPlumberLoader(file_path)
    return loader.load()