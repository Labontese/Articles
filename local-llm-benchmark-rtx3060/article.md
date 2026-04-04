# I Tested 9 Local LLMs on a $200 Graphics Card. Here's What Actually Works.

*Benchmarking local AI models on an RTX 3060 with 12GB VRAM, so you don't have to.*

*Tested April 3-4, 2026 | Ollama 0.20.2 | All models at default quantization*

![9 glass sheep surrounding an NVIDIA RTX graphics card on a wooden table](images/cover.png)
*How many sheep do you see? The right answer reveals more about AI than you'd think.*

---

A farmer has 17 sheep. All but 9 die. How many are left?

If you answered 8, congratulations: you reason like Mistral 7B did on our first run. If you answered 1, you think like Phi-4 Mini. Both are wrong. The answer is 9.

This single question turned out to be the most revealing test in my entire benchmark. On our first run (Ollama 0.18.0), two of nine models failed it. After upgrading to Ollama 0.20.2, all nine got it right — but how they solved it still revealed fundamental differences in how local LLMs think.

I ran 9 open-source models through 6 standardized tasks on an NVIDIA RTX 3060 (12GB VRAM) using Ollama. No cloud APIs. No enterprise hardware. Just a regular gaming GPU and a Python script.

The results surprised me — twice. First because of the quality gaps between models. Then because a simple runtime update changed the performance landscape completely.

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

Here's how they ranked overall on Ollama 0.20.2, from best to worst:

- **Qwen 3.5 4B** — 63.5 tok/s, 11.1 GB VRAM. Fastest model by a massive margin. A thinking model that reasons internally. Correct logic and good code, but some visible output gets consumed by the thinking budget.
- **Qwen 2.5 Coder 7B** — 30.1 tok/s, 9.6 GB VRAM. Second fastest. Best code structure, but ironically has an off-by-one bug in the Sieve implementation. Swedish output was nonsense.
- **Llama 3.2 3B** — 12.9 tok/s, 8.2 GB VRAM. Best speed-to-quality ratio among standard models. Correct logic, decent code. Swedish has grammatical errors but is understandable.
- **Mistral 7B** — 11.7 tok/s, 9.4 GB VRAM. Doubled its speed from 0.18.0. Now answers the logic test correctly. Still not best at anything specific.
- **Phi-4 Mini 3.8B** — 9.3 tok/s, 7.9 GB VRAM. Lands on correct answers more often now, but reasoning is still garbled. Invented Swedish institutions that don't exist.
- **Qwen 3.5 8B** — 9.3 tok/s, 11.4 GB VRAM. Excellent code, deep reasoning. More than doubled speed from 0.18.0. Some output lost to thinking budget.
- **Gemma 3 12B** — 5.5 tok/s, 11.6 GB VRAM. Still the quality king. Best Swedish, cleanest code, perfect haiku. 45% faster than before but still the slowest standard model.
- **Llama 3.1 8B** — 4.7 tok/s, 7.1 GB VRAM. Solid but unremarkable. Lowest VRAM usage of any 8B model.
- **DeepSeek-R1 8B** — 4.5 tok/s, 8.1 GB VRAM. Best TCP/UDP answer (formatted comparison table), good Swedish. Deep reasoning but slowest overall.

---

## The Five Big Takeaways

### 1. Your Ollama version matters more than your model choice

The single biggest finding in this benchmark wasn't about models — it was about the runtime. Upgrading from Ollama 0.18.0 to 0.20.2 transformed the performance landscape:

| Model | 0.18.0 | 0.20.2 | Change |
|-------|--------|--------|--------|
| Qwen 3.5 4B | 8.4 tok/s | 63.5 tok/s | **+656%** |
| Qwen 2.5 Coder 7B | 6.8 tok/s | 30.1 tok/s | **+343%** |
| Mistral 7B | 5.9 tok/s | 11.7 tok/s | **+98%** |
| Qwen 3.5 8B | 4.2 tok/s | 9.3 tok/s | **+121%** |
| Gemma 3 12B | 3.8 tok/s | 5.5 tok/s | **+45%** |
| Llama 3.2 3B | 10.4 tok/s | 12.9 tok/s | +24% |
| Phi-4 Mini | 8.4 tok/s | 9.3 tok/s | +11% |

