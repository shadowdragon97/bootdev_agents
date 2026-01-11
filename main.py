import argparse
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import *
from prompts import *


def response_getter():
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt, temperature=0
        ),
    )

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)
    if response.usage_metadata is None:
        # If using local mock or unexpected response structure
        pass
    else:
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    results = []

    if response.function_calls:
        for fun_call in response.function_calls:
            function_call_result = call_function(fun_call, args.verbose)

            if not function_call_result.parts:
                raise Exception("Function call returned no parts")

            part = function_call_result.parts[0]
            if part.function_response is None:
                raise Exception("Function call returned no function_response")

            if part.function_response.response is None:
                raise Exception("Function call returned no response content")

            results.append(part)

            if args.verbose:
                print(f"-> {part.function_response.response}")

        messages.append(types.Content(role="user", parts=results))
    else:
        print(response.text)
        exit(0)


print("Hello from llm-agent!")
load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("Couldn't find gemini api key")

client = genai.Client(api_key=api_key)

# args parser
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(20):
    response = response_getter()

print("Exceeded max number of iterations")
exit(1)

