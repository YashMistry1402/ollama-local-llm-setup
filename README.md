# Ollama Local LLM Setup

Scripts and configs for running local LLMs via Ollama on a home server and personal laptop.

## My Setup
- D1 (Ubuntu server): qwen2.5:1.5b — lightweight, runs on 6.7GB RAM
- L2 (Windows laptop): larger models when needed
- Both accessible on local network at :11434

## Scripts
- `scripts/model_bench.py` — benchmark response time + token/sec across models
- `scripts/prompt_test.py` — test prompts across multiple models and compare
- `scripts/pull_models.sh` — pull a set of models in one shot

## Prompts
Reusable prompt templates in `prompts/` — data analysis, summarisation, code review.
