# ---------------- IMPORTS ----------------
import os
from dotenv import load_dotenv
from groq import Groq

# ---------------- LOAD ENV VARIABLES ----------------
load_dotenv()

# Debug: Check if API key is loaded
print("API KEY:", os.getenv("GROQ_API_KEY"))

# ---------------- INITIALIZE GROQ CLIENT ----------------
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# ======================================================
# TEXT EXTRACTION FUNCTION
# ======================================================
def extract_text(file):
    """
    Extract text from PDF or DOCX resume files
    """
    import pdfplumber
    import docx

    text = ""

    # ---- PDF FILE ----
    if file.name.endswith(".pdf"):
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

    # ---- DOCX FILE ----
    elif file.name.endswith(".docx"):
        document = docx.Document(file)
        for para in document.paragraphs:
            text += para.text + "\n"

    return text


# ======================================================
# METADATA EXTRACTION USING GROQ + LLAMA3
# ======================================================
def extract_metadata(text):
    """
    Extract structured metadata from resume text
    """

    prompt = f"""
    Extract the following details from the resume:

    Name
    Email
    Phone
    Skills
    Experience (years)

    Resume:
    {text}
    """

    try:
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        metadata = response.choices[0].message.content
        return metadata

    except Exception as e:
        return {"error": str(e)}