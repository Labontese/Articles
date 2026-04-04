# Local LLM Benchmark: RTX 3060 (12GB VRAM)

Benchmark of 9 local LLM models on consumer hardware using Ollama.

## Article

**[I Tested 9 Local LLMs on a $200 Graphics Card. Here's What Actually Works.](article.md)**

## Repository Structure

```
.
├── article.md                         # The full article
├── README.md                          # This file
├── data/
│   ├── benchmark_combined.json        # All results merged (best data per model)
│   ├── benchmark_combined.md          # Detailed report with all responses
│   ├── run1_standard_models.json      # Raw data: standard models (2026-04-03)
│   └── run2_thinking_models.json      # Raw data: thinking models with 4x tokens (2026-04-04)
└── scripts/
    └── llm_benchmark.py               # Python benchmark script (works with Ollama API)
```

## Models Tested

| Model | Parameters | Avg tok/s | VRAM |
|-------|-----------|-----------|------|
| Llama 3.2 | 3B | 10.4 | 8.2 GB |
| Phi-4 Mini | 3.8B | 8.4 | 7.9 GB |
| Qwen 3.5 | 4B | 8.4 | 11.5 GB |
| Qwen 2.5 Coder | 7B | 6.8 | 9.7 GB |
| Mistral | 7B | 5.9 | 9.2 GB |
| Llama 3.1 | 8B | 5.4 | 7.1 GB |
| DeepSeek-R1 | 8B | 4.8 | 11.1 GB |
| Qwen 3.5 | 8B | 4.2 | 11.5 GB |
| Gemma 3 | 12B | 3.8 | 11.2 GB |

## Running the Benchmark Yourself

### Prerequisites
- [Ollama](https://ollama.ai) installed and running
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
- **Ollama:** 0.18.0
- **Date:** April 3-4, 2026

## License

MIT
