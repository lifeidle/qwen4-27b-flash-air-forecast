# Qwen4 27B / Flash peers: Muse Glimmer 1.5-30B and Mistral 5 Nano 95B

> 2027-01-02 · Related: [Flash / Air tracker](../README.md) · [Qwen4-27B tracker](./qwen4-27b/README.md) · [简体中文](./alternatives.zh.md)
> Evidence grades: 🟢 first-party (official model card / official text table / official repo) · 🟡 lead · 🔴 rumor · ⚫ blank. No numeric extrapolation for unreleased tiers.

## Why these two (and why they are not Qwen4)

At the Dec 20 Amsterdam event the Qwen CTO's line was relayed as "the full Qwen4 family launches next week" (🟡 on-stage relay; no official announcement). Qwen4-27B, Flash and Air still have no weights and no model ID. Two models open-weighted on Dec 17–18 fill the two reference slots meanwhile:

- **Muse Glimmer 1.5-30B** ≈ the Qwen4-27B usage slot: ~30B **dense**, 1M+ context, text / image / video input, **Apache-2.0**. Official INT4 QAT weights + 1M KV ≈ 22.1 GiB; a 24GB card can run 512K (1M needs the vision encoder offloaded to CPU).
- **Mistral 5 Nano 95B-A7B** ≈ a route reference for Qwen4 Flash: 95.2B total / 6.7B active **sparse MoE**, 1M context, text + image. Full residency is ~55.4 GiB (96GB card); a 24GB card needs expert cache + system RAM / PCIe prefetch. The license is not Apache either.

> ⚠ Neither is Qwen4. The official scores below use each publisher's own protocol and reasoning effort; they **cannot be extrapolated into 27B / Flash scores**, nor spliced into an absolute leaderboard. Once official weights land, this repo will switch to measured results.

## 1. Side-by-side positioning (released vs unreleased)

| Dimension | Qwen4-27B (unreleased) | Muse Glimmer 1.5-30B | Qwen4 Flash (unreleased) | Mistral 5 Nano 95B-A7B | Mistral 5 Flash 422B-A24B |
|---|---|---|---|---|---|
| Release / status | Watching; Dec 20 on-stage "next week" (🟡) | Open weights Dec 18, 2026 (Meta Superintelligence Labs) | Watching; no model ID | Open weights Dec 17, 2026 (Mistral AI × NVIDIA, Preview) | Open weights Dec 18, 2026 (Preview) |
| License | ⚫ unknown | **Apache-2.0** | ⚫ unknown | Mistral 5 Ecosystem Open-Weight License (modified-MIT based, not Apache; >$1B revenue or hosted service needs a separate agreement) | Same |
| Architecture / params | Dense (transformers Qwen4 code, 🟡); official params unpublished | ~29.6B dense (incl. ~1.8B vision encoder) + Perception Encoder | ⚫ unknown; previous gen Flash-Next = 125B MoE / 6B active + 51B n-gram | 95.2B total / 6.7B active MoE (32 Gated DeltaProduct linear + 8 Sparse MQA, 512 experts top-10) | 422.1B total / 24.1B active MoE |
| Context / modality | Multimodal (transformers code); context unpublished | Native 1M+; text + image + video → text | ⚫ unknown; previous gen 256K→1M | Native 1M; text + image | Native 1M; text + image |
| Official benchmarks (own protocols) | ⚫ none | AA v5.0.2 34; DeepSWE v1.1 74.1; TB 4.1 34.9; FrontierCode 26.2; AutomationBench 65.0; AA-Briefcase 1547 Elo | ⚫ none | AA v5.0.2 35.7 (Ollama copy 35.6); AutomationBench 70.2; TB 4.1 32.8; FrontierCode 28.2 | AA v5.x 40.4; TB 4.1 44.4; AutomationBench 71.4; monorepo PR 77.2% |
| Local requirements | wait for weights | Runs in 24GB: UD-Q5_K_XL 21.78GB (Top-1 97.49%) or INT4 QAT (1M KV ≈22.1 GiB) | Previous Flash-Next smallest tier 66GB+ | 24GB needs expert cache + RAM; full residency ~55.4 GiB (96GB card) | 422B class, not for a consumer card |

## 2. Muse Glimmer 1.5-30B: the closest local stand-in for Qwen4-27B

