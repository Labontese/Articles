# I Tested 9 Local LLMs on a $200 Graphics Card. Here's What Actually Works.

*Benchmarking local AI models on an RTX 3060 with 12GB VRAM, so you don't have to.*

*Tested April 4, 2026 | Ollama 0.20.2 | RTX 3060 12GB*

![9 glass sheep surrounding an NVIDIA RTX graphics card on a wooden table](images/cover.png)
*How many sheep do you see? The right answer reveals more about AI than you'd think.*

---

The fastest model in my benchmark produced 63.5 tokens per second. That's faster than most people type. It's a thinking model with 4 billion parameters, running entirely on a gaming GPU that costs $200 used.

It also returned blank responses on four of six tests.

Welcome to local LLMs in 2026: genuinely impressive and genuinely frustrating, often at the same time.

I ran 9 open-source models through 6 standardized tasks on an NVIDIA RTX 3060 (12GB VRAM) using Ollama 0.20.2. No cloud APIs. No enterprise hardware. Just a regular graphics card and a Python script. The results challenged most of my assumptions about which models are worth running locally.

---

## The Test

Every model ran the same 6 prompts on the same hardware in the same session:

- **Non-English language** (Swedish welfare system explanation)
- **Factual knowledge** (TCP vs UDP)
- **Code generation** (Sieve of Eratosthenes in Python)
- **Logic/reasoning** (a classic riddle: "A farmer has 17 sheep. All but 9 die. How many are left?")
- **Summarization** (AI industry impact paragraph)
- **Creative writing** (haiku about a server room at 3 AM)

All models used Ollama's default quantization (typically Q4_K_M). Thinking models got 4x the token budget to account for internal reasoning overhead.

## The Results

Ranked by overall quality across all six tests, not speed:

| Model | Params | tok/s | VRAM | Logic | Code | Swedish | Verdict |
|-------|--------|-------|------|-------|------|---------|---------|
| Gemma 3 | 12B | 5.6 | 11.6 GB | ✓ | ✓ | ✓ | **Best quality** |
| Qwen 3.5 | 8B | 9.3 | 11.4 GB | ✓* | ✓ | ✓ | Deep thinker |
| DeepSeek-R1 | 8B | 4.5 | 8.1 GB | ✓* | ✓ | OK | Best reasoning |
| Qwen 3.5 | 4B | 63.5 | 11.1 GB | ✓* | ✓ | —* | **Fastest** |
| Qwen 2.5 Coder | 7B | 30.1 | 9.6 GB | ✓ | ✓ | ✗ | Best for code |
| Llama 3.2 | 3B | 13.0 | 8.2 GB | ✓ | ✓ | ~OK | Best balance |
| Mistral | 7B | 11.7 | 9.4 GB | ✓ | **✗** | OK | Wrong return type |
| Phi-4 Mini | 3.8B | 9.4 | 7.9 GB | ~✓ | ✓ | ~OK | Confused reasoning |
| Llama 3.1 | 8B | 4.7 | 7.1 GB | **✗** | ✓ | OK | Only logic failure |

*✓\* = correct answer in thinking field | —\* = empty output (thinking consumed token budget)*

Here's the breakdown:

- **Gemma 3 12B** (5.6 tok/s, 11.6 GB VRAM) Best quality across the board. Correct logic, clean code, natural Swedish, perfect haiku. Still the slowest traditional model.
- **Qwen 3.5 8B** (9.3 tok/s, 11.4 GB VRAM) Excellent code and Swedish. Deep reasoning in thinking field. But visible output was empty on 4 of 6 tests because thinking consumed the token budget.
- **DeepSeek-R1 8B** (4.5 tok/s, 8.1 GB VRAM) Best TCP/UDP answer. Correct logic in thinking field. Decent Swedish. Slowest model overall but uses surprisingly little VRAM.
- **Qwen 3.5 4B** (63.5 tok/s, 11.1 GB VRAM) Blazing fast, correct code, correct logic in thinking field. But most output was invisible, eaten by the thinking process.
- **Qwen 2.5 Coder 7B** (30.1 tok/s, 9.6 GB VRAM) Second fastest. Clean, correct code. Good factual answers. Swedish was nonsense.
- **Llama 3.2 3B** (13.0 tok/s, 8.2 GB VRAM) Correct logic, decent code, reasonable speed. Swedish has errors but is understandable.
- **Mistral 7B** (11.7 tok/s, 9.4 GB VRAM) Got the logic right. Good Swedish. But still returns a boolean array instead of integers in the code test.
- **Phi-4 Mini 3.8B** (9.4 tok/s, 7.9 GB VRAM) Reached the correct logic answer through confused reasoning. Swedish improved but still has errors. Lowest VRAM usage after Llama 3.1.
- **Llama 3.1 8B** (4.7 tok/s, 7.1 GB VRAM) The only model that failed the logic test. Slow. Verbose. Lowest VRAM usage of all.

