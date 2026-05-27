import subprocess
import json
import urllib.request
import urllib.error

# Get gcloud access token
try:
    token = subprocess.check_output("gcloud auth print-access-token", shell=True).decode().strip()
    print("Successfully retrieved gcloud access token.")
except Exception as e:
    print("Failed to get gcloud token:", e)
    token = None

if token:
    url = "https://us-central1-aiplatform.googleapis.com/v1/projects/ai-agents-adk-497505/locations/us-central1/publishers/google/models/gemini-2.5-flash:generateContent"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = {
        "contents": [{
            "role": "user",
            "parts": [{
                "text": "Hello"
            }]
        }]
    }
    
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode(),
        headers=headers,
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            res_data = json.loads(response.read().decode())
            print("Vertex AI REST Success!")
            print(json.dumps(res_data, indent=2))
    except urllib.error.HTTPError as e:
        print("Vertex AI REST HTTP Error:", e.code, e.reason)
        print(e.read().decode())
    except Exception as e:
        print("Vertex AI REST Other Error:", e)