### Specs (🟢 Meta official model card / blog)
- Released Dec 18, 2026, **Apache-2.0**; ~29.6B dense (incl. ~1.8B ViT-G/14 vision encoder) + Perception Encoder; 52 layers; text / image / video input, text output; 1M+ context.
- Weight formats: BF16 59.6GB; official GGUF Q4_K 17.4GB; INT4 16.0GB; NVFP4 17.4GB; Unsloth UD 13 tiers 10.74–29.61GB. QAT weights and BF16 reference are two different rulers.
- 24GB deployment: official **INT4 QAT weights + 1M KV ≈ 22.1 GiB** (plus 2.5–3.5 GiB compute / activation buffers). A 24 GiB card can run 512K; 1M needs the vision encoder offloaded to CPU; 32GB runs full 1M NVFP4.

### Official evaluations (Meta official same-protocol 5-model table, xhigh; 🟢 vendor-reported)
| Benchmark | Score |
|---|---:|
| AA Intelligence Index v5.0.2 | **34** |
| AA-Briefcase v1.1 (Elo) | 1547 |
| DeepSWE v1.1 | 74.1 |
| Terminal-Bench 4.1 | 34.9 |
| FrontierCode-AA 2.0 | 26.2 |
| AutomationBench (AA) | 65.0 |
| Terminal-Bench-Science 0.1 | 18.1 |
| HLE Diamond | 24.7 |
| GDP.pdf | 26.8 |
| ALE v1.1 | 39.7 |
| OSWorld v2.1 | 32.1 |
| DeepSearchQA | 90.7 |
| VideoMME v2 | 66.0 |
| Chartography (orig / +Python) | 29.8 / 78.0 |

- Meta says it is best on 15 of the 17 items in that table; output per task is **66.2K tokens** (Qwen4-35B-A3B: 205.1K, 68% fewer). Vendor-reported, not independently reproduced.
- Coverage in our 12-benchmark estimate charts: only **tb / ds / fc / brief / auto** are aligned (same name and protocol) with the Qwen official table; chart and video use different protocols, the rest are unpublished.

### Local speed and quantization (per-source conditions; excerpted from the sister benchmark repo)
| Scenario | Configuration | Representative number |
|---|---|---|
| 24GB single card (code) | RTX 4090 · llama.cpp · Meta QAD INT4 Q4_K + DFlash-2 | code 190–222 tok/s; 146.6 after 100K; 78–118 after 400K |
| 24GB high throughput (short code) | RTX 3090 · llama.cpp b13413 · Unsloth UD-IQ4_XS + DFlash-2 | short_code 576 (low) / 667 (off) tok/s |
| 32GB full 1M | RTX 5090 32GB · vLLM (Triton fused, 1M context) · NVFP4 QAT | reasoning 341–376 / prose 161 / code 256–296 tok/s; C4 aggregate 818–878 |
| Unified memory | Apple M5 Max · muse-inference · INT4 QAT (official) | 55.6 tok/s @128 input |
| Light 16GB | RTX 5060 Ti 16GB · NVFP4 / INT4 QAT | 54.9 tok/s |

- Estimate under our unified ruler: full AA 6-item index 78.8; best tier within 24GB is UD-Q5_K_XL (21.78GB, Top-1 97.49%) → estimated 76.8; lighter UD-IQ4_XS (15.68GB, 94.86%) → 74.7.
- **Ollama listing (Dec 20)**: `ollama run muse-glimmer-1.5` — default 19GB (4-bit), 1M context, text + image; its page says it runs on a 24GB GPU / 32GB Mac, supports tool calling and low / medium / high / xhigh reasoning effort, and its benchmark table matches Meta's official numbers (AA 34 / DeepSWE 74.1 / TB 4.1 34.9 / Auto 65.0 / OSWorld 32.1 / HLE 24.7).
- Full 75-run quant × hardware × engine matrix: [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks).

## 3. Mistral 5 Nano 95B-A7B: a sparse-MoE reference for the Flash route

