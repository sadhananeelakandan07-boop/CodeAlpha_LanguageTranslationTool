# Language Translation Tool

Translate text between languages, with copy and text-to-speech. Needs internet.

## Run

```
pip install -r requirements.txt
streamlit run app.py
```

## How it works

The Streamlit UI sends text to Google Translate through its public endpoint (no API key); deep-translator supplies the language list, then gTTS creates audio.
