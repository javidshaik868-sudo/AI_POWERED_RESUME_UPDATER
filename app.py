from dotenv import load_dotenv
import os
import streamlit as st

from backend.parser import extract_text, extract_metadata
from backend.embeddings import get_embedding
from backend.vector_db import store_embedding, search

# ==============================
# LOAD ENV VARIABLES
# ==============================
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("❌ GROQ_API_KEY missing in .env file")
    st.stop()

# ==============================
# PAGE SETTINGS
# ==============================
st.set_page_config(page_title="AI Resume System", layout="wide")

st.title("📄 AI Resume Search System")

# ==============================
# UPLOAD SECTION
# ==============================
st.header("📤 Upload Resume")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF / DOCX)",
    type=["pdf", "docx"]
)

if uploaded_file is not None:

    # Extract text
    text = extract_text(uploaded_file)

    if not text:
        st.error("❌ Could not extract text from resume")
        st.stop()

    # Extract metadata
    metadata = extract_metadata(text)

    # ✅ FALLBACK FIX (IMPORTANT)
    if not isinstance(metadata, dict) or "error" in metadata:
        metadata = {
            "name": uploaded_file.name,
            "skills": [],
            "experience": "Not detected",
            "source": "fallback_metadata"
        }

    # Create embedding
    embedding = get_embedding(text)

    # Store data
    store_embedding(embedding, metadata)

    st.success("✅ Resume processed & stored successfully!")

# ==============================
# SEARCH SECTION
# ==============================
st.header("🔍 Search Candidates")

query = st.text_input(
    "Enter search query (Example: Python developer with 3 years experience)"
)

if st.button("Search Candidates"):

    if not query.strip():
        st.warning("⚠️ Please enter a search query")

    else:
        query_embedding = get_embedding(query)
        results = search(query_embedding)

        st.subheader("🎯 Matching Candidates")

        if results:
            for i, candidate in enumerate(results, 1):
                st.markdown(f"### 👤 Candidate {i}")
                st.json(candidate)
        else:
            st.warning("No matching candidates found.")