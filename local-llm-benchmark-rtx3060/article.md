# I Tested 9 Local LLMs on a $200 Graphics Card. Here's What Actually Works.

*Benchmarking local AI models on an RTX 3060 with 12GB VRAM, so you don't have to.*

*Tested April 4, 2026 | Ollama 0.20.2 | RTX 3060 12GB*

![9 glass sheep surrounding an NVIDIA RTX graphics card on a wooden table](images/cover.png)
*How many sheep do you see? The right answer reveals more about AI than you'd think.*

---

The fastest model in my benchmark produced 68 tokens per second. That's faster than most people type. Running entirely on a gaming GPU that costs $200 used.

But the most interesting finding wasn't about speed. It was about how much the token budget changes everything: the same model that returned blank responses in one run produced excellent answers in the next, just by giving it more room to think.

I ran 9 open-source models through 6 standardized tasks on an NVIDIA RTX 3060 (12GB VRAM) using Ollama 0.20.2. Each model ran twice: once with a standard token budget, and once with 3-5x more tokens. No cloud APIs. No enterprise hardware. Just a regular graphics card and a Python script.

---

## The Test

Every model ran the same 6 prompts on the same hardware in the same session:

- **Non-English language** (Swedish welfare system explanation)
- **Factual knowledge** (TCP vs UDP)
- **Code generation** (Sieve of Eratosthenes in Python)
- **Logic/reasoning** (a classic riddle: "A farmer has 17 sheep. All but 9 die. How many are left?")
- **Summarization** (AI industry impact paragraph)
- **Creative writing** (haiku about a server room at 3 AM)

All models used Ollama's default quantization (typically Q4_K_M). Two runs were performed:

- **Standard budget:** 100-500 tokens per prompt (thinking models: 4x multiplier)
- **High budget:** 500-1,500 tokens per prompt (thinking models: 4x multiplier, up to 6,000)

## The Results

Ranked by overall quality across all six tests (high-budget run):

| Model | Params | tok/s | VRAM | Logic | Code | Swedish | Visible Output |
|-------|--------|-------|------|-------|------|---------|----------------|
| Gemma 3 | 12B | 5.8 | 11.5 GB | ✓ | ✓ | ✓ | 6/6 |
| Qwen 3.5 | 8B | 17.6 | 11.4 GB | ✓* | ✓ | ✓ | **4/6** |
| GLM-4.7-Flash | 9B | 6.9 | 11.2 GB | ✓* | ✓ | ✓ | **5/6** |
| DeepSeek-R1 | 8B | 6.7 | 11.2 GB | T/O | ✓ | ✓ | 5/6 |
| Qwen 3.5 | 4B | 63.0 | 10.6 GB | ✓* | ✓ | ✓ | **4/6** |
| Qwen 2.5 Coder | 7B | 68.3 | 9.2 GB | ✓ | ✓ | ✗ | 6/6 |
| Llama 3.2 | 3B | 13.4 | 8.3 GB | ✓ | ✓ | ~OK | 6/6 |
| Mistral | 7B | 11.1 | 9.3 GB | ✓ | **✗** | OK | 6/6 |
| Phi-4 Mini | 3.8B | 9.3 | 8.1 GB | ✓ | ✓ | ~OK | 6/6 |
| Llama 3.1 | 8B | 5.1 | 7.3 GB | ✓ | ✓ | OK | 6/6 |

*✓\* = correct in thinking field | T/O = timed out*

---

## The Six Big Takeaways

### 1. Token budget changes everything

This was the single most important finding. The same models, the same prompts, the same hardware. The only difference was how many tokens each model was allowed to generate.

| Model | Standard: Visible Answers | High Budget: Visible Answers |
|-------|--------------------------|------------------------------|
| Qwen 3.5 4B | 2/6 | **4/6** |
| Qwen 3.5 8B | 2/6 | **4/6** |
| DeepSeek-R1 8B | 5/6 | 5/6 |
| GLM-4.7-Flash | 0/6 (crashed) | **5/6** |

GLM-4.7-Flash is the most dramatic example. In the standard run, it couldn't even load. With a high budget, it produced visible answers on 5 of 6 tests at 6.9 tok/s. A model that appeared completely broken was actually just starved of tokens.

Qwen 3.5 4B went from 2 visible answers to 4. But even with 4,000 tokens for the logic test, it spent all 4,000 on internal thinking (11,507 characters of reasoning) without producing a visible answer. Some thinking models simply think until they run out of budget, no matter how much you give them.

The lesson: before judging a model as broken or low-quality, try tripling the token budget. The model you dismissed might be the best one in your lineup.

### 2. More tokens also means more speed

This was unexpected. Several models ran significantly faster with higher token budgets:

| Model | Standard tok/s | High Budget tok/s | Change |
|-------|---------------|-------------------|--------|
| Qwen 2.5 Coder 7B | 30.1 | **68.3** | +127% |
| Qwen 3.5 8B | 9.3 | **17.6** | +89% |
| DeepSeek-R1 8B | 4.5 | **6.7** | +49% |

The explanation: with low token limits, models spend a proportionally larger share of time on prompt evaluation and context setup. With higher limits, they spend more time in the generation phase where GPUs are most efficient. Short bursts of generation never reach full throughput.

