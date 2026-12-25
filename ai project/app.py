import os
import streamlit as st
from google import genai
from pypdf import PdfReader
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

st.title("📚 AI Study Notes Assistant")

if not api_key:
    st.error("Google API key is missing.")
    st.stop()

client = genai.Client(api_key=api_key)

uploaded_file = st.file_uploader(
    "Upload your study notes (PDF)", type="pdf"
)

if uploaded_file:
    if uploaded_file.size == 0:
        st.error("The uploaded PDF is empty.")
    else:
        reader = PdfReader(uploaded_file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        if not text.strip():
            st.warning("No readable text found. This PDF might be a scanned image.")
        else:
            st.success("PDF loaded! Ask any question about your notes below.")

            question = st.text_input("What would you like to know?")

            if question:
                with st.spinner("Thinking..."):
                    prompt = f"Answer based on these notes:\n{text[:15000]}\n\nQuestion: {question}"

                    response = client.models.generate_content(
                        model="gemini-3.5-flash",
                        contents=prompt
                    )

                    st.write(response.text)