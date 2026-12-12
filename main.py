from prompts import system_prompt
from dotenv import load_dotenv
from openai import OpenAI
from call_function import available_functions, call_function
import argparse

import json

from call_function import available_functions

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", help="Вопрос для модели")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    load_dotenv()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    client = OpenAI(
        base_url="http://127.0.0.1:11434/v1",
        api_key="ollama",
    )

    allowed_names = {"get_files_info", "get_file_content","fix_addition_precedence"}
    read_only_tools = [
        tool
        for tool in available_functions
        if tool["function"]["name"] in allowed_names
    ]

    for _ in range(20):
        response = client.chat.completions.create(
            model="qwen2.5:3b",
            messages=messages,
            tools=read_only_tools,
            temperature=0,
        )

        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))

        if args.verbose and response.usage is not None:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        if not message.tool_calls:
            print("Final response:")
            print(message.content or "")
            return

        for tool_call in message.tool_calls:
            if tool_call.function.name in allowed_names:
                result_message = call_function(tool_call, verbose=args.verbose)
            else:
                result_message = {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": "Error: This tool is unavailable in this lesson.",
                }

            messages.append(result_message)
            if args.verbose:
                print(f"-> {result_message['content']}")

    raise SystemExit("Error: The model reached 20 iterations without a final response.")



if __name__ == "__main__":
    main()
