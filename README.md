# Qwen4 27B / Flash / Air Forecast

> Tracking the latest public leads on the unreleased **Qwen4-27B / Flash / Air** tiers · switches to measured results once weights land
> Status: **watch** · Updated 2027-01-02 · [简体中文](./README.zh.md) · Merged from `qwen4-27b-forecast` + `qwen4-flash-air-forecast`

## 🗂️ Scope

| Tier | Location | Status |
|---|---|---|
| **Qwen4-27B** | [`qwen4-27b/README.md`](./archive/qwen4-27b/README.md) ([中文](./archive/qwen4-27b/README.zh.md)) | Watch · no weights |
| **Qwen4 Flash** | This page (news / specs / family lineup / deployment ledger below) | Watch · no model ID |
| **Qwen4 Air** | This page + [`qwen4-27b/README.md`](./archive/qwen4-27b/README.md) (Dec 09 PR #9 lead) | Watch · rumored codename |

> Both repos' `archive/` trees are preserved: Flash / Air at the repo root, 27B under `qwen4-27b/archive/`. Evidence grading applies (🟢 first-party / 🟡 lead / 🔴 rumor / ⚫ blank); no numeric extrapolation for unreleased tiers.

---

## 🔴 Latest news (newest first)

![News grid light](./archive/assets/qwen4-news-grid.svg#gh-light-mode-only)
![News grid dark](./archive/assets/qwen4-news-grid-dark.svg#gh-dark-mode-only)

> Blue cards are local alternatives and Qwen4-ecosystem derivatives (Ant Ling-3.3-flash on 12-24, Tencent Hy4.1 Flash on 12-24, APUS Reflex4-10M on 12-22, Muse Glimmer 1.5-30B on 12-18, Mistral 5 Nano 95B on 12-17), slotted into the timeline on their release dates; vendor-reported scores, direction only, not Qwen4 predictions. Details in the [peers page](./archive/alternatives.md).

**Current assessment (Jan 2)**: Qwen4 Flash is **announced but not available** — no model ID, weights, pricing or spec sheet. On Dec 20 at the Amsterdam event, Qwen research scientist Guo Xudong relayed the CTO's line that the **full Qwen4 family launches next week** (27B alongside; 🟡 on-stage relay, still no official announcement), and the community spotted a `qwen4-omni-120b-think` pre-embedded config in qwen-code. On Dec 18 leaker shaun said he has information on **Flash** but is **unsure about Air** — Air=Flash remains speculation. The family has shipped Max (API-only) and 35B-A3B (open weights); Flash remains the top watch item.
Jan 2 recheck: HF @Qwen still shows only 35B-A3B / FP8, all five candidate IDs are 404, and no official date has been announced (🟡 Dec 20 on-stage relay unfulfilled). A new "Small-footprint local stand-ins" table below summarizes 24GB / 16–18GB options for the 27B / Flash slots.
Meanwhile, three open-weight peers/derivatives are tracked in the [peers page](./archive/alternatives.md): **Tencent Hy4.1 Flash 220B-A12B** (1M, INT4 + GGUF, Tencent Hy License — not MIT), **Ant Ling-3.3-flash 560B-A25B** (1M, MIT), and **APUS Reflex4-10M** (first second-party derivative of Qwen4-35B-A3B, Apache-2.0, 10M context).

> Want a runnable stand-in while waiting? See "Open-model peers" below (Muse Glimmer 1.5-30B / Mistral 5 Nano 95B).

<details><summary>Full news list with source links (click to expand)</summary>

| Time | News | Grade | Source |
|---|---|:---:|---|
| **Jan 2** | Recheck: HF @Qwen still shows only `Qwen4-35B-A3B` / FP8, all five candidate IDs 404, still no 27B / Flash / Air weights; no official announcement, Dec 20 on-stage relay unfulfilled | 🟢 | [HF @Qwen](https://huggingface.co/Qwen) |
| **Jan 1** | Third-party 24GB cross-comparison (updated Jan 1) and early low-bit leads: among fully resident 32K-context 24GB models, Muse Glimmer 1.5-30B Q5_K_M leads (~43–45 tok/s, score 1462), Gemma 4 26B-A4B UD-Q5_K_M ~142 tok/s, Qwen4-35B-A3B IQ4_XS ~134–146 tok/s; early `QUASAR-QAT` Nano 95B-A7B MLX 2/3/4-bit and `Scientist42` Qwen4-35B-A3B DFlash2-OPD GGUF — see table C below | 🟡 | [24GB cross-comp](https://studiotvai.com/best-llms-for/24gb-vram) · [aiunzipped](https://aiunzipped.com/models/best/macbook-air-24gb) |
| **Dec 30** | 35B-pruning lineage adds REAP-NVFP4-QAT: `GameAsset-dev/Qwen4-27B-A3B-REAP-NVFP4-QAT` (created Dec 29 22:35 UTC) is based on `Qwen/Qwen4-35B-A3B`, with NVFP4 QAT (`modelopt` 4-bit on the 40-layer MoE experts only; shared experts / vision / MTP left unquantized), targeting Blackwell / DGX Spark / GB10 and Infernix / vLLM / SGLang; repo size ~97.7GB (not runtime VRAM), Apache-2.0 — **still not official 27B; 404 / delisted on Jan 1 recheck** | 🟢 | HF (delisted) |
| **Dec 30** | **China Telecom open-weights Xing4.1-Flash**: 285B-A17B sparse MoE, 1M, **Apache-2.0**, trained on 8,192 Ascend 910C + MindSpore; AA Intelligence 33, vendor SWE-Bench ProMax 65.6; BF16 ~8×80GB (Flash-tier open reference, not consumer single-GPU) | 🟢 | [Official HF](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) |
| **Dec 28** | **Unsloth Dynamic v3.5 (UD3.5) released**: new imatrix + dynamic layer quant for Qwen4-35B-A3B GGUF, 10–20% shorter thinking; UD-Q2_K_XL 15.7GB retains 95.06% of FP8, UD-Q4_K_XL 24.5GB 97.08%; Engram SSD offload + built-in MTP, 400–450 tok/s on RTX 5090 | 🟢 | [Unsloth docs](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/unsloth-dynamic-3.5-ggufs) |
| **Dec 27** | A **second lineage of "fake 27B"** appeared: `InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition` is based on `Qwen/Qwen3.8-27B` while its config declares `Qwen4ForConditionalGeneration`, advertised as 12GB/1M via a proprietary `.g8d` file plus an external `engram_coding_1.9g.bin`; Dec 24 ternary QAD and MLX REAP-27B builds continue the 35B-pruning lineage — **none are official 27B weights** | 🟢 | [HF model card](https://huggingface.co/InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition) |
| **Dec 24** | **Ant Ling-3.3-flash 560B-A25B open-weighted** (MIT, FP8, 1M, text + image): Terminal-Bench-Science 0.1 39.0% (prev 19.1%), HLE Diamond 37.1%; official SGLang 8×H200 for native 1M, community GGUF IQ2_S ~171GB; MIT-licensed Flash-tier reference | 🟢 | [official HF](https://huggingface.co/inclusionAI/Ling-3.3-flash) · [peers page](./archive/alternatives.md) |
| **Dec 24** | **Tencent Hy4.1 Flash 220B-A12B open-weighted**: 220B total (incl. 63.5B Engram) / 12B active MoE, 1M, text + image; OSWorld 2.1 74.9%; official INT4 + GGUF + vLLM/SGLang recipes; **Tencent Hy License** (not MIT / Apache) — closest new reference for the Qwen4 Flash route | 🟢 | [HF Instruct](https://huggingface.co/tencent/Hy4.1-flash) · [peers page](./archive/alternatives.md) |
| **Dec 22** | **APUS Reflex4-10M open-weighted**: first second-party model built on `Qwen4-35B-A3B` (Apache-2.0), 35B-A3B, native 1M→10M context; 69.9% #1 macro mean on 6 long-context benchmarks (base 69.5%), AutomationBench 1.5 90.0% (+10pp); full mode 96GB+, GGUF ~37.5GB / MLX ~33.2GB | 🟢 | [HF model card](https://huggingface.co/apus-ailab/APUS-Reflex4-10M) · [peers page](./archive/alternatives.md) |
| **Dec 21** | `Qwen4-27B-A3B-Coder` (ManniX-ITA, Dec 16) is **Qwen4-35B-A3B with 64/256 routed experts pruned**, not the official 27B; GGUF by mradermacher et al. (IQ4_XS 27.2GB / IQ2_XXS 20.6GB). More same-name GGUFs updated Dec 21, all in the pruned lineage | 🟡 | [HF model card](https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder) |
| **Dec 20** | At the Amsterdam event, Qwen research scientist Guo Xudong relayed the CTO's line that the **full Qwen4 family launches next week** (27B said to arrive alongside); Qoder teased "a new friend next week"; community spotted a `qwen4-omni-120b-think` pre-embedded config in qwen-code. On-stage relay / community dig only, no official announcement yet | 🟡 | WeChat Channels 「算力炼丹炉」 event relay |
| **Dec 20** | Independent code-level review (Low VRAM Lab): dense Qwen4 27B support already in transformers / llama.cpp / SGLang; a removed Intel PR (merged Oct 23) ran real FP8/INT4 weights on 2× Arc Pro B70 with 4-draft MTP and wrote QSA kernels but had no QSA weights; a tiny 20-question GSM8K check on an old candidate scored 13/20 FP8, 14/20 INT4 (vs 18–19 Flash-Next) — author warns the sample says nothing about final quality; also notes HF `Qwen4-27B-A3B-*` repos are pruned 35B models or placeholders | 🟡 | [dev.to](https://dev.to/lowvramlab_official/qwen-4-27b-before-release-read-from-the-code-3bo8) |
| **Dec 18** | When asked about `qwen4-air`, leaker shaun said he has information on **Flash** but is unsure about Air; separately said 27B is still training and teased a 300–400B coding-specialized model. No official word; the Air↔Flash relation remains unresolved | 🟡 | [Zhixing/Xiang via NetEase](https://www.163.com/dy/article/LEEI00LJ0556KHRQ.html) |
| **Dec 9** | Unannounced model `qwen4-air` appeared in QwenLM/open-computer-use PR #9 (0.30.0, merged): OPCBench macOS 57/100 paired, R2 score 80.47; already used internally since 0.29.0. **Whether it is Flash's codename is community speculation only** — no official announcement | 🟢 | [PR #9](https://github.com/QwenLM/open-computer-use/pull/9) |
| **Dec 4** | HF blog "Welcome Qwen 4" focuses on on-device; no Flash specs, date or license | 🟢 | [HF Blog](https://huggingface.co/blog/qwen4) |
| **Dec 3** | Qwen4-35B-A3B open weights: Apache-2.0 / 1M context / 256 experts + MTP, broad day-one support | 🟢 | [QQ News](https://news.qq.com/rain/a/20261204A0CG0F00) |
| **Nov 26** | Third-party review: no official Flash model ID or pricing; Early leaderboard entry is not a product | 🟡 | [KoalaAPI](https://api.koalaapi.com/blog/qwen4-flash-api-preview-developer-readiness) |
| **Nov 16** | Qwen4-Max released: 2.4T / 71B active / 1M / QSA, API-only; smaller models promised | 🟢 | Official |
| **Nov 11** | Qwen4-Max preview landed on Token Plan; Flash not included | 🟢 | Official |
| **Nov 8** | `Qwen4-Flash-Early` appeared on GameFeel Bench at 49.9 (third-party early test) | 🟡 | [DataLearner](https://www.datalearner.com/ai-models/pretrained-models/qwen4-flash) |
| **Oct 28** | Qwen Code PR #15762: 1M context fallback for `qwen4` IDs; author notes no real endpoint validation | 🟢 | [GitHub](https://github.com/QwenLM/QwenCode) |
| **Sep 22** | Apsara Conference announced four tiers: Max / Plus / **Flash** / 27B | 🟢 | Official |
| **Aug 26** | Qwen3.8-Flash-Next open-sourced as the official Qwen4 architecture preview: 125B + 51B n-gram / 6B active / 256K→1M | 🟢 | [Qwen Blog](https://qwen.ai/blog?id=qwen3.8-flash-next) |

</details>

---

## 📊 Expected specs: previous vs Qwen4 Flash

![Specs light](./archive/assets/qwen4-spec-compare.svg#gh-light-mode-only)
![Specs dark](./archive/assets/qwen4-spec-compare-dark.svg#gh-dark-mode-only)

🟢 Previous-gen specs come from Qwen's official blog; 🟡 architectural expectations follow the official "Flash-Next is a Qwen4 architecture preview" framing; ⚫ parameter count, activation, price and dates are **officially blank** — no number guessing here.

---

## 🧭 Family lineup: where Flash sits

![Lineup light](./archive/assets/qwen4-family-lineup.svg#gh-light-mode-only)
![Lineup dark](./archive/assets/qwen4-family-lineup-dark.svg#gh-dark-mode-only)

**Important**: `Qwen4-35B-A3B`, open-sourced on Dec 3, is the first open-weight Qwen4 model — but it is the 35B-A3B tier, **not Flash**. Flash still has no official model card.

---

## 🧩 Open-model peers: who to compare against before Qwen4 lands

> Two models open-weighted on Dec 17–18 fill the 27B and Flash reference slots. Full specs / quantization / hardware / sources in the **[peers page](./archive/alternatives.md)** ([简体中文](./archive/alternatives.zh.md)).

| Slot | Model | One-line spec | Official key scores (own protocols, 🟢 vendor-reported) | Local bar | Relation to Qwen4 |
|---|---|---|---|---|---|
| **27B / 30B dense local** | **Muse Glimmer 1.5-30B** (Meta, Dec 18, Apache-2.0) | ~29.6B dense + vision encoder, 1M+, text / image / video | AA v5.0.2 34; DeepSWE 74.1; TB 4.1 34.9; FrontierCode 26.2; AutomationBench 65.0 | INT4 QAT + 1M KV ≈22.1 GiB → 24GB runs 512K (1M needs vision offload); 24GB best tier UD-Q5_K_XL 21.78GB | **Matches the Qwen4-27B usage slot**: same-class dense, long context, multimodal; closest local stand-in and score reference (not a prediction) |
| **Flash / large sparse MoE** | **Mistral 5 Nano 95B-A7B** (Mistral × NVIDIA, Dec 17, modified-MIT ecosystem license, non-Apache) | 95.2B total / 6.7B active MoE, 1M, text + image | AA v5.0.2 35.7 (Ollama copy says 35.6); AutomationBench 70.2; TB 4.1 32.8; FrontierCode 28.2 | Full residency ~55.4 GiB (96GB card 266.3 tok/s); 24GB needs expert cache + RAM (3090 108.2 / 4090 112.2); Ollama 53–54GB | **A route reference for Qwen4 Flash**: large total / small active + 1M context; but not plug-and-play in a single 24GB card |

- **MIT-licensed Flash-tier peer**: on Dec 24 Ant open-weighted `Ling-3.3-flash` (560B-A25B, 1M, text + image, MIT; 8×H200 for native 1M) — see section 7 of the [peers page](./archive/alternatives.md).
- **New Flash-tier reference**: on Dec 24 Tencent open-weighted `Hy4.1-flash` (220B-A12B, 1M, INT4 + GGUF; Tencent Hy License) — see section 6 of the [peers page](./archive/alternatives.md).
- **Qwen4 ecosystem is growing**: on Dec 22 APUS AI open-weighted `Reflex4-10M` (built on Qwen4-35B-A3B, Apache-2.0, 10M context; 69.9% #1 on 6 long-context benchmarks) — see section 5 of the [peers page](./archive/alternatives.md).
- **Try in one command**: Ollama now hosts `ollama run muse-glimmer-1.5` (19GB, 1M, text+image; Dec 20) and `ollama run mistral-5-nano` (53–54GB, 1M; Dec 21); sibling `mistral-5-flash` (232–234GB) is listed too.
- Larger peers **Mistral 5 Flash 422B-A24B** (422.1B / 24.1B active, AA 40.4, 1M), **INTELLECT-4** (284B-A13B, MIT, 1M, based on DeepSeek-V4-Flash) and **NVIDIA Cascade-3-30B-A3B** are also covered in the [peers page](./archive/alternatives.md).
- ⚠ All numbers are cross-publisher, own-harness vendor reports — **not predictions for Qwen4-27B / Flash and not an absolute leaderboard**. Full quant × hardware × engine matrices live in the sister benchmark repos (links in the peers page).

---

## 🆕 New models & local-quality briefing (Dec 22 → Jan 1)

> Complements the peers tables above: **recent model releases** plus **quantization / engine advances that directly improve local quality**. All numbers come from first-party model cards / official docs or explicitly labeled third-party leaderboards — **never extrapolated as Qwen4-27B / Flash predictions**.

### A. Recent new models

| Model / date | Specs & license | Key scores (own protocols) | Local availability | Source |
|---|---|---|---|---|
| **Kimi K3.2 Flash** (Dec 22 · Moonshot AI · 🟡 weights pending) | First Flash-tier release; 1.05M context, text / image / video; API ¥2 / ¥8 per 1M tokens ($0.30 / $1.20) | Vendor TB 4.1 60.6%, APEX-Agents 76.2%; AA Intelligence 44 / Coding 47; top-5 Arena WebDev | Publisher promised "open weights in the coming weeks"; as of Jan 1 HF `moonshotai` still has no repo → **not locally deployable yet**; optimized for Ascend 950DT / Zhenwu M890 | [Peers watch](./archive/alternatives.md) · [AA mirror](https://arena.atease.dev/aa/) |
| **Xing4.1-Flash** (Dec 30 · China Telecom XingChen AGI · 🟢 open-weighted) | 285B total / 17B active sparse MoE, 1M, **Apache-2.0**; trained on 8,192 Ascend 910C + MindSpore; MLA + DSA + IndexShare (Top-K index shared every 4 layers, −75% indexer executions) | AA Intelligence 33; vendor SWE-Bench ProMax 65.6 (vs DeepSeek-V4.1-Flash-1017 45 in same table) | PyTorch safetensors / MindSpore, loadable via Transformers / vLLM / SGLang; BF16 needs ~8×80GB → **Flash-tier open reference, not consumer single-GPU**; early community GGUF / NVFP4 builds exist | [Official HF](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) |

### B. Local quantization & runtime quality

| Advance / date | Core improvement | Key first-party measurements | What it means for you | Source |
|---|---|---|---|---|
| **Unsloth Dynamic v3.5 (UD3.5)** (released Dec 28 / updated Dec 29 · 🟢) | First on `unsloth/Qwen4-35B-A3B-GGUF`; new imatrix (out-of-sample agentic coding / reasoning + 10+ languages chat, instruction, JSON); 10–20% shorter thinking, closest to FP8 | At equal 16–19GB size, KLD is 11–23% lower than GSQ-RCO; UD-IQ2_XS 12.5GB retains **93.35%** of FP8, UD-Q2_K_XL 15.7GB **95.06%** (DeepSWE 64.60% vs FP8 65.49%), UD-IQ3_S 17.9GB **96.08%**, UD-Q4_K_XL 24.5GB **97.08%**, UD-Q8_K_XL 39.9GB **98.45%** | Near-full Qwen4 even in the 16GB RAM class; UD-Q5_K_S / Q5_K_M / Q6_K_XL not refreshed in this wave | [Unsloth docs](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/unsloth-dynamic-3.5-ggufs) · [HF weights](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **Engram SSD offload + built-in MTP + faster engine** (Dec 28–30 · 🟢) | Engram (n-gram table) can be offloaded to SSD to cut RAM/VRAM; MTP built into every quant; Unsloth Desktop automates offload | 3-bit GGUF runs on **18GB RAM**; RTX 5090 + UD-Q4_K_XL hits **400–450 tok/s** via Unsloth Desktop / `unsloth run` (vs 150–250 per task on high-throughput vLLM) | The practical bar for running Qwen4-35B-A3B while waiting for 27B / Flash drops sharply | [HF card](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **PolyStrata multi-engine local runner** (updated Dec 31 · MIT · 🟢) | C++, 3,369★; one front end covering Qwen4-35B-A3B / Muse-Glimmer-1.5-30B / Qwen3.8-Flash-Next / Hy4-Flash / GLM 5.3 Flash / DeepSeek V4 Flash; integrates UD3.5 GGUF, DFlash2 / DBlaze-FT, optional `--basinkv` / `--kv-block-cache` | Windows / Linux CUDA & HIP + macOS Metal, one-click install, local OpenAI/Anthropic API | Compare multiple stand-ins without rebuilding a runtime for every model | [GitHub](https://github.com/simplexai-labs/PolyStrata) |
| **27B-class edge NPU multi-concurrency** (Dec 31 · 🟢) | AXERA `Qwen3.8-27B-AX8860-llama.cpp`: MXFP4 main 14.8GB + DFlash2 drafter 1.92GiB + vision encoder, 16-way adaptive speculative decoding | Vendor reports up to 575.0 tok/s aggregated (math) / 468.3 (composite peak) / 243.1 (mixed) at 16 concurrent streams | Reference for 27B-class NPU concurrency; specific to AX8860, not a general GPU result | [ModelScope](https://modelscope.cn/models/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp) |
| **UD quants now cover Muse / Nano peers** (Dec 19–21 · 🟢) | `unsloth/Muse-Glimmer-1.5-30B-GGUF`, `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` plus bnb-4bit builds | Per-tier Top-1 / speed matrices in the Muse / Nano sister benchmark repos | Both the 27B and Flash stand-in slots have consistent UD quant ladders ready to run | [Muse GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF) · [Nano GGUF](https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF) |

### C. Small-footprint local stand-ins (24GB single GPU / 16–18GB RAM)

> For "small weights, strong local quality": all entries below are **open-weighted** 27B / 30B / 35B-class models that fit on a single 24GB card or 16–18GB memory device. Speeds come from their own conditions (RTX 4090 32K-context cross-comparison / vendor measurements / modeled estimates) — **different protocols, not an absolute leaderboard**.

| Model & recommended tier | Weight size / hardware | Speed (own conditions) | License & role | Source |
|---|---|---|---|---|
| **Muse Glimmer 1.5-30B** (UD GGUF Q5_K_M / INT4 QAT) | ~18–22 GiB; 24GB runs 512K (1M needs vision offload); Ollama 19GB | ~43–45 tok/s (4090, 24GB cross-comp); 4090 llama.cpp Q4_K + DFlash-2 190–222 tok/s (own condition) | Apache-2.0 · 30B dense, 1M+ text/image/video, **closest 27B usage stand-in** | [Sister repo](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks) · [24GB cross-comp](https://studiotvai.com/best-llms-for/24gb-vram) |
| **Qwen4-35B-A3B** (UD3.5 UD-Q2_K_XL / IQ4_XS) | 15.7GB (UD-Q2_K_XL, excl. Engram) / ~21GB 4-bit (Engram 11.1 GiB SSD-offloadable) | RTX 5090 400–450 tok/s (UD3.5 + Unsloth Desktop); 4090 ~134–146 tok/s (IQ4_XS, 24GB cross-comp) | Apache-2.0 · same-architecture first open tier, not 27B / Flash | [UD3.5 docs](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/unsloth-dynamic-3.5-ggufs) |
| **Qwen3.8-27B** (Q5_K_M / MXFP4 14.8GB) | ~18GB (Q5_K_M); 14.8GB MXFP4 (AX8860 NPU package) | ~41 tok/s (4090, 24GB cross-comp); up to 575 tok/s aggregated at 16 streams (AX8860 NPU) | Apache-2.0 · previous-gen 27B dense, best coding pick in the cross-comp | [24GB cross-comp](https://studiotvai.com/best-llms-for/24gb-vram) · [ModelScope](https://modelscope.cn/models/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp) |
| **Gemma 4 26B-A4B** (UD-Q5_K_M / UD GGUF) | ~16GB | ~142 tok/s (4090, 24GB cross-comp) / ~168 tok/s (aiunzipped Q4 estimate) | Apache-2.0 · 26B MoE / 4B active, speed & math standout | [24GB cross-comp](https://studiotvai.com/best-llms-for/24gb-vram) |
| **Inkling-2-Mini** (UD GGUF Q5_K_M) | ~16GB (fits 24GB Mac / 16.8GB usable tier) | ~102 tok/s (4090, 24GB cross-comp) / ~199 tok/s (aiunzipped Q4 estimate) | Apache-2.0 · 26B MoE / 3.4B active, strong Apple-memory choice | [aiunzipped](https://aiunzipped.com/models/best/macbook-air-24gb) |
| **GLM-4.7-Flash 31B-A3.6B** / **Nemotron 3.5 Lightning 30B-A3B** | Q4_K_M / IQ4_XS, 24GB single GPU | ~161 / ~184 tok/s (4090, 24GB cross-comp) | Low-activation MoE · low-bar Flash-route references | [24GB cross-comp](https://studiotvai.com/best-llms-for/24gb-vram) |
| 🟡 **Jan 1 early low-bit leads** (no independent quality data) | `QUASAR-QAT` Nano 95B-A7B MLX 2/3/4-bit (3-bit ~49GB, Apple unified memory); `Scientist42` Qwen4-35B-A3B DFlash2-OPD Q4_K_M GGUF | No independent reproduction yet | Watch only, not recommended tiers | [QUASAR 3-bit](https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit) |

---

## 📈 Release progress

![Timeline light](./archive/assets/qwen4-timeline-bar.svg#gh-light-mode-only)
![Timeline dark](./archive/assets/qwen4-timeline-bar-dark.svg#gh-dark-mode-only)

---

## 💾 Local deployment ledger

![VRAM light](./archive/assets/qwen4-vram-ledger.svg#gh-light-mode-only)
![VRAM dark](./archive/assets/qwen4-vram-ledger-dark.svg#gh-dark-mode-only)

The previous Qwen3.8-Flash-Next was measured on an **RTX 5090 Laptop 24GB + 63.4GB RAM**: IQ1_S dual lane at 104.8 tok/s each, 15.9 GiB expert cache in VRAM, 15.2 GiB pinned RAM and zero SSD expert reads. New Flash specs are unknown — **this ledger must be recomputed when weights land**. All historical numbers remain in the [benchmark archive](./archive/docs/qwen3.8-flash-next-benchmark-archive.en.md).

---

## ⚔️ Benchmark handover

![Bench light](./archive/assets/qwen4-bench-duel.svg#gh-light-mode-only)
![Bench dark](./archive/assets/qwen4-bench-duel-dark.svg#gh-dark-mode-only)

Vendor-reported results: 35B-A3B beats the 125B / 6B-active Flash-Next on 6 of 12 core benchmarks. These are **vendor numbers**, not local measurements — useful for the direction of the low-activation design, not convertible to local tok/s.

---

## 🧪 Evidence tiers

![Evidence light](./archive/assets/qwen4-evidence-tiers.svg#gh-light-mode-only)
![Evidence dark](./archive/assets/qwen4-evidence-tiers-dark.svg#gh-dark-mode-only)

---

## 🎯 Watch sources (real IDs and weights only appear here)

| Priority | Source | Where | Watch for |
|:---:|---|---|---|
| 1️⃣ | Hugging Face @Qwen | `huggingface.co/Qwen` | model card, weights, license |
| 2️⃣ | ModelScope | `modelscope.cn/organization/Qwen` | CN mirror, first drop |
| 3️⃣ | Alibaba Model Studio | `help.aliyun.com` model list | `qwen4-flash` model ID |
| 4️⃣ | Qwen Code | `github.com/QwenLM` | client-side `qwen4-flash` PRs |
| 5️⃣ | Qwen blog | `qwen.ai/blog` | official specs and dates |

⚠️ **Avoid**: Runware labels `Qwen4-Flash` "Released 16 Nov 2026" while the same page still says Coming soon with no price or quota; `Qwen4-Flash-Early` is only a third-party benchmark tag, **neither is a release**.

---

## 📚 Docs

- [Project summary](./archive/docs/project-summary.md) · [AI handoff guide](./archive/docs/ai-handoff.md)
- [Evidence log](./archive/docs/qwen4-evidence-log.md) · [Spec derivation](./archive/docs/qwen4-spec-expectations.md)
- [Qwen3.8-Flash-Next benchmark archive](./archive/docs/qwen3.8-flash-next-benchmark-archive.en.md) (full original 5090 measurements) · [中文](./archive/docs/qwen3.8-flash-next-benchmark-archive.md)
- [Peers: Muse Glimmer 1.5-30B / Mistral 5 Nano 95B / other new open models](./archive/alternatives.md) ([简体中文](./archive/alternatives.zh.md))
- [Full iteration history (Sep–Nov 2026)](./archive/docs/history-legacy.md) · [Raw results](./archive/results/README.md)

---

> **Disclaimer**: aggregates public information; no certainty is claimed about an unreleased model. Every expectation carries an evidence grade — do not make hardware purchasing decisions before official weights.

- Sister repos: [qwen4-35b-a3b-benchmarks](https://github.com/lifeidle/qwen4-35b-a3b-benchmarks) · [mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks) · [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks) · [llm-quant-benchmarks](https://github.com/lifeidle/llm-quant-benchmarks) · [qwen4-27b-flash-air-forecast](https://github.com/lifeidle/qwen4-27b-flash-air-forecast)
