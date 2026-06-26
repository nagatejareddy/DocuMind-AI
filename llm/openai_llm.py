from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from llm.config import (
    MODEL_NAME,
    TEMPERATURE
)

load_dotenv()


class OpenAILLM:

    def __init__(self):

        self.llm = ChatOpenAI(

            model=MODEL_NAME,

            temperature=TEMPERATURE

        )

    def get_llm(self):

        return self.llm