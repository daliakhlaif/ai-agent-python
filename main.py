import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError

from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API key not found. Check your .env file.")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot agent")
    parser.add_argument("user_prompt", type=str)
    parser.add_argument("--verbose", action="store_true")

    args = parser.parse_args()

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)],
        )
    ]

    for _ in range(20): 

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )

        if getattr(response, "candidates", None):
            for candidate in response.candidates:
                messages.append(candidate.content)

        if getattr(response, "function_calls", None):

            function_results = []

            for function_call in response.function_calls:

                if args.verbose:
                    print(f"Calling function: {function_call.name}({function_call.args})")
                else:
                    print(f"Calling function: {function_call.name}")

                tool_result = call_function(function_call, verbose=args.verbose)

                fn_response = tool_result.parts[0].function_response
                if fn_response is None or fn_response.response is None:
                    raise RuntimeError("Invalid tool response")

                if args.verbose:
                    print(f"-> {fn_response.response}")

                function_results.append(tool_result.parts[0])

            messages.append(
                types.Content(
                    role="user",
                    parts=function_results
                )
            )

            continue

      
        if getattr(response, "text", None):
            print(response.text)
            return

    print("Agent failed to complete within iteration limit.")
    exit(1)


if __name__ == "__main__":
    main()