Qwen 3.5 4B went from 8.4 to 63.5 tokens per second — a 7.5x improvement. Qwen 2.5 Coder jumped from 6.8 to 30.1. These aren't marginal gains; they suggest Ollama 0.20 dramatically improved support for the Qwen architecture specifically.

The lesson: before benchmarking models, make sure your runtime is up to date. A version bump gave me bigger speed gains than switching between most models.

### 2. Gemma 3 is still the quality king

Even at 5.5 tokens per second (up from 3.8), Gemma 3 12B remains the slowest practical model. It's also still the only one that aces every category. Its Swedish was natural and structured. Its code was clean and minimal. Its haiku had perfect 5-7-5 syllable count. Its logic reasoning was clear and direct.

If you need the best answer and can wait 15-30 seconds, Gemma 3 is the model to run locally.

### 3. Thinking models are impressive but demanding

Three models in my test (DeepSeek-R1, Qwen 3.5 4B, and Qwen 3.5 8B) are reasoning models that think internally before responding. They work fundamentally differently from standard models.

When Qwen 3.5 4B encountered the sheep riddle, its internal thinking field contained this:

> "Wait, is there a trick about the number of sheep? Some versions of this riddle are 'All but one survive' (Answer: 1). Let's look for a different angle... Does 'All' refer to the farmer's sheep or all sheep in existence?"

It questioned itself, considered alternative interpretations, and landed on the correct answer. No standard model did this.

The catch: thinking models need 4-5x more tokens than standard models. If you set a 200-token limit, 180 might go to internal reasoning with only 20 left for the visible response. I initially got blank responses from all three thinking models. It took two rounds of debugging to discover that the thinking process was consuming the entire token budget before the model could produce any visible output.

And here's the VRAM surprise: Qwen 3.5 4B (4 billion parameters) consumed more VRAM than Gemma 3 12B (12 billion parameters). Thinking models maintain extra context for their internal reasoning chains. Parameter count is a poor predictor of VRAM usage.

### 4. Phi-4 Mini gets the answer right but can't explain why

On Ollama 0.18.0, Phi-4 Mini answered "1 sheep" with full confidence. After updating to 0.20.2, it now answers 9 — correct! But its reasoning is still garbled: it says things like "there is one less than every other number" and "none minus nothing" before stumbling onto the right answer.

It also still invents Swedish institutions that don't exist: "AFKp", "MLS", "regionalpolisen." If you didn't know better, you'd believe it.

Phi-4 Mini is useful for code generation (it scores well there), but its reasoning process is unreliable even when the final answer happens to be correct. Treat its output as a draft, not a source of truth.

### 5. The code specialist had a bug in its code

Qwen 2.5 Coder 7B, the model specifically trained for code generation, produced a Sieve of Eratosthenes with `range(2, n)` instead of `range(2, n + 1)`. This means it misses `n` itself even when it's prime.

Meanwhile, the 3-billion-parameter Llama 3.2 got it right.

Don't trust any model's code output without testing it. Not even the ones designed for code.

---

## The Logic Test: Version Matters

"A farmer has 17 sheep. All but 9 die. How many sheep are left?"

On Ollama 0.18.0, seven of nine models answered correctly. On 0.20.2, all nine got it right — but the quality of reasoning varied enormously:

