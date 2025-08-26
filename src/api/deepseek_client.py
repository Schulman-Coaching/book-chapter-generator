import requests
import json
import time
from typing import Dict, Optional
from config import settings

class DeepSeekClient:
    """Client for interacting with DeepSeek API."""
    
    def __init__(self):
        self.api_key = settings.DEEPSEEK_API_KEY
        self.api_url = settings.DEEPSEEK_API_URL
        self.max_retries = settings.MAX_RETRIES
        self.timeout = settings.TIMEOUT
        
        if not self.api_key:
            raise ValueError("DeepSeek API key not found. Please set DEEPSEEK_API_KEY in .env file.")
    
    def generate_chapter_content(self, chapter_title: str, chapter_content: str) -> str:
        """Generate chapter content using DeepSeek API."""
        prompt = settings.CHAPTER_PROMPT_TEMPLATE.format(
            chapter_title=chapter_title,
            chapter_content=chapter_content
        )
        
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 4000
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        for attempt in range(self.max_retries):
            try:
                response = requests.post(
                    self.api_url,
                    headers=headers,
                    json=payload,
                    timeout=self.timeout
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return result['choices'][0]['message']['content']
                else:
                    error_msg = f"API request failed with status {response.status_code}: {response.text}"
                    if attempt == self.max_retries - 1:
                        raise Exception(error_msg)
                    time.sleep(2 ** attempt)  # Exponential backoff
                    
            except requests.exceptions.RequestException as e:
                if attempt == self.max_retries - 1:
                    raise Exception(f"API request failed after {self.max_retries} attempts: {e}")
                time.sleep(2 ** attempt)  # Exponential backoff
        
        raise Exception("Failed to generate chapter content after multiple attempts")