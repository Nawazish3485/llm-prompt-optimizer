# LLM Prompt Optimization System
A multi-task AI system that evaluates multiple prompts and selects the best output using LLM-as-a-judge.

## Features

- Supports multiple tasks: summarize, explain, classify
- Uses multiple prompts per task
- Evaluates outputs using LLM (LLM-as-a-judge)
- Selects best output automatically
- Optional pipeline: explain → summarize

## How it Works

1. User selects a task
2. System generates outputs using different prompts
3. Each output is evaluated by LLM
4. Best output is selected based on score

## Tech Stack

- Python
- Requests
- Ollama (Local LLM)

## How to Run

1. Install dependencies:
pip install requests

2. Run Ollama:
ollama run mistral

3. Run project:
python main.py

## Note

.env file is not included for security reasons.
