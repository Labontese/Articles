"""
LLM Benchmark Script for Ollama
================================
Benchmarks multiple local LLM models on RTX 3060 (12GB VRAM).
Measures speed, VRAM usage, and quality across standardized prompts.
Outputs JSON results + Markdown report.

Usage:
    python scripts/llm_benchmark.py                  # Run all local models
    python scripts/llm_benchmark.py --models gemma3:12b qwen3.5:latest
    python scripts/llm_benchmark.py --report-only     # Regenerate report from existing results
"""

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

OLLAMA_API = "http://localhost:11434"
RESULTS_DIR = Path(__file__).parent.parent / "benchmarks"
TIMEOUT_SECONDS = 300

# Thinking models need extra tokens since internal reasoning consumes the budget
THINKING_MODELS = {"deepseek-r1", "qwen3.5", "qwq"}
THINKING_TOKEN_MULTIPLIER = 4

# ---------------------------------------------------------------------------
# Test prompts - same for every model
# ---------------------------------------------------------------------------
TEST_PROMPTS = [
    {
        "id": "swedish_knowledge",
        "category": "Swedish",
        "prompt": "Förklara kort hur det svenska välfärdssystemet fungerar. Svara på svenska.",
        "max_tokens": 400,
    },
    {
        "id": "english_knowledge",
        "category": "Knowledge",
        "prompt": "Explain the difference between TCP and UDP in networking. Be concise.",
        "max_tokens": 300,
    },
    {
        "id": "coding_python",
        "category": "Coding",
        "prompt": "Write a Python function that finds all prime numbers up to n using the Sieve of Eratosthenes. Include type hints and a brief docstring.",
        "max_tokens": 500,
    },
    {
        "id": "reasoning_logic",
        "category": "Reasoning",
        "prompt": "A farmer has 17 sheep. All but 9 die. How many sheep are left? Explain your reasoning step by step.",
        "max_tokens": 200,
    },
    {
        "id": "summarization",
        "category": "Summarization",
        "prompt": (
            "Summarize the following in 2-3 sentences:\n\n"
            "Artificial intelligence has transformed numerous industries over the past decade. "
            "In healthcare, AI systems can now detect certain cancers with accuracy rivaling "
            "experienced radiologists. In finance, algorithmic trading powered by machine learning "
            "accounts for a significant portion of daily market volume. Transportation is being "
            "revolutionized by autonomous vehicles that use deep learning for navigation. "
            "However, these advances also raise important questions about job displacement, "
            "privacy, algorithmic bias, and the concentration of power among a few large "
            "technology companies."
        ),
        "max_tokens": 200,
    },
    {
        "id": "creative_writing",
        "category": "Creative",
        "prompt": "Write a haiku about a server room at 3 AM.",
        "max_tokens": 100,
    },
]


def api_request(path: str, data: dict | None = None, timeout: int = TIMEOUT_SECONDS) -> dict:
    """Make a request to the Ollama API."""
    url = f"{OLLAMA_API}{path}"
    if data is not None:
        req = Request(url, data=json.dumps(data).encode(), method="POST")
        req.add_header("Content-Type", "application/json")
    else:
        req = Request(url)
    with urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())


def get_local_models() -> list[str]:
    """Get list of locally available (non-cloud) models."""
    resp = api_request("/api/tags")
    models = []
    for m in resp.get("models", []):
        name = m["name"]
        # Skip cloud models (size 0 or missing)
        size = m.get("size", 0)
        if size and size > 0 and "cloud" not in name:
            models.append(name)
    return sorted(models)


def get_gpu_stats() -> dict:
    """Get current GPU memory usage via nvidia-smi."""
    try:
        result = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=memory.used,memory.free,memory.total,utilization.gpu",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if result.returncode == 0:
            parts = [p.strip() for p in result.stdout.strip().split(",")]
            return {
                "vram_used_mb": int(parts[0]),
                "vram_free_mb": int(parts[1]),
                "vram_total_mb": int(parts[2]),
                "gpu_utilization_pct": int(parts[3]),
            }
    except (subprocess.TimeoutExpired, FileNotFoundError, (IndexError, ValueError)):
        pass
    return {}


def warm_up_model(model: str) -> bool:
    """Load model into memory with a short prompt."""
    print(f"  Warming up {model}...", end=" ", flush=True)
    try:
        api_request(
            "/api/chat",
            {
                "model": model,
                "messages": [{"role": "user", "content": "Hi"}],
                "stream": False,
            },
        )
        print("OK")
        return True
    except Exception as e:
        print(f"FAILED: {e}")
        return False


def is_thinking_model(model: str) -> bool:
    """Check if a model is a thinking/reasoning model that needs extra tokens."""
    model_base = model.split(":")[0].lower()
    return any(t in model_base for t in THINKING_MODELS)