### Specs (🟢 Mistral official model card / sister benchmark repo)
- Released as Preview Dec 17, 2026; **Mistral 5 Ecosystem Open-Weight License** (modified-MIT based; not Apache; annual revenue >$1B or offering it as a hosted service needs a separate agreement; read the terms first).
- 95.2B total / 6.7B active MoE; 40 layers (32 Gated DeltaProduct linear + 8 Sparse MQA, 512 routed experts top-10); native 1M context; text + image input.
- Weights: native MXFP4 experts + Q8_0 trunk (chonk.cpp full-residency peak ~55.4 GiB); Magnitude GGUF: MXFP4 58.5GB lossless / IQ3_XXS 41.0GB (Top-1 95.04%) / IQ2_XXS 29.7GB (91.10%); Unsloth UD 6 tiers 26.76–58.02GB (Top-1 81.84–100 vs UD-Q8_K_XL lossless).
- 24GB cannot hold it fully resident: chonk.cpp `Q8_0 trunk + MXFP4 experts + MTP-2` reaches 108.2 (RTX 3090) / 112.2 (4090) tok/s (same weights with stock llama.cpp only 37.2; the 2.45× comes from expert cache + PCIe prefetch and needs enough system RAM). Full residency on RTX PRO 6000 96GB: 266.3 tok/s; RTX 5090 32GB: 122; RTX A4000 16GB: 54.4; RTX 3060 12GB: 18.3.

- **Ollama listing (Dec 21)**: `ollama run mistral-5-nano` offers 53–54GB tags (`q4_K_M` 53GB / `bf16` 59–60GB / MLX NVFP4 54GB) with 1M context; sibling `mistral-5-flash` (232–234GB; Q4_K_M 232GB / BF16 255GB / MLX NVFP4 234GB) is listed alongside.

### Official evaluations (Mistral official AA v5.0.2 table, compared with Inkling 2 Small; 🟢 vendor-reported)
| Benchmark | Score |
|---|---:|
| AA Intelligence Index v5.0.2 | **35.7** (Ollama copy says 35.6) |
| AutomationBench | 70.2 |
| Terminal-Bench 4.1 | 32.8 |
| FrontierCode 2.0 | 28.2 |
| AA-Briefcase | 54.6 (percent-scale, not Elo; do not mix with Elo column) |
| GDP.pdf | 23.6 |
| HLE Diamond | 24.6 |
| TB-Science | 18.1 |

- No aligned DeepSWE score; no per-tier downstream benchmark retention table — our estimate charts only include it via Unsloth Top-1 fidelity on the 3 aligned items (tb / fc / auto), as dashed / partial-coverage series.
- Mistral announcement / Ollama page extras (🟢 vendor-reported, another suite): hard real-world agentic tasks 66.7%, Mistral monorepo PRs (200 real merged PRs pass@1) 68.3%, internal frontend 68.8%, AA Cyber Index 64, CritPt v2 hard 40; Mistral 5 Flash scores 72.1% / 77.2% / 74.6% / 65 / 54 on the same rows.
- Example full-residency quality (chonk.cpp): LiveCodeBench v6 89.1% (156/175), GPQA-D 82.3% (163/198).
- Full 43-run matrix: [mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks).

### Why it matters relative to Qwen4 Flash
Same "large total + small active" sparse-MoE + 1M-context route; Nano 95B-A7B is smaller than the previous Flash-Next (125B + 51B n-gram), yet still does not fit fully in a 24GB card. The larger sibling **Mistral 5 Flash 422B-A24B** (422.1B / 24.1B active) is closer to Qwen4 Flash in scale. ⚠ License and Preview status limit commercial use.

## 4. Other open-weight releases worth keeping (Dec 18–19, 🟢 HF model cards)

| Model | Release / license | Specs | Official highlights | Relation to us |
|---|---|---|---|---|
| **Mistral 5 Flash 422B-A24B Preview** | Dec 18 · Mistral · same ecosystem license | 422.1B total / 24.1B active MoE; 1M; text + image | AA v5.x 40.4; TB 4.1 44.4; AutomationBench 71.4; monorepo PR 77.2%; CritPt 54; Cyber 65; Ollama 232–234GB (Q4) | Direct Qwen4 Flash peer (far too large for a consumer card; now on Ollama) |
| **INTELLECT-4** | Dec 19 · Prime Intellect · **MIT** | 284B total / 13B active MoE; 1M; post-trained from DeepSeek-V4-Flash-Base | Self-reported mean 54.3% (coding 43.2% / knowledge 62.0%); natively trained as a recursive language model (RLM) agent | Large-MoE Flash-class reference; MIT license |
| **Nemotron-Labs Cascade-3-30B-A3B** | Dec 19 · NVIDIA · OpenMDW 1.1 | 31.6B total / ~3B active hybrid Mamba + MoE + attention; 1M; agentic coding | Agentic-coding focus (self-reported scores on its model card, different protocol) | 30B-class sparse coding route; ~63GB BF16, needs quant / offload for 24GB |

### Watching: Kimi K3.2 Flash (announced Dec 22, 🟡 weights not yet released)

