import os
from google import genai

try:
    print("Trying default genai Client...")
    client = genai.Client()
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents='Hello'
    )
    print("Success with default Client!", response.text)
except Exception as e:
    print("Failed default Client:", e)

try:
    print("Trying Vertex AI Client with project 'ai-agents-adk-497505'...")
    client = genai.Client(vertexai=True, project="ai-agents-adk-497505", location="us-central1")
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents='Hello'
    )
    print("Success with Vertex AI Client!", response.text)
except Exception as e:
    print("Failed Vertex AI Client:", e)
