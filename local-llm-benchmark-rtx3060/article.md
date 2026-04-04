# I Tested 9 Local LLMs on a $200 Graphics Card. Here's What Actually Works.

*Benchmarking local AI models on an RTX 3060 with 12GB VRAM, so you don't have to.*

*Tested April 3-4, 2026 | Ollama 0.18.0 | All models at default quantization*

![9 glass sheep surrounding an NVIDIA RTX graphics card on a wooden table](images/cover.png)
*How many sheep do you see? The right answer reveals more about AI than you'd think.*

---

A farmer has 17 sheep. All but 9 die. How many are left?

If you answered 8, congratulations: you reason like Mistral 7B. If you answered 1, you think like Phi-4 Mini. Both are wrong. The answer is 9.

This single question turned out to be the most revealing test in my entire benchmark. Two of nine models failed it, and how the others solved it revealed fundamental differences in how local LLMs actually think.

I ran 9 open-source models through 6 standardized tasks on an NVIDIA RTX 3060 (12GB VRAM) using Ollama 0.18.0. No cloud APIs. No enterprise hardware. Just a regular gaming GPU and a Python script.

The results surprised me.

---

## Why This Matters

Running LLMs locally means no API costs, no data leaving your machine, and no rate limits. But consumer GPUs have hard constraints. 12GB of VRAM is the sweet spot for affordable local inference in 2026, and the RTX 3060 is one of the most common cards at that tier.

The question isn't whether local LLMs work. They do. The question is which ones are worth your time.

## The Test

Every model ran the same 6 prompts on the same hardware in the same session:

- **Non-English language** (Swedish welfare system explanation)
- **Factual knowledge** (TCP vs UDP)
- **Code generation** (Sieve of Eratosthenes in Python)
- **Logic/reasoning** (the sheep riddle)
- **Summarization** (AI industry impact paragraph)
- **Creative writing** (haiku about a server room at 3 AM)

All models used Ollama's default quantization (typically Q4_K_M). Thinking models got 4x the token budget to account for internal reasoning overhead.

## The Results

Here's how they ranked overall, from best to worst:

- **Gemma 3 12B** — 3.8 tok/s, 11.2 GB VRAM. Best quality across the board. Correct logic, clean code, natural Swedish, perfect haiku. Slowest model in the test.
- **Qwen 3.5 8B** — 4.2 tok/s, 11.5 GB VRAM. Excellent code, deep reasoning in its thinking field, but timed out on the Swedish test because it spent too long thinking.
- **DeepSeek-R1 8B** — 4.8 tok/s, 11.1 GB VRAM. Best TCP/UDP answer (formatted comparison table), correct logic, good Swedish. Strong all-rounder among thinking models.
- **Qwen 3.5 4B** — 8.4 tok/s, 11.5 GB VRAM. Impressively capable for its size. Correct logic and good code. Some output got eaten by the thinking budget.
- **Llama 3.2 3B** — 10.4 tok/s, 8.2 GB VRAM. Nearly 3x faster than Gemma. Correct logic, decent code with type hints. Swedish has grammatical errors but is understandable.
- **Qwen 2.5 Coder 7B** — 6.8 tok/s, 9.7 GB VRAM. Best code structure, but ironically has an off-by-one bug in the Sieve implementation. Swedish output was nonsense.
- **Llama 3.1 8B** — 5.4 tok/s, 7.1 GB VRAM. Solid but unremarkable. Correct logic but confusing reasoning. Verbose code with examples.
- **Mistral 7B** — 5.9 tok/s, 9.2 GB VRAM. Failed the logic test (answered 8). Returned a boolean array instead of integers in the code test. Not best at anything.
- **Phi-4 Mini 3.8B** — 8.4 tok/s, 7.9 GB VRAM. Fast but dangerously unreliable. Answered 1 on the logic test with complete confidence. Invented Swedish institutions that don't exist.

---

## The Five Big Takeaways

### 1. Gemma 3 is the quality king, but you'll wait for it

At 3.8 tokens per second, Gemma 3 12B is the slowest model I tested. It's also the only one that aced every single category. Its Swedish was natural and structured. Its code was clean and minimal. Its haiku had perfect 5-7-5 syllable count. Its logic reasoning was clear and direct.

