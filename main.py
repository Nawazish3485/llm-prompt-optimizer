
import requests

# 🔁 Ollama call
def query_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]


# 🧠 LLM Judge
def evaluate_output(input_text, output_text):
    eval_prompt = f"""
    You are an evaluator.

    Input:
    {input_text}

    Output:
    {output_text}

    Give a score from 1 to 10 based on:
    - relevance
    - correctness
    - clarity

    Only return a number.
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": eval_prompt,
            "stream": False
        }
    )

    result = response.json()["response"]

    try:
        score = int(result.strip().split()[0])
    except:
        score = 0

    return score


# 📥 USER INPUT
task = input("Enter task (summarize / explain / classify): ").lower()
user_input = input("Enter your text: ")


# 🧠 Dynamic prompts
if task == "summarize":
    prompts = [
        "Summarize in one line:\n\n{input}",
        "Provide a concise summary:\n\n{input}",
        "Summarize in exactly 10 words:\n\n{input}"
    ]

elif task == "explain":
    prompts = [
        "Explain clearly:\n\n{input}",
        "Explain like a teacher:\n\n{input}",
        "Explain in simple terms:\n\n{input}"
    ]

elif task == "classify":
    prompts = [
        "Classify the sentiment (positive/negative):\n\n{input}",
        "What is the sentiment of this text?\n\n{input}",
        "Label the sentiment:\n\n{input}"
    ]

else:
    print("❌ Invalid task")
    exit()


results = []

print("\n--- Generated Outputs ---")

# 🔁 Generate outputs
for i, prompt in enumerate(prompts):
    full_prompt = prompt.format(input=user_input)
    
    output = query_ollama(full_prompt)

    print(f"\nPrompt {i+1}:")
    print(output)

    results.append({
        "prompt_id": i + 1,
        "output": output
    })


# 📊 Evaluation
print("\n--- Evaluation Results ---")

best_score = -1
best_prompt = None
best_output = None

for r in results:
    score = evaluate_output(user_input, r["output"])

    print(f"Prompt {r['prompt_id']} Score: {score}")

    if score > best_score:
        best_score = score
        best_prompt = r["prompt_id"]
        best_output = r["output"]


# 🏆 Final Best Output
print(f"\n🏆 Best Prompt: Prompt {best_prompt} with score {best_score}")
print(f"\nBest Output:\n{best_output}")


# 🔄 OPTIONAL PIPELINE (Explain → Summarize)
if task == "explain":
    choice = input("\nDo you want to summarize the best output? (yes/no): ").lower()

    if choice == "yes":
        print("\n--- Summarizing Best Output ---")

        summarize_prompts = [
            "Summarize in one line:\n\n{input}",
            "Provide a concise summary:\n\n{input}",
            "Summarize in exactly 10 words:\n\n{input}"
        ]

        best_sum_score = -1
        best_sum_output = None

        for i, prompt in enumerate(summarize_prompts):
            full_prompt = prompt.format(input=best_output)
            output = query_ollama(full_prompt)

            score = evaluate_output(best_output, output)

            print(f"\nSummary Prompt {i+1}: {output}")
            print(f"Score: {score}")

            if score > best_sum_score:
                best_sum_score = score
                best_sum_output = output

=======
import requests

# 🔁 Ollama call
def query_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]


# 🧠 LLM Judge
def evaluate_output(input_text, output_text):
    eval_prompt = f"""
    You are an evaluator.

    Input:
    {input_text}

    Output:
    {output_text}

    Give a score from 1 to 10 based on:
    - relevance
    - correctness
    - clarity

    Only return a number.
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": eval_prompt,
            "stream": False
        }
    )

    result = response.json()["response"]

    try:
        score = int(result.strip().split()[0])
    except:
        score = 0

    return score


# 📥 USER INPUT
task = input("Enter task (summarize / explain / classify): ").lower()
user_input = input("Enter your text: ")


# 🧠 Dynamic prompts
if task == "summarize":
    prompts = [
        "Summarize in one line:\n\n{input}",
        "Provide a concise summary:\n\n{input}",
        "Summarize in exactly 10 words:\n\n{input}"
    ]

elif task == "explain":
    prompts = [
        "Explain clearly:\n\n{input}",
        "Explain like a teacher:\n\n{input}",
        "Explain in simple terms:\n\n{input}"
    ]

elif task == "classify":
    prompts = [
        "Classify the sentiment (positive/negative):\n\n{input}",
        "What is the sentiment of this text?\n\n{input}",
        "Label the sentiment:\n\n{input}"
    ]

else:
    print("❌ Invalid task")
    exit()


results = []

print("\n--- Generated Outputs ---")

# 🔁 Generate outputs
for i, prompt in enumerate(prompts):
    full_prompt = prompt.format(input=user_input)
    
    output = query_ollama(full_prompt)

    print(f"\nPrompt {i+1}:")
    print(output)

    results.append({
        "prompt_id": i + 1,
        "output": output
    })


# 📊 Evaluation
print("\n--- Evaluation Results ---")

best_score = -1
best_prompt = None
best_output = None

for r in results:
    score = evaluate_output(user_input, r["output"])

    print(f"Prompt {r['prompt_id']} Score: {score}")

    if score > best_score:
        best_score = score
        best_prompt = r["prompt_id"]
        best_output = r["output"]


# 🏆 Final Best Output
print(f"\n🏆 Best Prompt: Prompt {best_prompt} with score {best_score}")
print(f"\nBest Output:\n{best_output}")


# 🔄 OPTIONAL PIPELINE (Explain → Summarize)
if task == "explain":
    choice = input("\nDo you want to summarize the best output? (yes/no): ").lower()

    if choice == "yes":
        print("\n--- Summarizing Best Output ---")

        summarize_prompts = [
            "Summarize in one line:\n\n{input}",
            "Provide a concise summary:\n\n{input}",
            "Summarize in exactly 10 words:\n\n{input}"
        ]

        best_sum_score = -1
        best_sum_output = None

        for i, prompt in enumerate(summarize_prompts):
            full_prompt = prompt.format(input=best_output)
            output = query_ollama(full_prompt)

            score = evaluate_output(best_output, output)

            print(f"\nSummary Prompt {i+1}: {output}")
            print(f"Score: {score}")

            if score > best_sum_score:
                best_sum_score = score
                best_sum_output = output

        print(f"\n🏆 Best Summary:\n{best_sum_output}")