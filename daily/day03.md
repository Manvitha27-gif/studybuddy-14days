

# Day 03 – LLM Model Comparison

## Objective

Compare a large Groq model, a small Groq model, and a local Ollama model using the same three prompts.

## Models Tested

1. Large Groq: OpenAI GPT-OSS 120B
2. Small Groq: OpenAI GPT-OSS 20B
3. Local Ollama: Llama 3.2 1B

## Prompts

1. Explain AI, ML and Deep Learning with simple examples.
2. Write a Python program to find the largest number in a list and explain every line.
3. Explain how a student can use data science to solve a real-world problem.

## Comparison Table

| Prompt | Model | Time (seconds) | Quality (1-5) |
|---|---|---:|---:|
| Prompt 1 | Large Groq | PENDING | PENDING |
| Prompt 1 | Small Groq | PENDING | PENDING |
| Prompt 1 | Ollama | PENDING | PENDING |
| Prompt 2 | Large Groq | PENDING | PENDING |
| Prompt 2 | Small Groq | PENDING | PENDING |
| Prompt 2 | Ollama | PENDING | PENDING |
| Prompt 3 | Large Groq | PENDING | PENDING |
| Prompt 3 | Small Groq | PENDING | PENDING |
| Prompt 3 | Ollama | PENDING | PENDING |

## Observations

- Fastest model: To be determined.
- Best quality: To be determined.
- Best explanation: To be determined.
- Local model performance: To be determined.

## Project Implementation

Updated llm.py to read LLM_PROVIDER from .env.

Supported providers:
- groq
- ollama

The main application calls get_llm() without needing to know which provider is being used.

## Final Decision

To be completed after evaluating the experimental results.

## What I Learned

- Difference between cloud and local LLMs.
- How to compare model response times.
- How to evaluate model quality.
- How to switch model providers using environment variables.
