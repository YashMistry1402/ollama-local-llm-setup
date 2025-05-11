"""Benchmark Ollama models — latency, tokens/sec, quality."""
import requests, time, json, argparse

BASE_URL = "http://localhost:11434"

BENCHMARK_PROMPTS = [
    "What is 15% of 240?",
    "Summarise this in one sentence: The quick brown fox jumps over the lazy dog.",
    "Write a Python function that reverses a string.",
    "What are 3 key differences between SQL and NoSQL databases?",
]

def query(model: str, prompt: str, base_url: str = BASE_URL) -> dict:
    start = time.time()
    resp = requests.post(f"{base_url}/api/generate", json={
        "model": model, "prompt": prompt, "stream": False
    }, timeout=120)
    elapsed = time.time() - start
    data = resp.json()
    tokens = data.get("eval_count", 0)
    return {
        "model": model,
        "prompt": prompt[:50],
        "latency_s": round(elapsed, 2),
        "tokens": tokens,
        "tps": round(tokens / elapsed, 1) if elapsed > 0 else 0,
        "response": data.get("response", "")[:200]
    }

def benchmark(models: list, base_url: str = BASE_URL):
    results = []
    for model in models:
        print(f"\nBenchmarking {model}...")
        for prompt in BENCHMARK_PROMPTS:
            r = query(model, prompt, base_url)
            results.append(r)
            print(f"  {r['latency_s']}s | {r['tps']} tok/s | {prompt[:40]}")
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", nargs="+", default=["qwen2.5:1.5b"])
    parser.add_argument("--host", default=BASE_URL)
    args = parser.parse_args()
    results = benchmark(args.models, args.host)
    print(f"\nTotal runs: {len(results)}")
    for m in args.models:
        subset = [r for r in results if r["model"] == m]
        avg_tps = sum(r["tps"] for r in subset) / len(subset)
        avg_lat = sum(r["latency_s"] for r in subset) / len(subset)
        print(f"{m}: avg {avg_lat:.1f}s latency, {avg_tps:.1f} tok/s")
