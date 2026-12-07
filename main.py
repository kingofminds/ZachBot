import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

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
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": args.user_prompt
        }
    ]
    
    for i in range(20):
        # Model response
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )
        # Token Metadata and response
        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls != None:
            for tool_call in message.tool_calls:
                function_args = json.loads(tool_call.function.arguments or "{}")
                result_message = call_function(tool_call)
                messages.append(result_message)    
        else:
            print(f" -> {message.content}")
            return
        if (response.usage != None):
            if (args.verbose):
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage.prompt_tokens} \nResponse tokens: {response.usage.completion_tokens}")
                print(f"-> {result_message['content']}")
        else:
            raise RuntimeError("Failed API Request")
    print("Prompt was unable to complete request after 20 iterations")
    exit(1)


    


if __name__ == "__main__":
    main()