def run_prompt(model: str, prompt: dict) -> dict:
    """Run a single prompt against a model and collect metrics."""
    gpu_before = get_gpu_stats()

    max_tokens = prompt["max_tokens"]
    if is_thinking_model(model):
        max_tokens *= THINKING_TOKEN_MULTIPLIER

    start = time.perf_counter()
    try:
        resp = api_request(
            "/api/chat",
            {
                "model": model,
                "messages": [{"role": "user", "content": prompt["prompt"]}],
                "stream": False,
                "options": {"num_predict": max_tokens},
            },
        )
    except Exception as e:
        return {
            "prompt_id": prompt["id"],
            "category": prompt["category"],
            "error": str(e),
        }
    elapsed = time.perf_counter() - start

    gpu_after = get_gpu_stats()

    # Extract response text from chat API (thinking models put reasoning in "thinking")
    message = resp.get("message", {})
    response_text = message.get("content", "")
    thinking_text = message.get("thinking", "")

    # Extract metrics from Ollama response
    eval_count = resp.get("eval_count", 0)
    eval_duration_ns = resp.get("eval_duration", 0)
    prompt_eval_count = resp.get("prompt_eval_count", 0)
    prompt_eval_duration_ns = resp.get("prompt_eval_duration", 0)

    tokens_per_sec = (eval_count / (eval_duration_ns / 1e9)) if eval_duration_ns > 0 else 0
    prompt_tokens_per_sec = (
        (prompt_eval_count / (prompt_eval_duration_ns / 1e9))
        if prompt_eval_duration_ns > 0
        else 0
    )

    result = {
        "prompt_id": prompt["id"],
        "category": prompt["category"],
        "response": response_text,
        "tokens_generated": eval_count,
        "tokens_per_sec": round(tokens_per_sec, 2),
        "prompt_tokens": prompt_eval_count,
        "prompt_eval_tokens_per_sec": round(prompt_tokens_per_sec, 2),
        "total_time_sec": round(elapsed, 2),
        "vram_used_mb": gpu_after.get("vram_used_mb", 0),
        "vram_delta_mb": (
            gpu_after.get("vram_used_mb", 0) - gpu_before.get("vram_used_mb", 0)
        ),
    }
    if thinking_text:
        result["thinking"] = thinking_text
    return result


def benchmark_model(model: str) -> dict:
    """Run all prompts against a single model."""
    print(f"\n{'='*60}")
    print(f"Benchmarking: {model}")
    print(f"{'='*60}")

    if not warm_up_model(model):
        return {"model": model, "error": "Failed to load model", "results": []}

    # Capture VRAM after model is loaded
    gpu_loaded = get_gpu_stats()

    results = []
    for i, prompt in enumerate(TEST_PROMPTS, 1):
        print(f"  [{i}/{len(TEST_PROMPTS)}] {prompt['category']}: {prompt['id']}...", end=" ", flush=True)
        result = run_prompt(model, prompt)
        if "error" in result:
            print(f"ERROR: {result['error']}")
        else:
            print(f"{result['tokens_per_sec']} tok/s, {result['total_time_sec']}s")
        results.append(result)

    # Calculate averages
    successful = [r for r in results if "error" not in r]
    avg_tok_s = (
        round(sum(r["tokens_per_sec"] for r in successful) / len(successful), 2)
        if successful
        else 0
    )

    return {
        "model": model,
        "vram_after_load_mb": gpu_loaded.get("vram_used_mb", 0),
        "avg_tokens_per_sec": avg_tok_s,
        "results": results,
    }


