
import streamlit as st
from deep_translator import MyMemoryTranslator

st.set_page_config(
    page_title="Lingua - Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Lingua - Language Translation Tool")
st.caption("Translate text between different languages.")

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Japanese": "ja"
}

col1, col2 = st.columns(2)

with col1:
    source_name = st.selectbox(
        "Translate from",
        list(languages.keys()),
        index=0
    )

with col2:
    target_name = st.selectbox(
        "Translate to",
        list(languages.keys()),
        index=1
    )

source_text = st.text_area(
    "Enter text",
    placeholder="Type your text here...",
    height=180
)

if st.button("Translate", type="primary", use_container_width=True):
    if not source_text.strip():
        st.warning("Please enter some text.")
    elif source_name == target_name:
        st.warning("Please select different languages.")
    else:
        try:
            with st.spinner("Translating..."):
                translated = MyMemoryTranslator(
                    source=source_name.lower(),
                    target=target_name.lower()
                ).translate(source_text)

            if translated:
                st.subheader("Translated Text")
                st.text_area("Result", value=translated, height=150)

                st.download_button(
                    "Download Translation",
                    data=translated,
                    file_name="translation.txt"
                )

                st.success("Translation completed!")
            else:
                st.warning("No translation available.")

        except Exception as e:
            st.error("Translation failed. Please try again.")
            st.caption(str(e))

st.divider()
st.caption("Developed using Python, Streamlit and MyMemory.")