---

## The Five Big Takeaways

### 1. Qwen 3.5 4B runs at 63 tokens per second. You still can't use most of its output.

This was the most surprising result. A 4-billion-parameter thinking model running faster than I can read. On a $200 GPU.

The problem: on four of six tests, the visible response was completely empty. The model's thinking process consumed the entire token budget before it could produce any output. When it did produce visible output (like the Sieve of Eratosthenes), the code was clean, correct, and well-documented.

This isn't a broken model. It's a configuration problem. Thinking models split their token budget between internal reasoning and visible response. Give Qwen 3.5 4B a 200-token limit, and 200 tokens might go entirely to thinking. Give it 2,000 tokens, and you'd likely get excellent results at 63 tok/s.

The lesson: raw speed means nothing if you can't see the answer. But with the right configuration, this model could be extraordinary.

### 2. Gemma 3 is still the quality king

At 5.6 tokens per second, Gemma 3 12B isn't fast. But it remains the only model that aced every single category. Its Swedish was structured and used correct terminology (Försäkringskassan, A-kassa, föräldrapenning). Its code was minimal and correct. Its haiku had perfect 5-7-5 syllable count. Its logic reasoning was clear and direct.

If quality matters more than speed, Gemma 3 is the model to run locally.

### 3. Only one model failed the logic test

The sheep riddle (correct answer: 9) tripped up just one model out of nine.

**Llama 3.1 8B** answered 8. It interpreted "all but 9" as a subtraction: "subtract 9 from the total number of sheep, because all but those 9 have died." Then it subtracted 9 from 17 and got 8. The reasoning was internally consistent but based on a misparse of English idiom.

The thinking models had the deepest reasoning. Qwen 3.5 4B's thinking field analyzed whether the question might be a trick, considered whether "all" refers to the farmer's sheep or all sheep in existence, and systematically eliminated alternative interpretations before answering.

Phi-4 Mini deserves a special mention: it reached 9 but through confused reasoning that mentioned both "8" and "1" along the way. It got the right answer almost by accident.

### 4. Mistral still can't write a proper function signature

Mistral 7B was asked to write a Sieve of Eratosthenes that returns prime numbers. It returned a `List[bool]`. Not a list of primes, but a boolean array indicating which indices are prime.

Every other model in the test returned `list[int]` with actual prime numbers. Mistral's implementation is technically a valid sieve, but it doesn't answer the question that was asked.

If you're using Mistral for code generation, always check the return type.

### 5. Non-English performance is a harsh filter

I asked each model to explain the Swedish welfare system in Swedish. The results split cleanly into three tiers:

**Tier 1 (reliable):** Gemma 3 produced natural, structured Swedish with correct institutions and terms. Qwen 3.5 8B was equally strong, using "solidaritetsprincipen" (the solidarity principle) correctly.

**Tier 2 (usable but flawed):** Mistral, DeepSeek-R1, and Llama models produced understandable Swedish with varying degrees of grammatical errors and imprecise terminology.

**Tier 3 (unusable):** Qwen 2.5 Coder generated terms that don't exist in Swedish: "Sjukvårdsvidgothet", "försärtshushåll", "Livsmedelsskydd" as a welfare category. Phi-4 Mini improved from previous testing (no longer inventing government agencies) but still had errors like "Försköteskassan" instead of Försäkringskassan.

If you need non-English output, Gemma 3 or Qwen 3.5 8B are your only reliable options.

