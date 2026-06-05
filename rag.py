from utils.pdf_loader import get_text_from_pdf
from utils.chunking import chunking
from utils.embedding import create_vector_store
from langchain_classic.chat_models import init_chat_model
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from config import GOOGLE_API_KEY

def process_uploaded_pdf(uploaded_pdf_location):

    complete_pdf_text = get_text_from_pdf(
        uploaded_pdf_location
    )

    chunks = chunking(complete_pdf_text)

    vector_db = create_vector_store(chunks)


def ask_question(question):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_db = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    retrieved_chunks = vector_db.similarity_search(
        question,
        k=3
    )

    context = ""

    for chunk in retrieved_chunks:
        context += chunk.page_content + "\n"

    model = init_chat_model(
    model="gemini-3.1-flash-lite",
    model_provider="google_genai"
    )

    prompt = f"""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {question}
    """

    response = model.invoke(prompt)

    return response.content