- Moonshot AI's first Flash-tier model, **1.05M context with native text / image / video input**; vendor-reported Terminal-Bench 4.1 60.6% (vs DeepSeek-V4.1-Flash-1214 61.1%), APEX-Agents 76.2%; third-party AA Intelligence 44 / Coding 47, top-5 on Arena WebDev; API ¥2 / ¥8 per million tokens ($0.30 / $1.20, cached input $0.006); optimized for Ascend 950DT and Zhenwu M890.
- The publisher said it would **open the model weights in the coming weeks**; as of **Jan 2 the HF `moonshotai` org still has no repository**, while third-party catalogs already pre-list Modified MIT / vLLM / SGLang. Until verified weights land, it is **not treated as a local alternative** — only a Flash-tier watch item; specs, VRAM bar and measurements will be added on release.

### Newly open-weighted: China Telecom Xing4.1-Flash (Dec 30, 🟢 Apache-2.0)

- **Specs**: 285B total / 17B active sparse MoE, native 1M context, text; trained entirely on 8,192 Ascend 910C + MindSpore; 45-layer "short-wide" design, MLA + DSA + IndexShare (Top-K index shared every 4 layers, −75% indexer executions); custom agent/code tokenizer (+16% agent token compression, +23% coding).
- **Scores & bar**: AA Intelligence **33** (above DeepSeek-V4.1-Flash-1017 31 and Hy4 32), vendor SWE-Bench ProMax 65.6; PyTorch safetensors / MindSpore weights loadable via Transformers / vLLM / SGLang, **BF16 ~8×80GB**, early community GGUF / NVFP4 builds exist. A new Flash-tier open reference, but not consumer single-GPU.
- **Sources**: [Official HF card](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) · [ChinaAET](https://chinaaet.cn/article/3000183212).

> These are for reference only — not in Qwen4 estimate lines, and not for absolute cross-ranking with Muse / Nano.

## 5. First major Qwen4-ecosystem derivative: APUS Reflex4-10M (Dec 22, 🟢 HF model card)

> The **first second-party open-weight model explicitly built on Qwen4 weights**. It is not Qwen4-27B / Flash itself, but shows the Qwen4 ecosystem is already growing — and is a practical option while waiting.

- **Identity**: APUS AI, Dec 21–22, [`apus-ailab/APUS-Reflex4-10M`](https://huggingface.co/apus-ailab/APUS-Reflex4-10M), **`base_model: Qwen/Qwen4-35B-A3B`**, Apache-2.0; 35B-A3B sparse MoE (57.24B safetensors), text + image, built for local generalist agents.
- **Architecture**: layer-targeted optimization on top of Qwen4-35B-A3B (not full retraining), adding a 64M decision head, six-slot latent loop (T1/T2/T3, zero CoT), and APUS-HASA sparse attention + APUS-FlashKV tiered RAM/NVMe KV offload to extend the native 1M window to **10M tokens**.
- **Official evaluation (APUS self-reported, same comparison table, 🟢 vendor-reported)**: 6 long-context benchmarks (AA-LCR / MRCR v2 / LongBench-Pro / RULER-13 / LongMemEval / BEAM-1M, 631 locked questions) equal-weight macro **69.9% #1**, above base Qwen4-35B-A3B 69.5% and Qwen3.8-27B 68.3%; AA-LCR 81.0 (vs 77.0 / 80.0), MRCR v2 63.6 (vs 62.1 / 58.9), GPQA-Diamond 87.4; AutomationBench 1.5 task pass 90.0% vs base 80.0% (+10pp).
- **Local bar**: full `unified` mode needs Linux x86-64 + 96GB+ NVIDIA GPU (validated on H200 141GB), ~115GB weights; full 10M also recommends 256GB+ host RAM and ~245GiB NVMe (preflight: 202GiB scratch for document generation / 242GiB for long decisions). Official [`APUS-Reflex4-GGUF-Q4_K_M`](https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M) (~37.5GB) and [`APUS-Reflex4-MLX-4bit`](https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit) (~33.2GB) are available; 16GB Mac can run everyday tasks.
- **Capability boundary (important)**: `vllm` / `sglang` only activate ≤1M APUS-HASA sparse attention (chat and tool calling); the 64M decision head, six-slot latent loop and 1M–10M FlashKV NVMe offload require `unified`. Quantized builds default to a 4096-token window; long-document mode is experimental, and 1M/10M contexts are not yet end-to-end validated.
- **Relation to Qwen4**: neither 27B nor Flash — an agentic long-context derivative of Qwen4-35B-A3B. For "Qwen4 ecosystem + huge memory + local decisions" it is the only open-weight option today; for a general 30B dense stand-in closest to Qwen4-27B, still see Muse Glimmer 1.5-30B.

## 6. New Flash-tier peer: Tencent Hy4.1 Flash 220B-A12B (Dec 24, 🟢 official model card)

> Closely matches Qwen4 Flash's expected "large total / small active / 1M context" route — the most direct Flash-tier reference besides Mistral 5 Nano / Flash 422B. **License correction**: some Dec 25 reports say MIT, but the official HF card states **Tencent Hy License** (`license: other`); read the terms before commercial use.

- **Official weights**: [`tencent/Hy4.1-flash`](https://huggingface.co/tencent/Hy4.1-flash) (Instruct, created Dec 22 / updated Dec 24), [`tencent/Hy4.1-flash-INT4`](https://huggingface.co/tencent/Hy4.1-flash-INT4), [`AngelSlim/Hy4.1-flash-GGUF`](https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF) (Dec 24); [GitHub](https://github.com/Tencent-Hunyuan/Hy4.1-flash) · [ModelScope](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash).
- **Specs**: ~**220B total (incl. 63.5B Engram)**, 155.5B backbone (excl. Engram / ViT 0.43B / DFly2.1 0.85B), **~12B active per token** (text 11.3B + vision 0.43B); 42 layers (1 dense + 41 MoE), LatentMoE with 512 routed experts (16 active) + 1 shared per layer, SWA + IndexPool sparse attention 1:3, MLA, 1M context, native text + image; built-in 5-layer DFly2.1 draft (0.85B, reuses main KV cache, zero extra KV VRAM).
- **Official evaluation (own protocols, 🟢 vendor-reported)**: OSWorld 2.1 task success **74.9%** (+6.8pp over Hy4 Flash); notable gains in PPT / Word / spreadsheet editing and front-end generation (SVG, 2D animation, Code2Img); pretraining few-shot MMLU 88.7, MMLU-Pro 71.1, SuperGPQA 57.8, C-Eval 92.0 (same table Hy4 Base: 91.6 / 73.9 / 62.7 / 95.0). **No direct overlap with the Qwen4 12-item same-protocol table — do not splice into an absolute ranking.**
- **Deployment**: production recommends vLLM (`vllm/vllm-openai:hy41-flash`) or SGLang, with official [vLLM recipe](https://recipes.vllm.ai/tencent/Hy4.1-flash) and [SGLang cookbook](https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4.1-flash); AngelSlim quantization toolkit. Community GGUF / Basalt / REXL3 derivatives appeared from Dec 24, mostly early 0–2 like repos with no cross-comparison yet.
- **Relation to Qwen4 Flash**: scale and architecture (220B-A12B, 1M, multimodal, Engram + sparse attention) are the closest published match to the expected Flash route, but it is **not Qwen4** and not Apache-licensed; the most direct reference today for rehearsing a 220B-class sparse MoE + 1M stack.

## 7. Another MIT-licensed Flash-tier peer: Ant Ling-3.3-flash 560B-A25B (Dec 24, 🟢 official model card)

- **Official weights**: [`inclusionAI/Ling-3.3-flash`](https://huggingface.co/inclusionAI/Ling-3.3-flash) (created Dec 24, updated Dec 25; **MIT license**, FP8 safetensors 564.5B), [ModelScope](https://modelscope.cn/models/inclusionAI/Ling-3.3-flash), plus `Ling-3.3-flash-dspark`. Community GGUF / NVFP4 / MLX quants appeared Dec 25–26 (e.g. [Xylolabs GGUF](https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF), IQ2_S ~171GB, requires a custom llama.cpp branch).
- **Specs**: **560B total / 25B active**, Hybrid-linear MoE (72 layers, 512 routed experts with 8 active + 1 shared, 4 dense layers), native **1M context**, text + image (`bailing_moe_v3_vl`).
- **Official evaluation (vs Ling-3.2-flash, vendor-reported, 🟢)**: Terminal-Bench-Science 0.1 19.1% → **39.0%**; HLE Diamond 18.5 → **37.1**; GDP.pdf 24.8% → **38.0%**; AA-Omniscience hallucination rate −40%. **No direct overlap with the Qwen4 12-item same-protocol table — do not splice into an absolute ranking.**
- **Local bar**: official SGLang recipe targets 8×141GB H200/B200 (TP8, native 1M) or 4×GB300 (TP4); community IQ2_S is already 171GB, **not a consumer single-card model**.
- **Relation to Qwen4 Flash**: large-total / small-active + 1M + multimodal Flash-tier reference with a **MIT license** — more permissive than Hy4.1 Flash (Tencent Hy License) and Mistral 5 Nano (ecosystem license) — but roughly double the scale and a much higher local bar. Same org's Dec 22 `Agent-Venus-125BA6B` / `35BA3B` are also worth noting for the agentic route.

## 8. How to use — and what not to do

- Need a **30B-class, 24GB-runnable, 1M-context, multimodal** local model now → **Muse Glimmer 1.5-30B** (Apache-2.0, simplest commercial terms); for smooth full 1M, look at the 32GB 5090 NVFP4 setup.
- Want to rehearse a **sparse-MoE + 1M-context + agentic workflow** with 64GB+ RAM / a 96GB card → **Mistral 5 Nano 95B-A7B**; mind the modified-MIT ecosystem license (non-Apache) and Preview status.
- Want to rehearse the **Qwen4 ecosystem + huge memory + local agent decisions** → **APUS Reflex4-10M** (built on Qwen4-35B-A3B, Apache-2.0, 10M context; full mode 96GB+, quantized MLX 33.2GB / GGUF 37.5GB); note quantized builds have not validated 1M/10M end-to-end.
- Want to rehearse a **220B-class large-total / small-active + 1M-context + multimodal** stack (closest published match to the expected Qwen4 Flash route) → **Tencent Hy4.1 Flash 220B-A12B** (Tencent Hy License, neither Apache nor MIT; official INT4 + GGUF + vLLM/SGLang recipes).
- Want an **MIT-licensed Flash-tier large MoE** (with a multi-GPU bar) → **Ant Ling-3.3-flash 560B-A25B** (1M, text + image, 8×H200 for native 1M; community IQ2_S ~171GB).
- **Don't**: treat Muse / Nano / Reflex4 / Hy4.1 Flash / Ling-3.3-flash vendor scores as predictions for Qwen4-27B / Flash; splice scores across publishers / reasoning efforts / harnesses into a leaderboard; equate 24GB offload speed with full-residency speed.
- After Qwen4 weights land, this repo and the sister repos will add measurements under the same "quant × hardware × engine" method and switch the main pages.

## 9. Sources and further reading

- Muse: [HF model card](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) · [Meta blog](https://research.meta.ai/blog/muse-glimmer-1-5) · [Ollama](https://ollama.com/library/muse-glimmer-1.5) · [Unsloth GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF) · benchmark matrix: [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks)
- Nano: [HF model card](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) · [Ollama](https://ollama.com/library/mistral-5-nano) · [Magnitude GGUF](https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF) · benchmark matrix: [mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks)
- APUS Reflex4-10M: [HF model card](https://huggingface.co/apus-ailab/APUS-Reflex4-10M) · [deployment guide](https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/docs/GUIDE.md) · [GGUF Q4_K_M](https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M) · [MLX 4bit](https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit)
- Dec 22 third-party check (Bailian pricing lists only two Qwen4 IDs): [Yotta Labs](https://www.yottalabs.ai/post/qwen-4-flash-release-date-what-is-confirmed)
- Ling-3.3-flash: [official HF](https://huggingface.co/inclusionAI/Ling-3.3-flash) · [ModelScope](https://modelscope.cn/models/inclusionAI/Ling-3.3-flash) · [SGLang Cookbook](https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash) · [Xylolabs GGUF](https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF)
- Hy4.1 Flash: [HF Instruct](https://huggingface.co/tencent/Hy4.1-flash) · [HF INT4](https://huggingface.co/tencent/Hy4.1-flash-INT4) · [official GGUF](https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF) · [GitHub](https://github.com/Tencent-Hunyuan/Hy4.1-flash)
- Unified estimates and open-model panorama: [llm-quant-benchmarks](https://github.com/lifeidle/llm-quant-benchmarks)
- Flash 422B: [HF](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) · [Ollama](https://ollama.com/library/mistral-5-flash) · INTELLECT-4: [HF](https://huggingface.co/PrimeIntellect/INTELLECT-4) · Cascade-3: [HF](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- Ollama library pages (listed Dec 20/21): [muse-glimmer-1.5](https://ollama.com/library/muse-glimmer-1.5) · [mistral-5-nano](https://ollama.com/library/mistral-5-nano) · [mistral-5-flash](https://ollama.com/library/mistral-5-flash)
