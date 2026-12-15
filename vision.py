
import os
import io

import streamlit as st
from dotenv import load_dotenv
from PIL import Image
from google import genai
from google.genai import types

# Page configuration
st.set_page_config(
    page_title="AI Invoice Analyzer",
    page_icon="📄",
    layout="centered"
)

# Load API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Google API key not found. Please configure your .env file.")
    st.stop()

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Application title
st.title("📄 AI Invoice Analyzer")
st.write("Upload an invoice and ask questions to understand its contents.")

# Upload invoice
uploaded_file = st.file_uploader(
    "Upload your invoice",
    type=["jpg", "jpeg", "png"]
)

# Display uploaded image
image_bytes = None

if uploaded_file is not None:
    image_bytes = uploaded_file.getvalue()

    try:
        image = Image.open(io.BytesIO(image_bytes))
        image.verify()

        st.image(image_bytes, caption="Uploaded Invoice", width="stretch")

    except Exception:
        st.error("Invalid image. Please upload a valid JPG or PNG file.")
        image_bytes = None

# User question
question = st.text_area(
    "Ask a question about your invoice",
    placeholder="Example: What is the total invoice amount?"
)

# Gemini analysis
def analyze_invoice(image_data, mime_type, user_question):

    prompt = """
    You are an AI assistant specialized in invoice analysis.
    Analyze the provided invoice image carefully.
    Answer the user's question using only the information
    visible in the invoice.

    If any information is unclear or missing, mention that
    instead of making assumptions.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            prompt,
            types.Part.from_bytes(
                data=image_data,
                mime_type=mime_type
            ),
            f"User question: {user_question}"
        ]
    )

    return response.text


# Submit button
if st.button("Analyze Invoice", type="primary"):

    if uploaded_file is None or image_bytes is None:
        st.warning("Please upload a valid invoice image.")

    elif not question.strip():
        st.warning("Please enter a question about the invoice.")

    else:
        try:
            with st.spinner("Analyzing your invoice..."):

                result = analyze_invoice(
                    image_bytes,
                    uploaded_file.type,
                    question
                )

            if result:
                st.subheader("Analysis Result")
                st.write(result)
            else:
                st.warning("No response was generated. Please try again.")

        except Exception:
            st.error(
                "Unable to analyze the invoice. "
                "Please check your API configuration and try again."
            )
