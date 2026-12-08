import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "user", "content": args.user_prompt}
    ]
    
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("API key was not found")

    client = OpenAI(
        # base_url = "https://openrouter.ai/api/v1",
        base_url = "http://10.211.55.2:1976/v1", # apple fm
        api_key = api_key,
        #timeout=120
    )

    response = client.chat.completions.create(
        # model = "openrouter/free",
        model = "system", # apple fm
        messages = messages,
        stream=False
    )
    if (args.verbose):
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    print(f"Response: {response.choices[0].message.content}")

if __name__ == "__main__":
    main()
