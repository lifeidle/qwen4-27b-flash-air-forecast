# Qwen4-27B Forecast

> Tracking the latest public clues and expected performance of Qwen4-27B · switching to benchmarks once weights drop
> Stage: **watching** · Updated 2027-01-02 · [简体中文](./README.zh.md) · [Previous-gen archive](./archive/docs/qwen3.8-benchmark-archive.en.md)

---

## 🔴 Latest news (newest first)

![News grid light](./archive/assets/qwen4-news-grid.svg#gh-light-mode-only)
![News grid dark](./archive/assets/qwen4-news-grid-dark.svg#gh-dark-mode-only)

> Blue cards are alternatives / Qwen4-ecosystem derivatives (Ant Ling-3.3-flash and Tencent Hy4.1 Flash on 12-24 as Flash-tier references; APUS Reflex4-10M on 12-22, built on 35B-A3B, not 27B; Muse Glimmer 1.5-30B on 12-18 as the same-class 27B stand-in; Mistral 5 Nano 95B on 12-17 as a Flash-tier reference), slotted into the timeline on their release dates; vendor-reported scores, direction only, not 27B predictions — details in the [peers page](../alternatives.md).

**Current assessment (Jan 2)**: code support is fully in place (transformers v5.26.0); **only the weights are missing**. On Dec 20 at the Amsterdam event, Qwen research scientist Guo Xudong relayed the CTO's line that **Qwen4-27B is expected to launch next week** together with the full Qwen4 family (🟡 on-stage relay; still no official announcement, no HF weights). On Dec 18 leaker shaun said **27B is still training, and whether it ships depends on RL progress**, and that 27B **does not use Engram** and denied a Loop architecture — consistent with the dense GDN+QSA architecture in the Dec 3 code. While waiting, a same-class 30B dense model is available as a reference (see "Same-class reference" below).
Jan 2 recheck: HF @Qwen still shows only 35B-A3B / FP8, no `qwen4-27b`; the Dec 20 on-stage relay remains unfulfilled and no official date has been given. See Avoid below for the "fake 27B" lineages, the UD3.5 table above, and the [root small-footprint brief](../../README.md) for 24GB / 16–18GB stand-ins.
Other new open-weight models — APUS Reflex4-10M (derived from Qwen4-35B-A3B, not 27B), Tencent Hy4.1 Flash and Ant Ling-3.3-flash (both Flash-tier references, not 27B peers) — are covered in the [peers page](../alternatives.md).

<details><summary>Full news list with source links (click to expand)</summary>

| Time | News | Grade | Source |
|---|---|:---:|---|
| **Jan 2** | Recheck: HF @Qwen still shows only `Qwen4-35B-A3B` / FP8, still no `qwen4-27b` weights or entry; no official announcement, Dec 20 on-stage relay unfulfilled | 🟢 | [HF @Qwen](https://huggingface.co/Qwen) |
| **Jan 1** | Third-party 24GB cross-comparison (updated Jan 1) and early low-bit leads: Muse Glimmer 1.5-30B Q5_K_M ~43–45 tok/s leads, Gemma 4 26B-A4B UD-Q5_K_M ~142 tok/s, Qwen3.8-27B Q5_K_M ~41 tok/s, Qwen4-35B-A3B IQ4_XS ~134–146 tok/s; `QUASAR-QAT` Nano 95B-A7B MLX 2/3/4-bit and DFlash2-OPD GGUF watch-only — see [root table C](../../README.md) | 🟡 | [24GB cross-comp](https://studiotvai.com/best-llms-for/24gb-vram) |
| **Dec 30** | `GameAsset-dev/Qwen4-27B-A3B-REAP-NVFP4-QAT` (created Dec 29 22:35 UTC): REAP-pruned `Qwen/Qwen4-35B-A3B` + NVFP4 QAT (`modelopt` 4-bit on the 40-layer MoE experts only; shared experts / vision / MTP unquantized), targeting Blackwell / DGX Spark / GB10 and Infernix / vLLM / SGLang; repo ~97.7GB (not runtime VRAM), Apache-2.0 — not official 27B; 404 / delisted on Jan 1 recheck | 🟢 | HF (delisted) |
| **Dec 30** | **China Telecom open-weights Xing4.1-Flash** (Flash-tier reference, not 27B): 285B-A17B sparse MoE, 1M, Apache-2.0; AA Intelligence 33, SWE-Bench ProMax 65.6; BF16 ~8×80GB | 🟢 | [Official HF](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) |
| **Dec 28** | **Unsloth Dynamic v3.5 (UD3.5)**: new imatrix + dynamic layer quant for Qwen4-35B-A3B GGUF, 10–20% shorter thinking; UD-Q2_K_XL 15.7GB retains 95.06% of FP8, UD-Q4_K_XL 24.5GB 97.08%; Engram SSD offload enables 3-bit on 18GB RAM, 400–450 tok/s on RTX 5090 | 🟢 | [Unsloth docs](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/unsloth-dynamic-3.5-ggufs) |
| **Dec 27** | Second lineage of "fake 27B": `InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition` has `base_model: Qwen/Qwen3.8-27B` while its config declares `Qwen4ForConditionalGeneration`, advertised as 12GB/1M via a proprietary `.g8d` (~16.9GB) plus an external `engram_coding_1.9g.bin`; license `apache2-invram-binary` | 🟢 | [HF model card](https://huggingface.co/InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition) |
| **Dec 24** | 35B-pruning lineage extended: `ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF` re-quantizes the pruned Coder to ternary QAD (PTQ1_0 / PQ2_0, ~20.7GB main weights plus ngram / vision splits, updated Dec 27); `mlx-community/Qwen4-35B-A3B-OptiQ-4bit-REAP-27B` is the MLX-side REAP prune — both derivatives, not official 27B | 🟢 | [Ternary GGUF](https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF) · [MLX REAP-27B](https://huggingface.co/mlx-community/Qwen4-35B-A3B-OptiQ-4bit-REAP-27B) |
| **Dec 24** | Ant Ling-3.3-flash 560B-A25B open-weighted (Flash-tier reference, not a 27B peer): 1M, text + image, MIT; 8×H200 for native 1M | 🟢 | [HF](https://huggingface.co/inclusionAI/Ling-3.3-flash) · [peers page](../alternatives.md) |
| **Dec 24** | Tencent Hy4.1 Flash 220B-A12B open-weighted (Flash-tier reference, not a 27B peer): 1M, INT4 + GGUF, Tencent Hy License | 🟢 | [HF](https://huggingface.co/tencent/Hy4.1-flash) · [peers page](../alternatives.md) |
| **Dec 22** | APUS Reflex4-10M open-weighted (built on Qwen4-35B-A3B, **not 27B**): 35B-A3B · 10M context · 69.9% #1 on 6 long-context benchmarks · Apache-2.0 | 🟢 | [HF model card](https://huggingface.co/apus-ailab/APUS-Reflex4-10M) · [peers page](../alternatives.md) |
| **Dec 21** | `Qwen4-27B-A3B-Coder`: 35B-A3B with 64/256 experts pruned, not the official 27B; new Dec 21 GGUFs are in the same pruned lineage | 🟡 | [HF model card](https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder) |
| **Dec 20** | At the Amsterdam event, Qwen research scientist Guo Xudong relayed that **Qwen4-27B is expected to launch next week** together with the rest of the Qwen4 family; official channels remain silent and HF still has no weights | 🟡 | WeChat Channels 「算力炼丹炉」 event relay |
| **Dec 20** | Independent code-level review (Low VRAM Lab, unofficial): dense Qwen4 27B support already in transformers / llama.cpp / SGLang; a removed Intel PR (merged Oct 23) ran real FP8/INT4 weights on 2× Arc Pro B70 with 4-draft MTP and wrote QSA kernels (no QSA weights); a tiny 20-question GSM8K check on an old candidate scored 13/20 FP8, 14/20 INT4 (vs 18–19 Flash-Next) — author warns the sample says nothing about final quality; also warns HF `Qwen4-27B-A3B-*` repos are pruned 35B models or placeholders | 🟡 | [dev.to](https://dev.to/lowvramlab_official/qwen-4-27b-before-release-read-from-the-code-3bo8) |
| **Dec 18** | Leaker shaun: Qwen4-27B **still in training**, release depends on reinforcement-learning progress; separately said 27B **does not use Engram** and denied Loop architecture; also teased a 300–400B coding-specialized open model (possibly `qwen4-coder-plus`, hinted in Qwen Code repo Oct 28) — not an official statement; architecture aligns with Dec 3 transformers code, no date | 🟡 | [Zhixing/Xiang calls via NetEase](https://www.163.com/dy/article/LEEI00LJ0556KHRQ.html) |
| **Dec 10** | r/LocalLLaMA thread (405+ upvotes); community speculates Air sits below Flash / is an internal codename — **no official basis**, no numeric extrapolation | 🟡 | [MindPattern](https://mindpattern.ai/f/38225) |
| **Dec 9** | QwenLM/open-computer-use PR #9 (v0.30.0, merged) first shows unannounced `qwen4-air`: OPCBench macOS 100 tasks, 57/100 paired, R2 score 80.47 (gpt-6.1-sol 84.74 / deepseek-v4.1-flash 71.72 same-run); internal testing since 0.29.0; no weights/params/announcement; PR #10/#11 no longer mention it | 🟢 | [PR #9](https://github.com/QwenLM/open-computer-use/pull/9) · [diff](https://github.com/QwenLM/open-computer-use/pull/9/files) |
| **Dec 4, 13:30** | 35B-A3B specs: 256 experts / index 25 / 1/6 cost / 18GB runnable; first open model was 35B, not 27B | 🟢 | [Zhidongxi](https://news.qq.com/rain/a/20261204A0925T00) |
| **Dec 4** | HF blog "Welcome Qwen 4" on-device; no 27B / params / license / dates | 🟢 | [HF Blog](https://huggingface.co/blog/qwen4) |
| **Dec 4** | Transformers v5.26.0, Qwen4 stable, example `Qwen/Qwen4-27B` | 🟢 | [Releases](https://github.com/huggingface/transformers/releases) |
| **Dec 3** | PR #51678 merged, +6977 lines, two new model classes | 🟢 | [PR](https://github.com/huggingface/transformers/pull/51678) |
| **Dec 1** | Three variants in OpenVINO/SGLang/ROCm; 27B INT4 tested on Arc Pro B70 | 🟡 | [AlexTech](https://www.alextech.ai/en/news/qwen4-spotted-in-three-variants-across-openvino-sglang-and-rocm) |
| **Nov 29** | X claim "Loop Transformer" — fact-check rejected | 🔴 | [BestHub](https://besthub.dev/articles/qwen4-27b-loop-transformer-claim-fact-checking-the-viral-tweet-against-inkling-2-mini-7774071e017e) |
| **Nov 26** | HF Rickroll page, 52 squat repos, zero real weights | 🔴 | [Toutiao](https://www.toutiao.com/article/7712380299459494410) |
| **Nov 16** | Qwen4-Max, 2.4T/71B, API-only | 🟢 | Official |
| **Oct 26** | Intel kernel PR #22 leaked arch clues, deleted | 🟡 | [Huxiu](https://www.huxiu.com/article/4900440.html) |
| **Sep 22** | Apsara Conference, 27B listed as open-weight | 🟢 | Official |

</details>

---

## 📊 Expected specs: previous vs Qwen4-27B

![Specs light](./archive/assets/qwen4-spec-compare.svg#gh-light-mode-only)
![Specs dark](./archive/assets/qwen4-spec-compare-dark.svg#gh-dark-mode-only)

🟢 multimodal from official transformers docs; 🟡 arch clues from Intel PR #22 (which states no QSA weights, no end-to-end validation); 🔴 context and license are extrapolations.

---

## 📈 Release progress

![Progress light](./archive/assets/qwen4-timeline-bar.svg#gh-light-mode-only)
![Progress dark](./archive/assets/qwen4-timeline-bar-dark.svg#gh-dark-mode-only)

---

## 💾 VRAM estimate

![VRAM light](./archive/assets/qwen4-vram-bars.svg#gh-light-mode-only)
![VRAM dark](./archive/assets/qwen4-vram-bars-dark.svg#gh-dark-mode-only)

**Kernel clue** (Intel PR #22, 8×B70, 32K input): TP2 FP8 first-token latency 37.41s → 21.84s (-42%). Kernel optimization data, **not model quality**.

---

## 🧩 Same-class reference: Muse Glimmer 1.5-30B (30B dense local tier)

> Open-weighted by Meta on Dec 18, 2026 under Apache-2.0; sits in the same ~30B dense local multimodal slot as Qwen4-27B. Full specs / quantization / hardware data in the [peers page](../alternatives.md) ([简体中文](../alternatives.zh.md)); per-run matrix in [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks).

- **Why it matters for 27B**: ~29.6B dense (incl. ~1.8B vision encoder) + Perception Encoder, 1M+ context, text / image / video input — the closest local stand-in before Qwen4-27B weights land, and a same-class score reference ceiling.
- **Official scores (Meta official same-protocol 5-model table, xhigh, 🟢 vendor-reported)**: AA v5.0.2 **34**; DeepSWE v1.1 74.1; Terminal-Bench 4.1 34.9; FrontierCode 26.2; AutomationBench 65.0; AA-Briefcase 1547 Elo; HLE 24.7; output 66.2K tokens/task (68% fewer than Qwen4-35B-A3B); best on 15 of 17 table items (not independently reproduced).
- **Local bar**: official INT4 QAT weights + 1M KV ≈22.1 GiB (plus 2.5–3.5 GiB compute buffers) → a 24GB card runs 512K, 1M needs the vision encoder offloaded to CPU; 32GB runs full-1M NVFP4; official GGUF Q4_K 17.4GB; Unsloth UD 13 tiers 10.74–29.61GB, best within 24GB is UD-Q5_K_XL 21.78GB (Top-1 97.49%).
- **Hands-on path (Dec 20)**: Ollama now hosts `ollama run muse-glimmer-1.5` — default 19GB (4-bit), 1M context, text + image; its page states it runs on a 24GB GPU / 32GB Mac with tool calling and low / medium / high / xhigh reasoning effort.
- **Representative speed (own conditions)**: RTX 4090 llama.cpp Q4_K + DFlash-2 code 190–222 tok/s; RTX 5090 32GB vLLM NVFP4 full-1M reasoning 341–376 tok/s; M5 Max muse-inference 55.6 tok/s @128 (official).
- ⚠ **Not Qwen4-27B**: these scores are not a prediction for 27B. Flash-side large-MoE references (Mistral 5 Nano 95B / Mistral 5 Flash 422B / INTELLECT-4 / Cascade-3) are in the [root peers page](../alternatives.md).

### Local quantization quality briefing: Unsloth Dynamic v3.5 (Dec 28, 🟢)

While waiting for 27B, the already-open Qwen4-35B-A3B gained much better low-size fidelity via UD3.5; see the [root briefing tables](../../README.md) for new models and runtimes:

| UD3.5 tier (excl. Engram) | Size | FP8 recovery | DeepSWE v1.1 | KLD (32K) |
|---|---:|---:|---:|---:|
| Official FP8 (baseline) | — | 100.00% | 65.49 | — |
| UD-Q2_K_XL | 15.7 GB | 95.06% | 64.60 | 0.0271 |
| UD-IQ3_S | 17.9 GB | 96.08% | 65.49 | 0.0181 |
| UD-Q4_K_XL | 24.5 GB | 97.08% | 64.52 | 0.0096 |
| UD-Q8_K_XL | 39.9 GB | 98.45% | 65.59 | 0.0055 |

New imatrix + 10–20% shorter thinking; Engram (n-gram table) offload to SSD lets a 3-bit GGUF run on **18GB RAM**, with MTP built into every quant; RTX 5090 + UD-Q4_K_XL reaches **400–450 tok/s** in Unsloth Desktop. PolyStrata (updated Dec 31) integrates UD3.5 and DFlash2 so Qwen4 / Muse / Hy4-Flash can be compared in one front end.

---

## 🎯 Watch sources (real weights only appear here)

| Priority | Source | Where | Watch for |
|:---:|---|---|---|
| 1️⃣ | Hugging Face @Qwen | `huggingface.co/Qwen` | model card, weights, license |
| 2️⃣ | ModelScope | `modelscope.cn/organization/Qwen` | CN mirror, first drop |
| 3️⃣ | GitHub transformers | `github.com/huggingface/transformers` | new PRs, releases |
| 4️⃣ | Qwen blog | `qwenlm.github.io/blog` | official announcements |
| 5️⃣ | r/LocalLLaMA | — | community leads (verify) |

⚠️ **Avoid**: 52 squat repos on HF, zero real weights; "Qwen4-27B-Preview" is a Rickroll (all scores 99.9). On Dec 20, `Qwen4-27B-A3B-*` repos (e.g. DRYGLYPH, ManniX-ITA, Nitrals-Quants) also appeared — pruned 35B-A3B models or placeholders, **not the official 27B**. The Dec 21 `Qwen4-27B-A3B-Coder` (ManniX-ITA) states it explicitly on its card: a coding-tuned derivative of 35B-A3B with 64/256 routed experts removed (48.6B params); the Dec 24 ternary QAD and MLX REAP-27B builds plus the Dec 30 `GameAsset-dev/Qwen4-27B-A3B-REAP-NVFP4-QAT` (REAP prune + NVFP4 QAT for Blackwell / DGX Spark / GB10; 404 / delisted by the Jan 1 recheck) belong to the same pruning lineage, **not the official 27B**. A second lineage appeared on Dec 27: `InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition` declares `base_model: Qwen/Qwen3.8-27B` (previous generation) while its `config.json` says `Qwen4ForConditionalGeneration`, advertised as 12GB/1M via a proprietary `.g8d` file plus an external `engram_coding_1.9g.bin` — **neither official 27B nor a 35B prune**. Official weights will only come from `huggingface.co/Qwen`.

---

## 📚 Docs

- [Evidence log](./archive/docs/qwen4-evidence-log.md) · [Spec derivation](./archive/docs/qwen4-spec-expectations.md)
- [Peers: Muse Glimmer 1.5-30B (30B dense) and Mistral 5 Nano 95B (Flash reference)](../alternatives.md) ([简体中文](../alternatives.zh.md))
- [Qwen3.8-27B benchmark archive](./archive/docs/qwen3.8-benchmark-archive.en.md) (338 lines) · [中文](./archive/docs/qwen3.8-benchmark-archive.md)

---

> **Disclaimer**: aggregates public information; no certainty claimed about an unreleased model. All expectations carry evidence grades — do not make procurement decisions before official weights.
