from fastapi import FastAPI, UploadFile, File

# Import function from rag.py
from rag import process_uploaded_pdf, ask_question

# Create FastAPI application
app = FastAPI()


# Upload PDF API
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # Create location for uploaded PDF
    uploaded_pdf_location = f"uploads/{file.filename}"

    # Save PDF inside uploads folder
    with open(uploaded_pdf_location, "wb") as f:

        f.write(await file.read())

    # Send PDF location to rag.py
    process_uploaded_pdf(uploaded_pdf_location)

    return {
        "message": "PDF Uploaded Successfully"
    }

@app.get("/chat")
def chat(question: str):

    answer = ask_question(question)

    return {
        "answer": answer
    }