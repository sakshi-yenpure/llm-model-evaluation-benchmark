import google.generativeai as genai

# Configure your API key
genai.configure(api_key="your_api_key_here")
model = genai.GenerativeModel("gemini-1.5-flash")

# Our "Gold Standard" test set (Question and Expected Answer)
test_cases = [
    {"q": "What is 15 + 27?", "a": "42"},
    {"q": "Who wrote the play 'Hamlet'?", "a": "William Shakespeare"},
    {"q": "Is 7 a prime number? Answer with Yes or No.", "a": "Yes"}
]

def evaluate_model():
    correct_count = 0
    for test in test_cases:
        print(f"Testing: {test['q']}")
        response = model.generate_content(test['q'])
        actual_answer = response.text.strip()
        
        # Basic check (in real RAG, you'd use LLM-as-a-judge or semantic similarity)
        if test['a'].lower() in actual_answer.lower():
            print("✅ Correct!")
            correct_count += 1
        else:
            print(f"❌ Incorrect. Expected {test['a']}, got {actual_answer}")
            
    accuracy = (correct_count / len(test_cases)) * 100
    print(f"\n--- Final Accuracy: {accuracy}% ---")

evaluate_model()