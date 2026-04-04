# Local LLM Benchmark: RTX 3060 (12GB VRAM)

Benchmark of 9 local LLM models on consumer hardware using Ollama.

## Articles

- **[I Tested 9 Local LLMs on a $200 Graphics Card. Here's What Actually Works.](article.md)** (English)
- **[Jag testade 9 lokala AI-modeller på ett vanligt grafikkort.](linkedin-sv.md)** (Swedish/LinkedIn)

## Key Finding: Runtime Version Matters More Than Model Choice

Upgrading Ollama from 0.18.0 to 0.20.2 gave bigger speed gains than switching models:

| Model | Ollama 0.18.0 | Ollama 0.20.2 | Change |
|-------|--------------|--------------|--------|
| Qwen 3.5 4B | 8.4 tok/s | 63.5 tok/s | **+656%** |
| Qwen 2.5 Coder 7B | 6.8 tok/s | 30.1 tok/s | **+343%** |
| Mistral 7B | 5.9 tok/s | 11.7 tok/s | **+98%** |
| Gemma 3 12B | 3.8 tok/s | 5.5 tok/s | **+45%** |

## Repository Structure

```
.
├── article.md                         # Full article (English)
├── linkedin-sv.md                     # LinkedIn article (Swedish)
├── README.md                          # This file
├── images/
│   └── cover.png                      # Cover image (RTX GPU + 9 glass sheep)
├── data/
│   ├── benchmark_combined.json        # Merged results from 0.18.0 runs
│   ├── benchmark_combined.md          # Detailed report with all responses
│   ├── run1_standard_models.json      # Raw data: standard models, Ollama 0.18.0
│   ├── run2_thinking_models.json      # Raw data: thinking models 4x tokens, Ollama 0.18.0
│   └── run3_ollama_0202.json          # Raw data: all models, Ollama 0.20.2
└── scripts/
    └── llm_benchmark.py               # Python benchmark script (works with Ollama API)
```

## Models Tested (Ollama 0.20.2)

| Model | Parameters | Avg tok/s | VRAM |
|-------|-----------|-----------|------|
| Qwen 3.5 | 4B | 63.5 | 11.1 GB |
| Qwen 2.5 Coder | 7B | 30.1 | 9.6 GB |
| Llama 3.2 | 3B | 12.9 | 8.2 GB |
| Mistral | 7B | 11.7 | 9.4 GB |
| Phi-4 Mini | 3.8B | 9.3 | 7.9 GB |
| Qwen 3.5 | 8B | 9.3 | 11.4 GB |
| Gemma 3 | 12B | 5.5 | 11.6 GB |
| Llama 3.1 | 8B | 4.7 | 7.1 GB |
| DeepSeek-R1 | 8B | 4.5 | 8.1 GB |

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
- **Ollama:** 0.20.2 (initial comparison run on 0.18.0)
- **Date:** April 3-4, 2026

## License

MIT
