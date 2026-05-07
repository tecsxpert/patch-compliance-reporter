import os
import json
import logging
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GroqService:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            logger.warning("GROQ_API_KEY not found in environment variables")
        self.client = Groq(api_key=self.api_key) if self.api_key else None
        self.model = "llama-3.3-70b-versatile"

    def _read_prompt(self, prompt_name):
        try:
            # Get the path to the prompt file
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            prompt_path = os.path.join(base_dir, "prompts", f"{prompt_name}.txt")
            with open(prompt_path, "r") as f:
                return f.read()
        except Exception as e:
            logger.error(f"Error reading prompt {prompt_name}: {e}")
            return None

    def analyze(self, issue):
        if not self.client:
            return {"error": "Groq API key not configured"}

        prompt_template = self._read_prompt("describe")
        if not prompt_template:
            return {"error": "Prompt template not found"}

        # Replace placeholder if it exists, otherwise append
        if "{issue}" in prompt_template:
            prompt = prompt_template.format(issue=issue)
        else:
            prompt = f"{prompt_template}\nIssue: {issue}"

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=self.model,
                response_format={"type": "json_object"},
            )
            
            response_content = chat_completion.choices[0].message.content
            result = json.loads(response_content)
            
            # Ensure generated_at is present
            if "generated_at" not in result:
                result["generated_at"] = datetime.utcnow().isoformat() + "Z"
                
            return result
        except Exception as e:
            logger.error(f"Error calling Groq API: {e}")
            return {"error": str(e)}

    def analyze_patch(self, data):
        if not self.client:
            return {"error": "Groq API key not configured"}

        # Similar to analyze but using the analyze.txt prompt for richer data
        prompt_template = self._read_prompt("analyze")
        if not prompt_template:
            # Fallback to describe if analyze isn't found yet
            prompt_template = self._read_prompt("describe")
        
        issue_text = json.dumps(data)
        
        if "{issue}" in prompt_template:
            prompt = prompt_template.format(issue=issue_text)
        else:
            prompt = f"{prompt_template}\nPatch Data: {issue_text}"

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=self.model,
                response_format={"type": "json_object"},
            )
            
            response_content = chat_completion.choices[0].message.content
            return json.loads(response_content)
        except Exception as e:
            logger.error(f"Error calling Groq API (analyze_patch): {e}")
            return {"error": str(e)}

groq_service = GroqService()
