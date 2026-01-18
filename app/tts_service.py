import os
import subprocess
import logging

logger = logging.getLogger("main")

class TTSService:
    def __init__(self):
        # Update this path to where you extracted the piper binary
        self.piper_path = "./piper/piper" 
        self.model_path = "./models/tts/en_US-lessac-medium.onnx"

    def synthesize(self, text: str, output_path: str):
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model not found: {self.model_path}")

        # Construct the command
        # echo "text" | ./piper --model model.onnx --output_file out.wav
        command = [
            self.piper_path,
            "--model", self.model_path,
            "--output_file", output_path
        ]

        try:
            # Run the command and pipe the text into stdin
            process = subprocess.Popen(
                command,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            stdout, stderr = process.communicate(input=text)

            if process.returncode != 0:
                logger.error(f"Piper Error: {stderr}")
                raise Exception(f"Piper failed: {stderr}")
            
            return output_path
        except Exception as e:
            logger.error(f"TTS Synthesis failed: {str(e)}")
            raise e