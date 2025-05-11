#!/bin/bash
# Pull a set of models for local use
MODELS=(
    "qwen2.5:1.5b"
    "qwen2.5:3b"
    "llama3.2:1b"
    "phi3:mini"
    "nomic-embed-text"
)
for model in "${MODELS[@]}"; do
    echo "Pulling $model..."
    ollama pull "$model"
done
echo "Done. Installed models:"
ollama list
