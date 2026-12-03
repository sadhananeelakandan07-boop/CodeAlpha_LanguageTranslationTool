import io

import requests
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
from gtts.lang import tts_langs

st.set_page_config(page_title="Language Translator")
st.title("Language Translation Tool")


@st.cache_data
def get_languages():
    return GoogleTranslator().get_supported_languages(as_dict=True)


def translate(text, source, target):
    """Call Google Translate's public endpoint (no API key needed)."""
    response = requests.post(
        "https://translate.googleapis.com/translate_a/single",
        params={"client": "gtx", "sl": source, "tl": target, "dt": "t"},
        data={"q": text},
        timeout=15,
    )
    response.raise_for_status()
    return "".join(part[0] for part in response.json()[0] if part[0])


languages = get_languages()
names = list(languages)

col1, col2 = st.columns(2)
source = col1.selectbox("Source language", ["auto"] + names)
target = col2.selectbox("Target language", names, index=names.index("hindi"))
text = st.text_area("Enter text", max_chars=4500)

if st.button("Translate"):
    st.session_state.pop("result", None)
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            src = "auto" if source == "auto" else languages[source]
            st.session_state["result"] = (translate(text, src, languages[target]), languages[target])
        except Exception as e:
            st.error(f"Translation failed: {e}")

if "result" in st.session_state:
    translated, code = st.session_state["result"]
    st.subheader("Translation")
    st.code(translated, language=None, wrap_lines=True)  # has a copy button
    if code in tts_langs():
        try:
            audio = io.BytesIO()
            gTTS(translated, lang=code).write_to_fp(audio)
            st.audio(audio.getvalue(), format="audio/mp3")
        except Exception as e:
            st.info(f"Audio unavailable: {e}")
