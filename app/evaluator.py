import os
import re
from groq import Groq

class EmailEvaluator:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def _get_llm_score(self, prompt):
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.3-70b-versatile", 
                temperature=0
            )
            text = response.choices[0].message.content
            
            match = re.search(r"([0-9]*\.?[0-9]+)", text)
            if match:
                return float(match.group(1))
            return 0.0
        except Exception as e:
            print(f"Error in evaluation: {e}")
            return 0.0

    def evaluate_fact_recall(self, generated, facts):
        """Metric 1: Fact Recall (0.0 - 1.0)"""
        prompt = f"""
        Assess if the following email contains all provided facts.
        Facts: {facts}
        Email: {generated}
        Return ONLY a number between 0 and 1 representing the percentage of facts present.
        """
        return self._get_llm_score(prompt)

    def evaluate_tone_alignment(self, generated, target_tone):
        """Metric 2: Tone Alignment (1 - 5)"""
        prompt = f"""
        Rate how well this email matches the target tone of '{target_tone}' on a scale of 1 to 5.
        Email: {generated}
        Return ONLY the number.
        """
        return self._get_llm_score(prompt)

    def evaluate_conciseness(self, generated):
        """Metric 3: Professional Conciseness (1 - 5)"""
        prompt = f"""
        Rate the professional conciseness of this email (avoiding fluff while being clear) from 1 to 5.
        Email: {generated}
        Return ONLY the number.
        """
        return self._get_llm_score(prompt)