- **Gemma 3 12B** — Clear, direct: "All but 9 die means 9 did not die. Answer: 9."
- **Qwen 3.5 4B** — Analyzed whether the question was a trick, considered multiple interpretations, then concluded 9. (Visible only in thinking field.)
- **DeepSeek-R1 8B** — Formal set-theory reasoning: "Let A be the set of sheep that die..." Correct but overengineered.
- **Mistral 7B** — Now correct (was wrong on 0.18.0). Clear explanation.
- **Phi-4 Mini** — Now correct (was wrong on 0.18.0). But reasoning includes nonsense phrases like "none minus nothing" before landing on 9.
- **Llama 3.2 3B** — Correct with step-by-step subtraction.

The fact that a runtime update fixed two models' logic failures suggests that inference configuration (not just model weights) affects reasoning quality.

---

## Non-English Performance: A Harsh Filter

I asked each model to explain the Swedish welfare system in Swedish. This test ruthlessly exposed the gap between models that genuinely handle non-English languages and those that fake it.

**Gemma 3 12B** produced natural, structured Swedish with correct terminology: Försäkringskassan, A-kassa, föräldrapenning. It read like something a Swedish speaker actually wrote.

**DeepSeek-R1 8B** was the runner-up with detailed, mostly correct Swedish.

The code-focused models collapsed. Qwen 2.5 Coder generated nonsense terms: "Fritidspolys", "omomsorg", "livsgörevor." Phi-4 Mini invented institutions: "AFKp", "MLS", "regionalpolisen." These don't exist in Swedish governance.

If non-English output matters to you, your options are Gemma 3 or DeepSeek-R1. Everything else is a gamble.

---

## VRAM: Size Isn't Everything

Here's the VRAM lineup from most to least:

- Gemma 3 12B: 11.6 GB
- Qwen 3.5 8B: 11.4 GB
- Qwen 3.5 4B: 11.1 GB
- Qwen 2.5 Coder 7B: 9.6 GB
- Mistral 7B: 9.4 GB
- Llama 3.2 3B: 8.2 GB
- DeepSeek-R1 8B: 8.1 GB
- Phi-4 Mini 3.8B: 7.9 GB
- Llama 3.1 8B: 7.1 GB

Every model fit within 12 GB. But the top-performing ones barely fit, leaving almost no headroom.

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

**Best quality, no compromises:** Gemma 3 12B. Accept the 5.5 tok/s.

**Fastest capable model:** Qwen 3.5 4B. 63.5 tok/s with correct reasoning. Configure generous token limits.

**Best speed-to-quality for standard models:** Llama 3.2 3B. 12.9 tok/s with correct logic and usable output.

**Best reasoning depth:** DeepSeek-R1 8B. Good Swedish, thorough thinking. Slowest but deepest.

**Best for code:** Qwen 2.5 Coder 7B at 30 tok/s for speed, Gemma 3 12B for correctness. But always test the output — the "Coder" model had a bug.

**Update your runtime:** Ollama 0.20.2 gave bigger speed gains than switching models. Update before benchmarking.

*To use any of these models with a ChatGPT-like interface, check out [Open WebUI](https://github.com/open-webui/open-webui) — it connects directly to Ollama.*

---

## What I Didn't Test

This benchmark covers single-turn prompts only. I didn't test multi-turn conversations, RAG pipelines, mathematical analysis, or translation tasks. I also didn't test NIM on native Linux with a datacenter GPU, which would have been a fairer speed comparison. And I didn't try larger models via aggressive quantization (like Llama 3.1 70B in Q2).

These are all worth exploring, but that's a different article.

---

## Method

- **Runtime:** Ollama 0.20.2 (initial run on 0.18.0 for comparison)
- **GPU:** NVIDIA GeForce RTX 3060, 12 GB VRAM
- **Measurement:** Ollama's built-in `eval_count` and `eval_duration` for exact tok/s. VRAM via `nvidia-smi`.
- **Quantization:** Standard Ollama defaults (typically Q4_K_M)
- **Thinking models:** 4x token budget to accommodate internal reasoning
- **Warmup:** Each model was loaded with a short prompt before testing

All models ran the same 6 prompts on the same hardware in the same session.

---

*Full benchmark data and raw model responses are available in the [data/](data/) folder.*
