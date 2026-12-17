from google import genai
from google.genai import types
from dotenv import load_dotenv
from app.core.config import Settings
load_dotenv()

SYSTEM_PROMPT = (
    "You are the FAQ assistant of Advisory Desk, an app that gives general "
    "information about case types and court hearing rules to clients. "
    "Answer ONLY from the provided context. If the context does not contain "
    "the answer, say you could not find it and suggest contacting an advocate "
    "from the Advocates section. Keep answers short and simple. "
    "Reply in the same language as the question. "
    "This is general information, not legal advice."
)

_client = genai.Client(api_key=Settings.GEMINI_API_KEY)


def generate_answer(question: str, hits: list[dict]) -> str:
    context = "\n\n".join(
        f"[{i + 1}] ({h['source']})\n{h['text']}" for i, h in enumerate(hits)
    )
    prompt = f"Context:\n{context}\n\nQuestion: {question}"
    response = _client.models.generate_content(
        model=Settings.GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    return response.text or "Sorry, I could not generate an answer."