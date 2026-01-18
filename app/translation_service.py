from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
import torch

class TranslationService:
    def __init__(self):
        self.model_name = "facebook/nllb-200-distilled-600M"
        self.model = None
        self.tokenizer = None
        self.translator = None

    # def load(self):
    #     if self.translator is None:
    #         self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
    #         self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name)
    #         self.translator = pipeline(
    #             "translation",
    #             model=self.model,
    #             tokenizer=self.tokenizer,
    #             device=-1  # Force CPU
    #         )

    def load(self):
        if self.translator is None:
            # Define your project's model path
            save_path = "./models/nllb-600M"
        
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name, 
                cache_dir=save_path
            )
            self.model = AutoModelForSeq2SeqLM.from_pretrained(
                self.model_name, 
                cache_dir=save_path
            )
            self.translator = pipeline(
                "translation",
                model=self.model,
                tokenizer=self.tokenizer,
                device=-1
            )

    def translate(self, text: str, src_lang: str, tgt_lang: str):
        self.load()
        # NLLB uses specific language codes like 'rus_Cyrl' for Russian or 'eng_Latn' for English
        result = self.translator(text, src_lang=src_lang, tgt_lang=tgt_lang)
        return result[0]['translation_text']