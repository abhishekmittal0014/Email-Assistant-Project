import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class EmailAssistant:
    def __init__(self, model_name="llama-3.1-8b-instant"):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.model = model_name

    def generate_email(self, intent, facts, tone):
        
        prompt = f"""
        Role: You are an expert Executive Assistant specializing in professional communication.
        
        Task: Write an email based on the following constraints:
        - Intent: {intent}
        - Key Facts: {', '.join(facts)}
        - Tone: {tone}
        
        Reasoning Process:
        1. Contextualize the intent to write a clear, relevant subject line.
        2. Ensure every fact provided is integrated into the body logically.
        3. Match the linguistic style to the requested '{tone}' tone exactly.
        
        Output:
        Subject: [Subject]
        ---
        [Email Body]
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"
