import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Gemini API config
API_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"
MODEL_NAME = "gemini-2.5-flash-lite"


# Get API key
def get_api_key():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables")
    return api_key


# Gemini chat function
def get_gemini_response(
    user_input,
    chat_history=None,
    system_prompt=None,
    temperature=0.7
):
    api_key = get_api_key()
    url = f"{API_BASE_URL}/{MODEL_NAME}:generateContent?key={api_key}"

    headers = {
        "Content-Type": "application/json"
    }

    contents = []

    # Include ONLY user messages from history (Gemini-safe)
    if chat_history:
        for message in chat_history:
            if message.get("role") == "user":
                text = message.get("content")
                if text:
                    contents.append({
                        "parts": [{"text": text}]
                    })

    # Add current user message
    if not user_input:
        raise ValueError("user_input cannot be empty")

    contents.append({
        "parts": [{"text": user_input}]
    })

    data = {
        "contents": contents,
        "generationConfig": {
            "temperature": float(temperature)
        }
    }

    # Optional system instruction (correct Gemini format)
    if system_prompt:
        data["systemInstruction"] = {
            "parts": [{"text": system_prompt}]
        }

    try:
        response = requests.post(url, headers=headers, json=data)

        # Print Gemini error details if request fails
        if response.status_code != 200:
            print("Gemini error response:")
            print(response.text)

        response.raise_for_status()
        response_json = response.json()

        # Extract text response
        candidate = response_json["candidates"][0]
        text = candidate["content"]["parts"][0]["text"]

        # Update chat history
        if chat_history is None:
            chat_history = []

        chat_history.append({"role": "user", "content": user_input})
        chat_history.append({"role": "assistant", "content": text})

        return text, chat_history

    except Exception as e:
        return f"An error occurred: {str(e)}", chat_history or []


# Optional role mapper (for UI frameworks like Streamlit)
def map_role(role):
    return "assistant" if role == "model" else role


# --------------------
# Quick test
# --------------------
if __name__ == "__main__":
    reply, history = get_gemini_response(
        "Say hello in one sentence.",
        system_prompt="You are a friendly assistant."
    )
    print(reply)
