import os
from ai.base import AIPlatform
from google import genai
from google.genai.types import GenerateContentConfig, Part
import asyncio

class Gemini(AIPlatform):
    def __init__(self, api_key: str, system_prompt: str = None):
        self.api_key = api_key
        self.system_prompt = system_prompt
        
        self.client = genai.Client(api_key=api_key)
    
        self.config = GenerateContentConfig(
            system_instruction=self.system_prompt,
            temperature=0.7,
            max_output_tokens=2048,
        )

    async def chat(self, prompt: str) -> str:
    
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash", 
                contents=[prompt],
                config=self.config
            )
            
            if response and hasattr(response, 'text') and response.text:
                return response.text.strip()
            return "Désolé, je n'ai pas pu générer de réponse."
            
        except Exception as e:
            print(f"Erreur Gemini API : {e}")
            return f"Erreur : {str(e)}"