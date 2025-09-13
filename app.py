import streamlit as st
from googletrans import Translator, LANGUAGES
from langdetect import detect

# Translator object
translator = Translator()

# Streamlit App
st.set_page_config(page_title="Language Translator", page_icon="🌍", layout="centered")

st.title("🌍 Language Translator App")

# Input text
input_text = st.text_area("Enter text here:")

if input_text:
    # Detect language
    detected_lang = detect(input_text)
    st.write(f"**Detected Language:** {LANGUAGES.get(detected_lang, 'Unknown')}")

    # Dropdown for target language
    target_lang = st.selectbox(
        "Select target language:",
        options=list(LANGUAGES.keys()),
        format_func=lambda x: LANGUAGES[x].capitalize()
    )

    if st.button("Translate"):
        try:
            translated = translator.translate(input_text, src=detected_lang, dest=target_lang)
            st.success(f"**Translated Text ({LANGUAGES[target_lang]}):**")
            st.write(translated.text)
        except Exception as e:
            st.error(f"Error: {str(e)}")
