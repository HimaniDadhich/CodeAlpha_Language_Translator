import streamlit as st
from deep_translator import GoogleTranslator
import pyperclip

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")

st.title("🌐 Language Translation Tool")

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Russian": "ru",
    "Italian": "it"
}

text = st.text_area("Enter Text")

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("Source Language", list(languages.keys()))

with col2:
    target = st.selectbox("Target Language", list(languages.keys()))

if st.button("Translate"):

    if text.strip():

        try:
            translated = GoogleTranslator(
                source=languages[source],
                target=languages[target]
            ).translate(text)

            st.subheader("Translated Text")
            st.success(translated)

            if st.button("Copy Translation"):
                pyperclip.copy(translated)
                st.success("Copied Successfully!")

        except Exception as e:
            st.error(e)

    else:
        st.warning("Please enter some text.")