import os
from google import genai



name = "Timi"
age = 14
model_name = "gemini-2.5-flash" # The recommended model for fast, conversational tasks

system_prompt = "You are a friendly, encouraging, and creative assistant. Your goal is to write a warm and exciting birthday message tailored to a teenager."
user_prompt = f"Write a birthday message for {name}, who is turning {age} today."


def generate_birthday_message():
    """
    Generates and streams a birthday message using the Gemini API.
    """
    print(f"--- Generating Birthday Message for {name} ({age}) using {model_name} ---")
    print(f"\nAI Message:")
    
    # The SDK uses a simpler structure for contents and system instructions
    contents = [
        {"role": "user", "parts": [{"text": user_prompt}]}
    ]
    # Use the streaming method for a better user experience
    response_stream = client.models.generate_content_stream(
        model=model_name,
        contents=contents,
        config={
            "system_instruction": system_prompt
        }
    )

    # Print the streamed response chunks
    full_message = ""
    for chunk in response_stream:
        print(chunk.text, end="", flush=True)
        full_message += chunk.text

    print("\n" + "="*50)
    return full_message

if __name__ == "__main__":
    generate_birthday_message()