If you need the best answer and don't mind waiting 30-60 seconds, Gemma 3 is the model to run locally.

### 2. Thinking models are impressive but demanding

Three models in my test (DeepSeek-R1, Qwen 3.5 4B, and Qwen 3.5 8B) are reasoning models that think internally before responding. They work fundamentally differently from standard models.

When Qwen 3.5 4B encountered the sheep riddle, its internal thinking field contained this:

> "Wait, is there a trick about the number of sheep? Some versions of this riddle are 'All but one survive' (Answer: 1). Let's look for a different angle... Does 'All' refer to the farmer's sheep or all sheep in existence?"

It questioned itself, considered alternative interpretations, and landed on the correct answer. No standard model did this.

The catch: thinking models need 4-5x more tokens than standard models. If you set a 200-token limit, 180 might go to internal reasoning with only 20 left for the visible response. Qwen 3.5 8B actually timed out on the Swedish test because it spent over 3 minutes thinking before it could start responding.

Configure them with generous token budgets, or you'll get empty responses and wonder what went wrong. I initially got blank responses from all three thinking models. It took two rounds of debugging to discover that the thinking process was consuming the entire token budget before the model could produce any visible output.

### 3. Llama 3.2 3B is the best bang for your VRAM

At 10.4 tokens per second, Llama 3.2 3B is nearly three times faster than Gemma 3. It uses only 8.2 GB of VRAM. And it answered the logic question correctly.

Its Swedish has errors ("comprehensive välfärdsstat", "jobseekare"), and its creative output is simpler. But for prototyping, chatbots, and quick iterations, nothing in my test beats its speed-to-quality ratio.

### 4. Phi-4 Mini is dangerously confident when wrong

This is the model that answered "1 sheep" on the logic test. Not because it didn't try, but because it constructed an elaborate, confident, and entirely wrong chain of reasoning.

It also invented Swedish government agencies that don't exist: "AFKp", "MLS", "regionalpolisen." If you didn't know better, you'd believe it.

Fast models that hallucinate with confidence are worse than slow models that hedge. Phi-4 Mini is useful for code generation (it scored well there) but should not be trusted for factual or logical tasks without verification.

### 5. The code specialist had a bug in its code

Qwen 2.5 Coder 7B, the model specifically trained for code generation, produced a Sieve of Eratosthenes with `range(2, n)` instead of `range(2, n + 1)`. This means it misses `n` itself even when it's prime.

Meanwhile, the 3-billion-parameter Llama 3.2 got it right.

Don't trust any model's code output without testing it. Not even the ones designed for code.

---

## The Logic Test That Broke Two Models

"A farmer has 17 sheep. All but 9 die. How many sheep are left?"

Seven of nine models answered correctly (9). The two failures are instructive:

- **Mistral 7B** answered 8. It interpreted "all but 9" as a subtraction problem: 17 minus 9 equals 8. A classic misparse of English idiom.
- **Phi-4 Mini** answered 1. Its reasoning spiraled into incoherence, redefining "all but nine" as meaning only one survivor. It then stated this conclusion with full confidence.

The thinking models had the most thorough reasoning. Qwen 3.5 4B even analyzed whether the question might be a trick, considered multiple interpretations, and systematically eliminated alternatives before answering.

---

## Non-English Performance: A Harsh Filter

I asked each model to explain the Swedish welfare system in Swedish. This test ruthlessly exposed the gap between models that genuinely handle non-English languages and those that fake it.

**Gemma 3 12B** produced natural, structured Swedish with correct terminology: Försäkringskassan, A-kassa, föräldrapenning. It read like something a Swedish speaker actually wrote.

**DeepSeek-R1 8B** was the runner-up with detailed, mostly correct Swedish.

The code-focused models collapsed. Qwen 2.5 Coder generated nonsense terms: "Fritidspolys", "omomsorg", "livsgörevor." Phi-4 Mini invented institutions: "AFKp", "MLS", "regionalpolisen." These don't exist in Swedish governance.

If non-English output matters to you, your options are Gemma 3 or DeepSeek-R1. Everything else is a gamble.

