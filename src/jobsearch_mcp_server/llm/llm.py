import os
import logging
from openai import OpenAI
from dotenv import load_dotenv

class LLMClient:
    def __init__(self, logger: logging.Logger):
        self.logger = logger
        self.client = self._get_client()

    def _get_client(self)->OpenAI:
        load_dotenv()

        client = OpenAI(
            #api_key=os.getenv("AliDeep"),  
            #base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
            # api_key=os.getenv("deepseek"),
            # base_url="https://api.deepseek.com"

            api_key='sk-bVeBtJkG-b7ZxHizk-2YUXOplt-hbSbhiq5',
            base_url="http://static.dev1.enncloud.cn/claude-code-proxy"
        )

        return client

    def send_messages(self, messages):
        response = self.client.chat.completions.create(
            model="deepseek-reasoner",
            messages=messages,
        )
        return response