from dotenv import load_dotenv
load_dotenv()

import os
import google.generativeai as genai
# Load key from environment
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise RuntimeError("GOOGLE_API_KEY missing from environment!")

genai.configure(api_key=api_key)



def create_chat_completion(messages, model="gemini-1.5-flash"):
    # messages[-1]['content'] is the user message
    session = genai.ChatSession(model=model)
    response = session.send_message(messages[-1]["content"])
    return response.text  # <- returns string


def embed_texts(texts, model="text-embedding-004"):
    embeddings = []
    for text in texts:
        result = genai.embed_content(
            model=model,
            content=text
        )
        embeddings.append(result["embedding"])
    return embeddings
