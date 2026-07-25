import PyPDF2


def read_pdf(uploaded_file):

    text = ""

    try:

        reader = PyPDF2.PdfReader(uploaded_file)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

        return text

    except Exception as e:

        return f"❌ PDF Error: {e}"