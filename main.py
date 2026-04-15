import os
import json
import pandas as pd
from dotenv import load_dotenv
from app.generator import EmailAssistant
from app.evaluator import EmailEvaluator


load_dotenv()

def main():
    
    if not os.getenv("GROQ_API_KEY"):
        print("Error: Please set GROQ_API_KEY in your .env file.")
        return

    
    assistant = EmailAssistant(model_name="llama-3.1-8b-instant")
    evaluator = EmailEvaluator()
    
    
    scenario_path = os.path.join('data', 'scenarios.json')
    if not os.path.exists(scenario_path):
        print(f"Error: Could not find {scenario_path}")
        return

    with open(scenario_path, 'r') as f:
        scenarios = json.load(f)

    results = []
    print(f"--- Starting Evaluation of {len(scenarios)} Scenarios ---")

    
    for item in scenarios:
        print(f"Processing Scenario {item['id']}: {item['intent']}...")
        

        generated_email = assistant.generate_email(
            intent=item['intent'], 
            facts=item['facts'], 
            tone=item['tone']
        )
        
        
        f_score = evaluator.evaluate_fact_recall(generated_email, item['facts'])
        t_score = evaluator.evaluate_tone_alignment(generated_email, item['tone'])
        c_score = evaluator.evaluate_conciseness(generated_email)
        
        
        results.append({
            "id": item['id'],
            "intent": item['intent'],
            "metrics": {
                "fact_recall": f_score,
                "tone_alignment": t_score,
                "conciseness": c_score
            },
            "response": generated_email
        })

    
    output_json_path = os.path.join('data', 'results.json')
    with open(output_json_path, 'w') as f:
        json.dump(results, f, indent=4)

    
    df_flat = pd.json_normalize(results)
    
    print("\n" + "="*30)
    print("      SUMMARY STATISTICS")
    print("="*30)
    
   
    metric_cols = ['metrics.fact_recall', 'metrics.tone_alignment', 'metrics.conciseness']
    averages = df_flat[metric_cols].mean()
    
    
    averages.index = ['Fact Recall', 'Tone Alignment', 'Conciseness']
    print(averages)
    
    print("="*30)
    print(f"Success! Full results saved to: {output_json_path}")

if __name__ == "__main__":
    main()