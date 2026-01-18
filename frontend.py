import gradio as gr
import requests
import os

# The address of your FastAPI backend
API_URL = "http://localhost:8000"

# --- API Interaction Functions ---

import json

def chat_ui_stream(message, history):
    """
    Parses the streaming 'data: ' chunks from the backend.
    """
    try:
        payload = {
            "prompt": message,
            "system_prompt": "You are a technical assistant.",
            "stream": True 
        }
        
        # We use stream=True here to process chunks as they arrive
        with requests.post(
            f"{API_URL}/chat/simple", 
            json=payload,
            headers={"accept": "application/json", "Content-Type": "application/json"},
            stream=True 
        ) as resp:
            if resp.status_code == 200:
                full_response = ""
                # Iterate over the lines sent by the backend
                for line in resp.iter_lines():
                    if line:
                        decoded_line = line.decode("utf-8")
                        
                        # Remove the 'data: ' prefix to get the JSON string
                        if decoded_line.startswith("data: "):
                            json_str = decoded_line[6:]
                            try:
                                data = json.loads(json_str)
                                chunk = data.get("response", "")
                                full_response += chunk
                                # Yield the accumulated text for the typewriter effect
                                yield full_response
                            except json.JSONDecodeError:
                                continue 
            else:
                yield f"Error {resp.status_code}: {resp.text}"
    except Exception as e:
        yield f"Connection Error: {str(e)}"

def respond(message, chat_history):
    # 1. Add user message and empty assistant placeholder
    chat_history.append({"role": "user", "content": message})
    chat_history.append({"role": "assistant", "content": ""})
    
    # 2. Iterate through the generator
    for partial_text in chat_ui_stream(message, chat_history[:-2]):
        chat_history[-1]["content"] = partial_text
        # Yielding updates the UI in real-time
        yield "", chat_history


def translate_ui(text, src, tgt):
    """Calls the NLLB translation service."""
    resp = requests.post(f"{API_URL}/translate/", json={"text": text, "src_lang": src, "tgt_lang": tgt})
    return resp.json().get("translated_text", "Translation Error")

def ocr_ui(img):
    """Saves the uploaded image and sends it to the OCR endpoint."""
    if img is None: return "No image uploaded."
    img.save("temp_ocr.jpg")
    with open("temp_ocr.jpg", "rb") as f:
        resp = requests.post(f"{API_URL}/ocr/extract-text", files={"file": f})
    return resp.json().get("text", "OCR Processing Error")

def tts_ui(text):
    """Sends text to Piper TTS and returns the generated .wav file path."""
    if not text.strip(): return None
    resp = requests.post(f"{API_URL}/tts/synthesize", json={"text": text})
    if resp.status_code == 200:
        output_file = "output_frontend.wav"
        with open(output_file, "wb") as f:
            f.write(resp.content)
        return output_file
    return None

def stt_ui(audio_path):
    """Sends audio file path to Whisper ASR for transcription."""
    if not audio_path:
        return "Please upload or record audio first."
    with open(audio_path, "rb") as f:
        resp = requests.post(f"{API_URL}/asr/transcribe", files={"file": f})
    return resp.json().get("text", "Transcription failed.")

# --- Gradio UI Layout ---

with gr.Blocks(title="AI Series Engine") as demo:
    gr.Markdown("#  Multi-Service AI Dashboard")
    gr.Markdown("Connected to FastAPI Backend at: " + API_URL)
    
    with gr.Tabs():
        # 1. Chat Tab
        with gr.TabItem("Chat (Llama 3)"):
            chatbot = gr.Chatbot(label="Conversation", height=450)
            with gr.Row():
                msg = gr.Textbox(placeholder="Type a message...", label="Your Input", scale=9)
                submit_btn = gr.Button("Send", scale=1)
            clear = gr.ClearButton([msg, chatbot])
            
            submit_btn.click(respond, [msg, chatbot], [msg, chatbot])
            msg.submit(respond, [msg, chatbot], [msg, chatbot])
            

        # 2. STT Tab
        with gr.TabItem("STT (Whisper)"):
            gr.Markdown("### Speech-to-Text Transcription")
            with gr.Row():
                audio_input = gr.Audio(type="filepath", label="Record or Upload Audio")
                with gr.Column():
                    stt_btn = gr.Button("Transcribe Audio", variant="primary")
                    stt_output = gr.Textbox(label="Resulting Text", lines=5)
            stt_btn.click(stt_ui, inputs=audio_input, outputs=stt_output)

        # 3. Translation Tab
        with gr.TabItem("Translation (NLLB)"):
            with gr.Row():
                with gr.Column():
                    t_input = gr.Textbox(label="Text to Translate", lines=4)
                    t_src = gr.Dropdown(["eng_Latn", "rus_Cyrl", "deu_Latn", "fra_Latn", "srp_Cyrl", "srp_Latn"], value="eng_Latn", label="From")
                    t_tgt = gr.Dropdown(["rus_Cyrl", "eng_Latn", "fra_Latn", "deu_Latn", "srp_Cyrl", "srp_Latn"], value="rus_Cyrl", label="To")
                    t_btn = gr.Button("Translate", variant="primary")
                t_output = gr.Textbox(label="Translation Result", lines=6)
            t_btn.click(translate_ui, inputs=[t_input, t_src, t_tgt], outputs=t_output)

        # 4. OCR Tab
        with gr.TabItem("OCR (Vision)"):
            with gr.Row():
                o_input = gr.Image(type="pil", label="Upload Image/Document")
                with gr.Column():
                    o_btn = gr.Button("Extract Text", variant="primary")
                    o_output = gr.Textbox(label="Detected Text", lines=10)
            o_btn.click(ocr_ui, inputs=o_input, outputs=o_output)

        # 5. TTS Tab
        with gr.TabItem("Voice (Piper)"):
            with gr.Row():
                v_input = gr.Textbox(label="Text to Convert to Speech", lines=4)
                with gr.Column():
                    v_btn = gr.Button("Generate Voice", variant="primary")
                    v_output = gr.Audio(label="Playback")
            v_btn.click(tts_ui, inputs=v_input, outputs=v_output)

# --- Launch Sequence ---
if __name__ == "__main__":
    # Launching on 7862 to avoid conflicts with previous sessions
    demo.launch(
        server_name="0.0.0.0", 
        server_port=7862, 
        theme=gr.themes.Soft()
    )