# Gemini ADK AI Agent Service

A production-ready, clean, and containerized AI Agent backend using **FastAPI** and the modern **Google GenAI SDK** (`google-genai`). This service is configured to run out-of-the-box locally and is optimized for deployment to **Google Cloud Run**.

---

## 🌐 Live Service & Links

- **Live Deployment**: [https://gemini-adk-agent-607916740576.us-central1.run.app/](https://gemini-adk-agent-607916740576.us-central1.run.app/)
- **API Docs (Interactive Swagger UI)**: [https://gemini-adk-agent-607916740576.us-central1.run.app/docs](https://gemini-adk-agent-607916740576.us-central1.run.app/docs)

---

## 🛠️ Tech Stack

- **Python** (v3.10+)
- **FastAPI** (Asynchronous API framework)
- **Google Gemini** (Gemini 2.5 Flash via Google GenAI SDK)
- **Docker** (Multi-stage containerization)
- **Google Cloud Run** (Fully-managed serverless deployment)

---

## Folder Structure

```text
gemini-adk-agent/
├── .env.example       # Template for local environment variables
├── .gitignore         # Excludes python artifacts and environment secrets
├── Dockerfile         # Optimized multi-stage Dockerfile for Cloud Run
├── README.md          # Project instructions and API guide (this file)
├── agent.py           # Class-based ADK Agent encapsulating Gemini operations
├── main.py            # FastAPI server with schemas, logging, and endpoints
└── requirements.txt   # Declared Python dependencies
```

---

## Features & Best Practices

- **ADK Agent Architecture**: Encapsulates prompt engineering, system instructions, and temperature tuning in a clean, reusable `Agent` class in `agent.py`.
- **FastAPI Core**: Standardized endpoints with auto-generated Swagger UI (`/docs`).
- **Production Validation**: Request/Response bodies are validated at runtime using strict Pydantic schemas.
- **Cloud Run Compliance**: Respects the dynamic `PORT` environment variable injected by Cloud Run, has an active `/healthz` endpoint for container health probes, and writes logs directly to standard output.
- **Robust Error Handling**: Uses centralized logger and returns clean, sanitized HTTP status codes without leaking internal stack traces.

---

## Local Setup & Development

### 1. Prerequisites
- Python 3.10 or higher installed.
- A **Gemini API Key** from [Google AI Studio](https://aistudio.google.com/).

### 2. Install Dependencies
Clone this repository or navigate to its directory, then create a virtual environment and install the required modules:

```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On macOS / Linux:
source .venv/bin/activate

# Install the packages
pip install -r requirements.txt
```

### 3. Configure Secrets
Copy the sample environment file to create your own configuration:

```bash
cp .env.example .env
```

Open `.env` and fill in your Gemini API key:
```env
GEMINI_API_KEY=AIzaSy...yourKeyHere...
PORT=8080
```

### 4. Run the API Server
Start the local development server with auto-reload:

```bash
python main.py
```

Or run via Uvicorn directly:
```bash
uvicorn main:app --host 0.0.0.0 --port 8080 --reload
```

---

## API Documentation

Once the server is running, visit **[http://localhost:8080/docs](http://localhost:8080/docs)** to access the interactive Swagger UI.

### Endpoints

#### 1. Liveness & Health Check
Used by Cloud Run to monitor container health.

- **URL**: `/healthz`
- **Method**: `GET`
- **Response**:
  ```json
  {
    "status": "healthy",
    "model": "gemini-1.5-flash"
  }
  ```

#### 2. Query Agent
Main API endpoint to interact with the Gemini AI Agent.

- **URL**: `/agent`
- **Method**: `POST`
- **Headers**: `Content-Type: application/json`
- **Request Body**:
  ```json
  {
    "message": "Summarize the difference between synchronous and asynchronous operations in one short sentence."
  }
  ```
- **Response**:
  ```json
  {
    "response": "Synchronous operations run sequentially, blocking further execution until complete, whereas asynchronous operations run independently, allowing other tasks to execute in parallel."
  }
  ```

### Quick CLI Testing

You can query the server locally using `curl`:

```bash
curl -X POST http://localhost:8080/agent \
  -H "Content-Type: application/json" \
  -d '{"message": "Please summarize what is photosynthesis in one sentence."}'
```

---

## Deployment to Google Cloud Run

Google Cloud Run allows you to deploy containerized microservices in seconds. 

### Method 1: Source-Based Deploy (Simplest)
Ensure you have the [Google Cloud SDK](https://cloud.google.com/sdk) installed and configured on your machine, then run the following command directly in the root directory:

```bash
gcloud run deploy gemini-adk-agent \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars="GEMINI_API_KEY=YOUR_GEMINI_API_KEY"
```

Google Cloud will automatically:
1. Build the container image securely using Cloud Build (referencing our `Dockerfile`).
2. Store the image in the Artifact Registry.
3. Deploy it to a Cloud Run service as an active HTTPS endpoint.

### Method 2: Manual Container Build
If you prefer building and pushing your container manually:

```bash
# Define your variables
PROJECT_ID="your-gcp-project-id"
IMAGE_NAME="gemini-adk-agent"

# Build the docker container locally
docker build -t gcr.io/$PROJECT_ID/$IMAGE_NAME:latest .

# Push the docker container to Google Container Registry
docker push gcr.io/$PROJECT_ID/$IMAGE_NAME:latest

# Deploy container to Cloud Run
gcloud run deploy $IMAGE_NAME \
  --image gcr.io/$PROJECT_ID/$IMAGE_NAME:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars="GEMINI_API_KEY=YOUR_GEMINI_API_KEY"
```
