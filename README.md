**Email Assistant & LLM Evaluation Pipeline**

This is a backend-focused project designed to automate professional email generation while maintaining a high bar for factual accuracy and tone consistency. Instead of a simple prompt, it uses a Generator-Evaluator architecture to ensure the output is audited before being considered "production-ready."

**Why this Architecture?**

Most AI wrappers fail because they don't have a feedback loop. I implemented a two-stage pipeline:

The Generator (Llama-3.1-8b): Fast and cost-effective. It uses a Chain-of-Thought (CoT) prompt to brainstorm the email structure before writing.

The Evaluator (Llama-3.3-70b): Acts as a "Senior Editor." It critiques the 8B model's output against the input facts to catch hallucinations.

**Project Structure**

1. app/generator.py: Handles the logic for CoT prompting and email drafting.

2. app/evaluator.py: Contains the scoring logic and regex parsing for the metrics.

3. data/scenarios.json: A test bench of 10 business cases with ground-truth references.

4. main.py: The orchestrator that runs the batch processing and exports results.

**Challenges & Fixes (Self-Correction)**

During development, I encountered a major issue where Groq decommissioned the Llama 3.1-70b model. This broke the evaluation logic (returning 400/404 errors). I refactored the system to use Llama-3.3-70b-versatile, which improved the reasoning quality of the scores.

This taught me the importance of keeping model IDs as configurable constants rather than hardcoding them, making the system easier to maintain as provider APIs evolve.

**How to Run**

1. Install dependencies:
2. pip install groq python-dotenv pandas

**Setup API Key:**

Create a .env file and add: GROQ_API_KEY=your_key_here

**Execute:**

python main.py

**Metrics Tracked**

1. Fact Recall (0.0 - 1.0): Does the email include every bullet point from the prompt?

2. Tone Alignment (1 - 5): Does the language match the "Intent" (e.g., Urgent, Polished, or Sincere)?

3. Conciseness (1 - 5): Is the output direct, or is it adding unnecessary filler?

**The final results are exported to data/results.json for review.**

Developed by **Abhishek Mittal**