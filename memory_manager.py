import json
import os
from langchain.memory import ConversationBufferMemory
from langchain_core.prompts import ChatPromptTemplate

MEMORY_PATH = "chat_memory.json"

def store_conversation(conversations):
    with open(MEMORY_PATH, "w", encoding="utf-8") as f:
        json.dump(conversations, f, ensure_ascii=False, indent=2)

def load_conversations():
    if os.path.exists(MEMORY_PATH):
        with open(MEMORY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def get_memory(user_id: str):
    return ConversationBufferMemory(
        return_messages=True,
        memory_key="chat_history",
        input_key="input",
        output_key="output"
    )