def generate_report(data: dict) -> str:
    """Generate a Markdown report from benchmark results."""
    lines = [
        "# LLM Benchmark Report",
        "",
        f"**Date:** {data['timestamp']}",
        f"**GPU:** {data['gpu_info'].get('name', 'Unknown')}",
        f"**VRAM:** {data['gpu_info'].get('vram_total_mb', '?')} MB",
        f"**Ollama:** {data.get('ollama_version', '?')}",
        f"**Models tested:** {len(data['benchmarks'])}",
        "",
        "---",
        "",
        "## Summary",
        "",
        "| Model | Avg tok/s | VRAM (MB) | Swedish | Coding | Reasoning | Creative |",
        "|-------|-----------|-----------|---------|--------|-----------|----------|",
    ]

    for bench in sorted(data["benchmarks"], key=lambda b: b.get("avg_tokens_per_sec", 0), reverse=True):
        model = bench["model"]
        avg = bench.get("avg_tokens_per_sec", 0)
        vram = bench.get("vram_after_load_mb", "?")

        # Category speeds
        cats = {}
        for r in bench.get("results", []):
            if "error" not in r:
                cats[r["category"]] = f"{r['tokens_per_sec']}"
            else:
                cats[r["category"]] = "ERR"

        lines.append(
            f"| {model} | {avg} | {vram} "
            f"| {cats.get('Swedish', '-')} | {cats.get('Coding', '-')} "
            f"| {cats.get('Reasoning', '-')} | {cats.get('Creative', '-')} |"
        )

    lines += [
        "",
        "---",
        "",
        "## Detailed Results",
        "",
    ]

    for bench in data["benchmarks"]:
        model = bench["model"]
        lines += [
            f"### {model}",
            "",
            f"- **Average speed:** {bench.get('avg_tokens_per_sec', 0)} tokens/s",
            f"- **VRAM usage:** {bench.get('vram_after_load_mb', '?')} MB",
            "",
        ]

        for r in bench.get("results", []):
            lines.append(f"#### {r['category']}: {r['prompt_id']}")
            lines.append("")
            if "error" in r:
                lines.append(f"**Error:** {r['error']}")
            else:
                lines.append(f"- **Speed:** {r['tokens_per_sec']} tok/s | **Tokens:** {r['tokens_generated']} | **Time:** {r['total_time_sec']}s")
                lines.append(f"- **Prompt eval:** {r.get('prompt_eval_tokens_per_sec', 0)} tok/s")
                lines.append("")
                lines.append("<details>")
                lines.append(f"<summary>Response ({r['tokens_generated']} tokens)</summary>")
                lines.append("")
                lines.append(r.get("response", ""))
                lines.append("")
                lines.append("</details>")
            lines.append("")

    lines += [
        "---",
        "",
        "## Test Prompts Used",
        "",
    ]
    for p in TEST_PROMPTS:
        lines.append(f"### {p['id']} ({p['category']})")
        lines.append(f"```\n{p['prompt']}\n```")
        lines.append("")

    lines += [
        "---",
        f"*Generated by llm_benchmark.py on {data['timestamp']}*",
    ]

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Benchmark LLMs via Ollama")
    parser.add_argument("--models", nargs="+", help="Specific models to test")
    parser.add_argument("--report-only", action="store_true", help="Regenerate report from latest JSON")
    parser.add_argument("--pull", nargs="+", help="Pull these models before benchmarking")
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Report-only mode
    if args.report_only:
        json_files = sorted(RESULTS_DIR.glob("benchmark_*.json"))
        if not json_files:
            print("No benchmark results found.")
            sys.exit(1)
        latest = json_files[-1]
        print(f"Regenerating report from {latest.name}")
        data = json.loads(latest.read_text(encoding="utf-8"))
        report = generate_report(data)
        report_path = latest.with_suffix(".md")
        report_path.write_text(report, encoding="utf-8")
        print(f"Report: {report_path}")
        return

    # Check Ollama is running
    try:
        api_request("/api/tags")
    except (URLError, ConnectionError):
        print("ERROR: Cannot connect to Ollama at", OLLAMA_API)
        print("Make sure Ollama is running.")
        sys.exit(1)

    # Pull additional models if requested
    if args.pull:
        for model in args.pull:
            print(f"Pulling {model}...")
            subprocess.run(["ollama", "pull", model], check=True)

    # Determine models to test
    if args.models:
        models = args.models
    else:
        models = get_local_models()

    if not models:
        print("No models found. Pull some models first: ollama pull llama3.2")
        sys.exit(1)

    print(f"\nModels to benchmark: {', '.join(models)}")
    print(f"Prompts per model: {len(TEST_PROMPTS)}")
    print(f"Results dir: {RESULTS_DIR}")

    # Gather system info
    gpu_info = {}
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if result.returncode == 0:
            parts = [p.strip() for p in result.stdout.strip().split(",")]
            gpu_info = {"name": parts[0], "vram_total_mb": int(parts[1].replace(" MiB", ""))}
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass

    ollama_ver = ""
    try:
        r = subprocess.run(["ollama", "--version"], capture_output=True, text=True, timeout=5)
        ollama_ver = r.stdout.strip()
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass

    # Run benchmarks
    benchmarks = []
    for model in models:
        result = benchmark_model(model)
        benchmarks.append(result)

    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    data = {
        "timestamp": datetime.now().isoformat(),
        "gpu_info": gpu_info,
        "ollama_version": ollama_ver,
        "test_prompts": TEST_PROMPTS,
        "benchmarks": benchmarks,
    }

    json_path = RESULTS_DIR / f"benchmark_{timestamp}.json"
    json_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nResults saved: {json_path}")

    # Generate report
    report = generate_report(data)
    report_path = RESULTS_DIR / f"benchmark_{timestamp}.md"
    report_path.write_text(report, encoding="utf-8")
    print(f"Report saved: {report_path}")

    # Print quick summary
    print(f"\n{'='*60}")
    print("SUMMARY - Ranked by speed")
    print(f"{'='*60}")
    for bench in sorted(benchmarks, key=lambda b: b.get("avg_tokens_per_sec", 0), reverse=True):
        print(f"  {bench['model']:30s} {bench.get('avg_tokens_per_sec', 0):>8.1f} tok/s  VRAM: {bench.get('vram_after_load_mb', '?')} MB")


if __name__ == "__main__":
    main()