---

## VRAM: Size Isn't Everything

One of the most surprising findings: Qwen 3.5 4B (a 4-billion parameter model) consumed more VRAM than Gemma 3 12B (a 12-billion parameter model). Both sat at roughly 11.5 GB and 11.2 GB respectively.

The reason is that thinking models maintain extra context for their internal reasoning chains. The lesson: parameter count is a poor predictor of VRAM usage. Quantization strategy and model architecture matter more.

Here's the VRAM lineup from most to least:

- Qwen 3.5 4B and 8B: 11.5 GB
- Gemma 3 12B: 11.2 GB
- DeepSeek-R1 8B: 11.1 GB
- Qwen 2.5 Coder 7B: 9.7 GB
- Mistral 7B: 9.2 GB
- Llama 3.2 3B: 8.2 GB
- Phi-4 Mini 3.8B: 7.9 GB
- Llama 3.1 8B: 7.1 GB

Every model in my test fit within 12 GB. But the top-performing ones barely fit, leaving almost no headroom.

---

## I Tried NVIDIA NIM. It Didn't Work.

NVIDIA markets NIM (NVIDIA Inference Microservices) as a faster alternative to Ollama, promising 30-50% higher throughput with TensorRT-LLM optimization. I tried to run it on the same RTX 3060 for a direct comparison.

It never got past the loading screen.

NIM classifies consumer GPUs (GeForce RTX) as "non-free" and blocks them. Even forcing alternative profiles hit a wall: on Windows, the WDDM driver shares VRAM between desktop and compute, so NIM saw only about 7 GB of my 12 GB as "free." Mistral 7B in fp16 needs around 14 GB.

For comparison:

- Ollama accepted any CUDA-capable GPU, ran on all three major operating systems, needed about 4.5 GB VRAM for a 7B model (Q4 quantization), and went from install to first prompt in 30 seconds.
- NIM required a datacenter GPU (A100/H100/L40S), only ran on Linux, needed about 14 GB VRAM for a 7B model (fp16), and required NGC account registration, Docker login, license acceptance, and profile configuration. On my setup, it never produced a single response.

NIM's TensorRT-LLM optimization is genuinely faster. But its ecosystem assumes you have an A100 with 80 GB of VRAM, not a gaming card shared with Windows. Ollama is the realistic choice for consumer hardware today.

---

## Quick Recommendations

**Best quality, no compromises:** Gemma 3 12B. Accept the 3.8 tok/s.

**Best reasoning depth:** DeepSeek-R1 8B. Good Swedish, correct logic, thorough thinking. Give it extra tokens.

**Best speed-to-quality ratio:** Llama 3.2 3B. 10 tok/s with correct logic and usable output.

**Best for code:** Gemma 3 12B or Qwen 3.5 8B. But always test the output. The "Coder" model had a bug.

**Avoid for factual/logical work:** Phi-4 Mini (hallucinates with confidence) and Mistral 7B (fails at logic and code, not best at anything).

*To use any of these models with a ChatGPT-like interface, check out [Open WebUI](https://github.com/open-webui/open-webui) — it connects directly to Ollama.*

---

## What I Didn't Test

This benchmark covers single-turn prompts only. I didn't test multi-turn conversations, RAG pipelines, mathematical analysis, or translation tasks. I also didn't test NIM on native Linux with a datacenter GPU, which would have been a fairer speed comparison. And I didn't try larger models via aggressive quantization (like Llama 3.1 70B in Q2).

These are all worth exploring, but that's a different article.

---

## Method

- **Runtime:** Ollama 0.18.0
- **GPU:** NVIDIA GeForce RTX 3060, 12 GB VRAM
- **Measurement:** Ollama's built-in `eval_count` and `eval_duration` for exact tok/s. VRAM via `nvidia-smi`.
- **Quantization:** Standard Ollama defaults (typically Q4_K_M)
- **Thinking models:** 4x token budget to accommodate internal reasoning
- **Warmup:** Each model was loaded with a short prompt before testing

All models ran the same 6 prompts on the same hardware in the same session.

---

*Full benchmark data and raw model responses are available in the [data/](data/) folder.*