Qwen 2.5 Coder jumped from 30 to 68 tokens per second, making it the fastest model in the high-budget run.

### 3. Llama 3.1 fixed its logic with more room

In the standard run, Llama 3.1 8B was the only model that failed the sheep riddle (answered 8). In the high-budget run, with 1,000 tokens instead of 200, it answered correctly (9) with clear reasoning.

The standard run forced it to compress its reasoning into too few tokens, and it took a shortcut that led to the wrong answer. More room to think produced better thinking.

This means the standard benchmark's "only logic failure" wasn't really about the model's capability. It was about the test conditions.

### 4. Gemma 3 is still the quality king

At 5.8 tokens per second, Gemma 3 12B remains the slowest practical model. It's also still the only one that produced visible, high-quality answers on all six tests in both runs. Its Swedish was structured with correct terminology (Försäkringskassan, A-kassa, föräldrapenning). Its code was minimal and correct. Its haiku had perfect 5-7-5 syllable count.

Gemma 3 doesn't need a high token budget to shine. It already knows when to stop.

### 5. Thinking models can think forever

Even with 4,000 tokens for the logic test, Qwen 3.5 4B produced 11,507 characters of internal reasoning without ever writing a visible answer. Qwen 3.5 8B did the same on the summarization test: 12,657 characters of thinking, zero visible output.

These models don't have a "I've thought enough, time to answer" threshold. They think until the budget runs out. If the thinking consumes all available tokens, you get nothing visible, regardless of how generous the budget is.

For production use, this means thinking models need not just high token budgets but also explicit configuration to reserve tokens for the visible response. Raw budget alone isn't enough.

### 6. Non-English performance is still a harsh filter

The Swedish test results were consistent across both runs:

**Tier 1 (reliable):** Gemma 3 and Qwen 3.5 8B produced natural, structured Swedish with correct institutions and terminology.

**Tier 2 (usable):** Mistral, DeepSeek-R1, GLM-4.7-Flash, and Llama models. Understandable with grammatical errors.

**Tier 3 (unusable):** Qwen 2.5 Coder generated nonexistent Swedish terms: "Sjukvårdsvidgothet", "försärtshushåll". Phi-4 Mini wrote "Försköteskassan" instead of Försäkringskassan.

More tokens didn't improve Swedish quality. Models that produce bad Swedish do so because of training data, not token limits.

---

## VRAM: Parameter Count Is Still a Lie

VRAM consumption from most to least (high-budget run):

- Gemma 3 12B: 11.5 GB
- Qwen 3.5 8B: 11.4 GB
- GLM-4.7-Flash 9B: 11.2 GB
- DeepSeek-R1 8B: 11.2 GB
- Qwen 3.5 4B: 10.6 GB
- Mistral 7B: 9.3 GB
- Qwen 2.5 Coder 7B: 9.2 GB
- Llama 3.2 3B: 8.3 GB
- Phi-4 Mini 3.8B: 8.1 GB
- Llama 3.1 8B: 7.3 GB

The 4-billion-parameter Qwen 3.5 4B uses 10.6 GB. The 12-billion-parameter Gemma 3 uses 11.5 GB. Parameter count is a poor predictor of VRAM usage. Architecture and quantization matter more.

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

**Best quality, no compromises:** Gemma 3 12B. Consistent across both budget levels. Accept the 5.8 tok/s.

**Best reasoning depth:** DeepSeek-R1 8B or Qwen 3.5 8B. Give them generous token budgets.

**Best speed with usable output:** Qwen 2.5 Coder 7B at 68 tok/s (high budget), or Llama 3.2 3B at 13 tok/s for a balanced option.

**Highest potential:** Qwen 3.5 4B. 63 tok/s with correct code and logic, but needs careful token budget management to avoid empty responses.

**Most improved:** GLM-4.7-Flash. Went from completely broken to 5/6 visible answers just by increasing the token budget.

**Avoid:** Mistral 7B for code (still returns the wrong type in both runs).

**Most important advice:** Before judging any model, try it with 3-5x more tokens. The model you think is broken might just be starving.

*To use any of these models with a ChatGPT-like interface, check out [Open WebUI](https://github.com/open-webui/open-webui) — it connects directly to Ollama.*

---

## What's Next

The obvious follow-ups: testing with explicit "reserve tokens for response" configuration on thinking models, multi-turn conversations, RAG pipelines with local vector stores, and NIM on native Linux with a datacenter GPU for a fair speed comparison.

If there's interest, I'll follow up.

---

## Method

- **Runtime:** Ollama 0.20.2
- **GPU:** NVIDIA GeForce RTX 3060, 12 GB VRAM
- **Measurement:** Ollama's built-in `eval_count` and `eval_duration` for exact tok/s. VRAM via `nvidia-smi`.
- **Quantization:** Standard Ollama defaults (typically Q4_K_M)
- **Standard run:** 100-500 tokens per prompt, thinking models 4x multiplier
- **High-budget run:** 500-1,500 tokens per prompt, thinking models 4x multiplier (up to 6,000)
- **Warmup:** Each model was loaded with a short prompt before testing

All models ran the same 6 prompts on the same hardware. Both runs completed in the same session.

---

*Full benchmark data for both runs is available on [GitHub](https://github.com/Labontese/Articles/tree/main/local-llm-benchmark-rtx3060).*
