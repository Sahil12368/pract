from pypdf import PdfReader

def get_text_from_pdf(uploaded_pdf_location):

    pdf_reader = PdfReader(uploaded_pdf_location)

    complete_pdf_text = ""

    for page in pdf_reader.pages:

        page_text = page.extract_text()

        if page_text:
            complete_pdf_text += page_text

    return complete_pdf_text