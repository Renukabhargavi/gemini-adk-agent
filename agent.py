import os
import logging
from google import genai
from google.genai import types

logger = logging.getLogger("agent-server")

class GeminiAgent:
    """
    A production-ready Gemini agent class leveraging Google Vertex AI.
    Handles authentication via Application Default Credentials (ADC) and communication with Vertex AI.
    """
    def __init__(self, model_name: str = None):
        # 1. Resolve model name: environment variable, passed parameter, or default latest available.
        # Defaulting to 'gemini-2.5-flash' which is verified active and supported.
        self.model_name = (
            model_name or 
            os.environ.get("GEMINI_MODEL") or 
            "gemini-2.5-flash"
        )
        
        # 2. Retrieve project ID and location/region
        project_id = os.environ.get("PROJECT_ID")
        location = os.environ.get("LOCATION", "us-central1")
        
        # Handle placeholder value gracefully by letting google-genai auto-detect active project
        if not project_id or project_id.strip() == "YOUR_PROJECT_ID":
            project_id = None
            
        logger.info(
            f"Initializing Vertex AI GenAI client with project_id={project_id}, "
            f"location={location}, model={self.model_name}"
        )
        
        try:
            # 3. Instantiate official google-genai Client with vertexai=True
            self.client = genai.Client(
                vertexai=True,
                project=project_id,
                location=location
            )
        except Exception as e:
            logger.critical(f"Failed to initialize Google GenAI Client: {str(e)}")
            raise RuntimeError(f"Failed to initialize GenAI Client: {str(e)}") from e

    def generate_response(self, message: str) -> str:
        """
        Processes a user message and returns a response from Gemini over Vertex AI.
        """
        system_instruction = (
            "You are a helpful, production-ready AI text summarizer. "
            "Your task is to summarize the user's input clearly, "
            "concisely, and professionally. Maintain a structured and direct tone."
        )

        try:
            if not self.client:
                raise RuntimeError("GenAI client is not initialized.")

            # Call Gemini using the official google-genai SDK with Vertex AI backend
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=message,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.2, # Low temperature for more focused/factual answers
                )
            )
            
            if not response.text:
                raise ValueError("Received empty response from Gemini on Vertex AI.")
                
            return response.text
            
        except Exception as e:
            logger.error(f"Vertex AI Gemini API call failed: {str(e)}", exc_info=True)
            raise RuntimeError(f"Vertex AI Gemini API call failed: {str(e)}") from e