---

## VRAM: Parameter Count Is a Lie

The smallest thinking model (Qwen 3.5 4B, 4 billion parameters) uses 11.1 GB of VRAM. The largest traditional model (Gemma 3, 12 billion parameters) uses 11.6 GB. Meanwhile, Llama 3.1 with 8 billion parameters uses only 7.1 GB.

VRAM consumption from most to least:

- Gemma 3 12B: 11.6 GB
- Qwen 3.5 8B: 11.4 GB
- Qwen 3.5 4B: 11.1 GB
- Qwen 2.5 Coder 7B: 9.6 GB
- Mistral 7B: 9.4 GB
- Llama 3.2 3B: 8.2 GB
- DeepSeek-R1 8B: 8.1 GB
- Phi-4 Mini 3.8B: 7.9 GB
- Llama 3.1 8B: 7.1 GB

Thinking models carry extra overhead for their reasoning context. Quantization strategy and architecture matter more than raw parameter count. Don't assume a "smaller" model will use less VRAM.

---

## I Tried NVIDIA NIM. It Didn't Work.

NVIDIA markets NIM (NVIDIA Inference Microservices) as a faster alternative to Ollama, promising 30-50% higher throughput with TensorRT-LLM optimization. I tried to run it on the same RTX 3060 for a direct comparison.

It never got past the loading screen.

NIM classifies consumer GPUs (GeForce RTX) as "non-free" and blocks them. Even forcing alternative profiles hit a wall: on Windows, the WDDM driver shares VRAM between desktop and compute, so NIM saw only about 7 GB of my 12 GB as "free." Mistral 7B in fp16 needs around 14 GB.

Ollama: any CUDA GPU, all major operating systems, 30 seconds to first prompt.

NIM: datacenter GPU required (A100/H100/L40S), Linux only, NGC account, Docker login, license acceptance. Never produced a single response on my setup.

NIM's optimization is genuinely faster. But its ecosystem assumes datacenter hardware, not a gaming card shared with Windows. Ollama is the realistic choice for consumer GPUs today.

---

## Quick Recommendations

**Best quality, no compromises:** Gemma 3 12B. Accept the 5.6 tok/s.

**Best reasoning depth:** DeepSeek-R1 8B. Good Swedish, correct logic, thorough thinking. Only 8.1 GB VRAM.

**Best speed with usable output:** Llama 3.2 3B at 13 tok/s, or Qwen 2.5 Coder at 30 tok/s if you don't need non-English.

**Highest potential (with configuration):** Qwen 3.5 4B. 63 tok/s with correct code and logic. Needs generous token budgets to avoid empty responses.

**Best for code:** Gemma 3 12B or Qwen 2.5 Coder 7B. But always test the output. Mistral still returns the wrong type.

**Avoid:** Llama 3.1 8B. Slowest traditional model, only one to fail the logic test, not best at anything.

*To use any of these models with a ChatGPT-like interface, check out [Open WebUI](https://github.com/open-webui/open-webui) — it connects directly to Ollama.*

---

## What's Next

This benchmark covers single-turn prompts. The obvious next steps: multi-turn conversations to see how context handling degrades, RAG pipelines with local vector stores, and NIM on native Linux with a datacenter GPU for a fair speed comparison. I'm also curious about running Llama 3.1 70B in Q2 quantization to see if a heavily compressed large model beats a full-precision small one.

If there's interest, I'll follow up.

---

## Method

- **Runtime:** Ollama 0.20.2
- **GPU:** NVIDIA GeForce RTX 3060, 12 GB VRAM
- **Measurement:** Ollama's built-in `eval_count` and `eval_duration` for exact tok/s. VRAM via `nvidia-smi`.
- **Quantization:** Standard Ollama defaults (typically Q4_K_M)
- **Thinking models:** 4x token budget to accommodate internal reasoning
- **Warmup:** Each model was loaded with a short prompt before testing

All models ran the same 6 prompts on the same hardware in the same session.

---

*Full benchmark data and raw model responses are available on [GitHub](https://github.com/Labontese/Articles/tree/main/local-llm-benchmark-rtx3060).*
