from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunking(pdf_text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 400,
        chunk_overlap = 100
    )

    chunk = splitter.split_text(pdf_text)

    return chunk