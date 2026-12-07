# CodeAlpha Language Translation Tool

A Streamlit web application that translates text between languages using the Google Translate service through the `deep-translator` Python library.

## Features
- Text input
- Automatic source-language detection or manual source selection
- Target-language selection
- Translation output
- Download translated text
- Basic input validation and error handling

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   streamlit run app.py
   ```

The translation service requires an internet connection. `deep-translator` uses the Google Translate service; it is not an official Google Cloud Translation API integration.

## Technologies
Python, Streamlit, deep-translator.
