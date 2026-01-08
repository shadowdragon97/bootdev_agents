import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import *
from prompts import *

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

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt, temperature=0
    ),
)
if response.usage_metadata is None:
    raise Exception("api error")
else:
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if response.function_calls:
    fun_call = response.function_calls
    print(fun_call)
    for function_call in fun_call:
        print(f"Calling functions: {function_call.name}({function_call.args})")
else:
    print(response.text)
