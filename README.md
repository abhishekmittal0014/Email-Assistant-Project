**AI Email Generation & Evaluation Pipeline**

**Overview**
This repository contains a specialized pipeline designed to generate context-aware business emails using LLMs. Unlike standard text generators, this system prioritizes Tone Alignment and Fact Recall through a structured "Intent-Fact-Tone" input framework.

I built this project to demonstrate how an automated evaluation system (LLM-as-a-Judge) can be used to benchmark model performance across different business scenarios.

Technical Architecture
Engine: Python 3.10+

Inference: Groq Cloud API (Llama-3.1-70b & 8b)

Orchestration: Custom Python logic (Minimalist, zero-bloat approach)

Evaluation: Automated scoring via 3 custom metrics.

Prompt Engineering Strategy
I implemented a Few-Shot Prompting strategy within the system message.

The Problem: Zero-shot prompts often lead to "hallucinations" where the AI adds facts not present in the input.

The Solution: By providing the model with 3-4 diverse examples of (Intent + Facts + Tone → Email), the output remains grounded and adheres strictly to the requested professional persona.

Custom Evaluation Metrics
To objectively measure quality, I defined and implemented three key metrics in app/evaluator.py:

Fact Recall Score: An automated keyword-matching algorithm that checks if the AI-generated email included 100% of the "Key Facts" provided in the prompt.

Tone Alignment (LLM-Judge): A secondary Llama-3-8b instance acts as a "Senior Editor" to score the output (1-5) based on how well it matches the target tone (e.g., Formal, Urgent, Empathetic).

Conciseness Metric: A length-sensitive penalty that rewards brevity, ensuring emails are under 120 words for maximum readability.

Comparative Analysis
I ran the 10-scenario test suite across two different architectures to find the best balance of speed and quality:

Llama-3.1-70b: Excellent at complex tones (Elegant, Persuasive).

Llama-3.1-8b: Significantly faster but occasionally struggled with "Fact Recall" on highly technical prompts.

Detailed raw data can be found in data/results.json.

Setup & Execution
Clone & Environment:

git clone https://github.com/abhishekmittal0014/Email-Assistant-Project
cd Email-Assistant-Project
python -m venv venv
source venv/bin/activate  # Or venv\Scripts\activate on Windows
Dependencies:

pip install -r requirements.txt
Run Evaluation:
Ensure your GROQ_API_KEY is set in your environment variables, then run:

python app/evaluator.py