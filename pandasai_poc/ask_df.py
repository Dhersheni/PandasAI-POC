import pandas as pd
import pandasai as pai
from pandasai_litellm.litellm import LiteLLM
import os

class AskDF:
    def __init__(self, file_path):
        # Load CSV
        self.df = pai.read_csv(file_path)

        # Set Groq API key
        os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

        # Configure LLM (Groq)
        llm = LiteLLM(
            model="groq/llama3-70b-8192",
            api_key=os.environ["GROQ_API_KEY"]
        )

        pai.config.set({
            "llm": llm
        })

    def ask(self, question):
        return self.df.chat(question)
