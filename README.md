# Local AI dashboard

## Description
This is Fast API backend and the frontend interface for a multi-service AI dashboard. It is built using Gradio and interacts with a FastAPI backend for various AI services such as chat, speech-to-text, translation, OCR, and text-to-speech.

## Installation
To run this project, you need to have Python installed (use .venv). You can then install the required dependencies using pip:

```bash
pip install -r requirements.txt

```

## Usage

To run the backend, execute the following command in one your terminal:

```bash
source .venv/bin/activate
uvicorn main:app --reload
```

To run the frontend, execute the following command in another your terminal:

```bash
source .venv/bin/activate
python frontend.py
```

This will launch the Gradio interface on `http://localhost:7862`. The UI consists of several tabs, each providing access to different AI services.

## Tabs
1. **Chat (LLM)**: Allows you to interact with a chatbot using LLM.
2. **STT (Whisper)**: Transcribes speech to text using Whisper.
3. **Translation (NLLB)**: Translates text from one language to another using NLLB.
4. **OCR (Vision)**: Extracts text from images using OCR.
5. **Voice (Piper)**: Converts text to speech using Piper TTS.

## Configuration
The `API_URL` variable in `frontend.py` should be set to the address of your FastAPI backend. The default value is `http://localhost:8000`.

## Contributing
Feel free to contribute to this project by opening issues or submitting pull requests. Pull requests must include:

- A description of the changes
- Any new dependencies
- Test cases for the new functionality

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author
```
- [Alex](https://github.com/amxela435)
```