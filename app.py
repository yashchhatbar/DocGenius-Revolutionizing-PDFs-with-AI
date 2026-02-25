import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API")
if not API_KEY:
    st.error("❌ GEMINI_API not found in .env")
    st.stop()

# Create Gemini client
client = genai.Client(api_key=API_KEY)

st.set_page_config(page_title="Gemini AI Content Generator")
st.title("🤖 Gemini AI Content Generator")

prompt = st.text_input("Enter a prompt:")

if prompt:
    response = client.models.generate_content(
        model="gemini-1.0-pro",   # ✅ THIS WORKS FOR ALL KEYS
        contents=prompt
    )
    st.subheader("Response")
    st.write(response.text)
else:
    st.info("Enter a prompt to generate content")