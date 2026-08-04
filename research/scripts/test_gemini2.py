from gemini_client import generate_response

response = generate_response(
    "Reply with exactly one word: SUCCESS"
)

print(response)