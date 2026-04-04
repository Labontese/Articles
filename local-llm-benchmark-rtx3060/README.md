# Local LLM Benchmark: RTX 3060 (12GB VRAM)

Benchmark of 9 local LLM models on consumer hardware using Ollama 0.20.2.

## Article

**[I Tested 9 Local LLMs on a $200 Graphics Card. Here's What Actually Works.](article.md)**

## Repository Structure

```
.
├── article.md              # Full article (English)
├── README.md               # This file
├── images/
│   └── cover.png           # Cover image
├── data/
│   └── benchmark.json      # Raw benchmark data (Ollama 0.20.2)
└── scripts/
    └── llm_benchmark.py    # Python benchmark script (works with Ollama API)
```

## Models Tested

| Model | Parameters | Avg tok/s | VRAM | Logic |
|-------|-----------|-----------|------|-------|
| Qwen 3.5 | 4B | 63.5 | 11.1 GB | Pass* |
| Qwen 2.5 Coder | 7B | 30.1 | 9.6 GB | Pass |
| Llama 3.2 | 3B | 13.0 | 8.2 GB | Pass |
| Mistral | 7B | 11.7 | 9.4 GB | Pass |
| Phi-4 Mini | 3.8B | 9.4 | 7.9 GB | Pass |
| Qwen 3.5 | 8B | 9.3 | 11.4 GB | Pass* |
| Gemma 3 | 12B | 5.6 | 11.6 GB | Pass |
| Llama 3.1 | 8B | 4.7 | 7.1 GB | **Fail** |
| DeepSeek-R1 | 8B | 4.5 | 8.1 GB | Pass* |

*\* Thinking models — answer in internal reasoning field*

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
- **Ollama:** 0.20.2
- **Date:** April 4, 2026

## License

MIT
