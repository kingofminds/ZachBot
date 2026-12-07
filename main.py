import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")



def main():
    # Model source
    client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
    )

    #User prompt
    parser = argparse.ArgumentParser(description="ZachBot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [
                {
                    "role": "user",
                    "content": args.user_prompt
                }
    ]
    # Model response
    response = client.chat.completions.create(
        model = "openrouter/free",
        messages = messages
        ,
    )
    
    # Token Metadata and response
    if (response.usage != None):
        if (args.verbose):
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens} \nResponse tokens: {response.usage.completion_tokens}")
        print(f"Response:\n {response.choices[0].message.content}")
        
    else:
        raise RuntimeError("Failed API Request")


    


if __name__ == "__main__":
    main()
