import requests
from core.logger import setup_logger

logger = setup_logger()

class AIDebugger:
    """Interfaces with a local Ollama instance for AI-powered debugging."""
    
    BASE_URL = "http://localhost:11434/api/generate"
    # Using the state-of-the-art coding model for M-series Macs!
    MODEL_NAME = "qwen2.5-coder:7b" 
    
    @staticmethod
    def analyze_error(error_message: str) -> str:
        """
        Sends the Python error to the AI and returns an explanation.
        """
        logger.info("Initializing AI Debugging analysis...")
        
        # PROMPT ENGINEERING BASICS
        # A good prompt gives the AI a persona, context, and a required output format.
        system_prompt = (
            "You are an elite Senior Python Backend Engineer mentoring a junior developer. "
            "The developer has encountered the following error. "
            "1. Identify the exact missing syntax (e.g., missing 'self' parameter in class methods, typos). "
            "2. Explain the accurate root cause in 2 sentences. "
            "3. Suggest the exact 1-sentence fix. "
            "Do not output markdown code blocks if possible. "
            f"\n\nERROR LOG:\n{error_message}"
        )
        
        payload = {
            "model": AIDebugger.MODEL_NAME,
            "prompt": system_prompt,
            "stream": False # We want the full response at once to simplify parsing
        }
        
        try:
            # We use POST because we are sending a payload to the server.
            # Timeout is longer (30s) because LLMs take time to generate text.
            response = requests.post(AIDebugger.BASE_URL, json=payload, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                # Parse the JSON response just like we saw in Postman
                return data.get("response", "AI returned an empty response.")
            else:
                logger.error(f"Ollama API returned status: {response.status_code}")
                return "[!] AI Engine unavailable. Ensure you have the correct model pulled."
                
        except requests.exceptions.ConnectionError:
            logger.error("Failed to connect to local Ollama instance.", exc_info=True)
            return "[!] AI Engine offline. Please install and run Ollama (http://localhost:11434) with 'llama3'."
        except requests.exceptions.Timeout:
            logger.error("AI inference timed out.")
            return "[!] AI Engine timed out while thinking. Try a smaller error log."
        except Exception as e:
            logger.error(f"Unexpected AI Engine error: {str(e)}", exc_info=True)
            return "[!] An unexpected error occurred with the AI Engine."
