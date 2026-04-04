# Local LLM Benchmark: RTX 3060 (12GB VRAM)

Benchmark of 9 local LLM models on consumer hardware using Ollama 0.20.2. Each model tested twice: standard token budget and high token budget (3-5x).

## Articles

- **[I Tested 9 Local LLMs on a $200 Graphics Card. Here's What Actually Works.](article.md)** (English)
- **[Jag testade 9 lokala AI-modeller på ett vanligt grafikkort.](linkedin-sv.md)** (Swedish/LinkedIn)

## Key Finding: Token Budget Changes Everything

The same models produced dramatically different results when given more tokens:

| Model | Standard: Visible Answers | High Budget: Visible Answers | Speed Change |
|-------|--------------------------|------------------------------|-------------|
| GLM-4.7-Flash | 0/6 (crashed) | 5/6 | New! |
| Qwen 3.5 4B | 2/6 | 4/6 | 63 tok/s |
| Qwen 3.5 8B | 2/6 | 4/6 | 9.3 → 17.6 tok/s |
| Qwen 2.5 Coder | 6/6 | 6/6 | 30 → 68 tok/s |
| Llama 3.1 8B (logic) | Failed (8) | Passed (9) | — |

## Repository Structure

```
.
├── article.md              # Full article (English)
├── linkedin-sv.md          # LinkedIn article (Swedish)
├── README.md               # This file
├── images/
│   └── cover.png           # Cover image
├── data/
│   ├── benchmark.json      # Standard budget run
│   └── benchmark_highbudget.json  # High budget run (3-5x tokens)
└── scripts/
    └── llm_benchmark.py    # Python benchmark script
```

## Models Tested (High Budget Run)

| Model | Parameters | Avg tok/s | VRAM | Logic | Visible Output |
|-------|-----------|-----------|------|-------|----------------|
| Qwen 2.5 Coder | 7B | 68.3 | 9.2 GB | Pass | 6/6 |
| Qwen 3.5 | 4B | 63.0 | 10.6 GB | Pass* | 4/6 |
| Qwen 3.5 | 8B | 17.6 | 11.4 GB | Pass* | 4/6 |
| Llama 3.2 | 3B | 13.4 | 8.3 GB | Pass | 6/6 |
| Mistral | 7B | 11.1 | 9.3 GB | Pass | 6/6 |
| Phi-4 Mini | 3.8B | 9.3 | 8.1 GB | Pass | 6/6 |
| GLM-4.7-Flash | 9B | 6.9 | 11.2 GB | Pass* | 5/6 |
| DeepSeek-R1 | 8B | 6.7 | 11.2 GB | T/O | 5/6 |
| Gemma 3 | 12B | 5.8 | 11.5 GB | Pass | 6/6 |
| Llama 3.1 | 8B | 5.1 | 7.3 GB | Pass | 6/6 |

*\* Thinking models — answer in internal reasoning field | T/O = timed out*

## Running the Benchmark Yourself

### Prerequisites
- [Ollama](https://ollama.ai) installed and running (**update to latest version first!**)
- NVIDIA GPU with CUDA support
- Python 3.10+

### Quick Start

```bash
# Pull a model
ollama pull gemma3:12b

# Run benchmark on all local models
python scripts/llm_benchmark.py

# Run specific models
python scripts/llm_benchmark.py --models gemma3:12b llama3.2:latest

# Pull new models and benchmark them
python scripts/llm_benchmark.py --pull mistral phi4-mini deepseek-r1:8b

# Regenerate report from existing results
python scripts/llm_benchmark.py --report-only
```

Results are saved to a `benchmarks/` directory as JSON + Markdown.

## Hardware

- **GPU:** NVIDIA GeForce RTX 3060, 12 GB VRAM
- **Ollama:** 0.20.2
- **Date:** April 4, 2026

## License

MIT
