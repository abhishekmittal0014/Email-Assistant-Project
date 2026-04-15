import json
import os
import time
from groq import Groq
from dotenv import load_dotenv  # 1. Add this import

# 2. Add this line to load your .env file
load_dotenv()


client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def calculate_fact_recall(ai_email, key_facts):
    """Metric 1: Fact Recall - Percentage of key facts present in AI response."""
    facts = [f.strip().lower() for f in key_facts.split(",")]
    found = sum(1 for f in facts if f in ai_email.lower())
    return round(found / len(facts), 2)

def calculate_conciseness(ai_email):
    """Metric 2: Conciseness - High score for keeping emails under 120 words."""
    word_count = len(ai_email.split())
    return 1.0 if word_count < 120 else 0.4

def get_tone_score(ai_email, target_tone):
    """Metric 3: Tone Alignment - Using LLM-as-a-Judge to score 1-5."""
    judge_prompt = (
        f"Role: Expert Editor. Task: Score this email for a '{target_tone}' tone. "
        f"Criteria: 1=Wrong Tone, 5=Perfect Alignment. Return ONLY the number.\n"
        f"Email: {ai_email}"
    )
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": judge_prompt}]
        )
        return int(response.choices[0].message.content.strip())
    except:
        return 3

def run_evaluation(model_name):
    print(f"--- Starting Evaluation for {model_name} ---")
    with open("data/scenarios.json", "r") as f:
        scenarios = json.load(f)
    
    results = []
    for s in scenarios:
       
        prompt = f"Write an email with Intent: {s['intent']}, Facts: {s['key_facts']}, Tone: {s['tone']}"
        ai_resp = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}]
        )
        ai_email = ai_resp.choices[0].message.content

       
        scores = {
            "scenario_id": s['id'],
            "fact_recall": calculate_fact_recall(ai_email, s['key_facts']),
            "conciseness": calculate_conciseness(ai_email),
            "tone_alignment": get_tone_score(ai_email, s['tone'])
        }
        results.append(scores)
        time.sleep(1)
    
    return results


results_70b = run_evaluation("llama-3.3-70b-versatile") 
results_8b = run_evaluation("llama-3.1-8b-instant")

final_summary = {
    "llama_70b_results": results_70b,
    "llama_8b_results": results_8b
}

with open("data/results.json", "w") as f:
    json.dump(final_summary, f, indent=4)

print("SUCCESS: Evaluation complete. Open 'data/results.json' to see model comparison.")