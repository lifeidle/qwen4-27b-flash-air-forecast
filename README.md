# Qwen4 27B / Flash / Air Forecast

> Tracking the latest public leads on the unreleased **Qwen4-27B / Flash / Air** tiers · switches to measured results once weights land
> Status: **watch** · Updated 2026-12-26 · [简体中文](./README.zh.md) · Merged from `qwen4-27b-forecast` + `qwen4-flash-air-forecast`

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

**Current assessment (Dec 26)**: Qwen4 Flash is **announced but not available** — no model ID, weights, pricing or spec sheet. On Dec 20 at the Amsterdam event, Qwen research scientist Guo Xudong relayed the CTO's line that the **full Qwen4 family launches next week** (27B alongside; 🟡 on-stage relay, still no official announcement), and the community spotted a `qwen4-omni-120b-think` pre-embedded config in qwen-code. On Dec 18 leaker shaun said he has information on **Flash** but is **unsure about Air** — Air=Flash remains speculation. The family has shipped Max (API-only) and 35B-A3B (open weights); Flash is the top watch item for next week. Dec 23 recheck: Alibaba Cloud's Bailian pricing page still lists only `qwen4-max` and `qwen4-35b-a3b`; HF @Qwen and Ollama `qwen4` also still show only 35B-A3B, with no `qwen4-27b` / `qwen4-flash` / `qwen4-air` weights. On Dec 22 APUS AI open-weighted **Reflex4-10M**, the first second-party derivative of Qwen4-35B-A3B (see the [peers page](./archive/alternatives.md)). Dec 26 recheck: only two days remain in the "next week" window relayed on Dec 20 (Dec 21–27), with HF @Qwen still showing only 35B-A3B / FP8 and Ollama's newest listing still Dec 21 — no official action. On Dec 24 Ant open-weighted **Ling-3.3-flash 560B-A25B** (1M, text + image, MIT), another Flash-tier reference; see the [peers page](./archive/alternatives.md). On Dec 24 Tencent open-weighted **Hy4.1 Flash 220B-A12B** (1M, INT4 + GGUF, Tencent Hy License — not MIT as some reports claim), the closest new reference for the Qwen4 Flash route; see the [peers page](./archive/alternatives.md).

> Want a runnable stand-in while waiting? See "Open-model peers" below (Muse Glimmer 1.5-30B / Mistral 5 Nano 95B).

<details><summary>Full news list with source links (click to expand)</summary>

| Time | News | Grade | Source |
|---|---|:---:|---|
| **Dec 26** | Recheck: only two days remain in the "next week" window (Dec 21–27); HF @Qwen still shows only `Qwen4-35B-A3B` / FP8, still no 27B / Flash / Air weights | 🟢 | [HF @Qwen](https://huggingface.co/Qwen) |
| **Dec 24** | **Ant Ling-3.3-flash 560B-A25B open-weighted** (MIT, FP8, 1M, text + image): Terminal-Bench-Science 0.1 39.0% (prev 19.1%), HLE Diamond 37.1%; official SGLang 8×H200 for native 1M, community GGUF IQ2_S ~171GB; MIT-licensed Flash-tier reference | 🟢 | [official HF](https://huggingface.co/inclusionAI/Ling-3.3-flash) · [peers page](./archive/alternatives.md) |
| **Dec 25** | Recheck: only three days remain in the "next week" window (Dec 21–27); HF @Qwen still shows only `Qwen4-35B-A3B` / FP8, still no 27B / Flash / Air weights | 🟢 | [HF @Qwen](https://huggingface.co/Qwen) |
| **Dec 24** | **Tencent Hy4.1 Flash 220B-A12B open-weighted**: 220B total (incl. 63.5B Engram) / 12B active MoE, 1M, text + image; OSWorld 2.1 74.9%; official INT4 + GGUF + vLLM/SGLang recipes; **Tencent Hy License** (not MIT / Apache) — closest new reference for the Qwen4 Flash route | 🟢 | [HF Instruct](https://huggingface.co/tencent/Hy4.1-flash) · [peers page](./archive/alternatives.md) |
| **Dec 24** | Recheck: the "next week" window relayed on Dec 20 (Dec 21–27) is more than half over; HF @Qwen still shows only `Qwen4-35B-A3B` / FP8, all five candidate model IDs 404; Ollama's newest listings are still Dec 21's `mistral-5-flash` / `mistral-5-nano`; still no 27B / Flash / Air weights | 🟢 | [HF @Qwen](https://huggingface.co/Qwen) · [Ollama library list](https://zglg.work/ai/benchmarks/local) |
| **Dec 23** | Recheck: Bailian pricing page still lists only `qwen4-max` / `qwen4-35b-a3b`; HF @Qwen and Ollama `qwen4` still only 35B-A3B; no `qwen4-27b` / `qwen4-flash` / `qwen4-air` weights | 🟢 | [Yotta Labs Dec 22 check](https://www.yottalabs.ai/post/qwen-4-flash-release-date-what-is-confirmed) · [HF @Qwen](https://huggingface.co/Qwen) |
| **Dec 22** | **APUS Reflex4-10M open-weighted**: first second-party model built on `Qwen4-35B-A3B` (Apache-2.0), 35B-A3B, native 1M→10M context; 69.9% #1 macro mean on 6 long-context benchmarks (base 69.5%), AutomationBench 1.5 90.0% (+10pp); full mode 96GB+, GGUF ~37.5GB / MLX ~33.2GB | 🟢 | [HF model card](https://huggingface.co/apus-ailab/APUS-Reflex4-10M) · [peers page](./archive/alternatives.md) |
| **Dec 22** | Recheck: HF @Qwen latest is still `Qwen4-35B-A3B` / FP8 (updated Dec 08); Ollama `qwen4` is still 35B-A3B; still no official weights for `qwen4-27b` / `qwen4-flash` / `qwen4-air` | 🟢 | [HF @Qwen](https://huggingface.co/Qwen) · [Ollama](https://ollama.com/library/qwen4) |
| **Dec 21** | `Qwen4-27B-A3B-Coder` (ManniX-ITA, Dec 16) is **Qwen4-35B-A3B with 64/256 routed experts pruned**, not the official 27B; GGUF by mradermacher et al. (IQ4_XS 27.2GB / IQ2_XXS 20.6GB). More same-name GGUFs updated Dec 21, all in the pruned lineage | 🟡 | [HF model card](https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder) |
| **Dec 20** | At the Amsterdam event, Qwen research scientist Guo Xudong relayed the CTO's line that the **full Qwen4 family launches next week** (27B said to arrive alongside); Qoder teased "a new friend next week"; community spotted a `qwen4-omni-120b-think` pre-embedded config in qwen-code. On-stage relay / community dig only, no official announcement yet | 🟡 | WeChat Channels 「算力炼丹炉」 event relay |
| **Dec 20** | Independent code-level review (Low VRAM Lab): dense Qwen4 27B support already in transformers / llama.cpp / SGLang; a removed Intel PR (merged Oct 23) ran real FP8/INT4 weights on 2× Arc Pro B70 with 4-draft MTP and wrote QSA kernels but had no QSA weights; a tiny 20-question GSM8K check on an old candidate scored 13/20 FP8, 14/20 INT4 (vs 18–19 Flash-Next) — author warns the sample says nothing about final quality; also notes HF `Qwen4-27B-A3B-*` repos are pruned 35B models or placeholders | 🟡 | [dev.to](https://dev.to/lowvramlab_official/qwen-4-27b-before-release-read-from-the-code-3bo8) |
| **Dec 18** | When asked about `qwen4-air`, leaker shaun said he has information on **Flash** but is unsure about Air; separately said 27B is still training and teased a 300–400B coding-specialized model. No official word; the Air↔Flash relation remains unresolved | 🟡 | [Zhixing/Xiang via NetEase](https://www.163.com/dy/article/LEEI00LJ0556KHRQ.html) |
| **Dec 12** | Model Studio list re-checked: still no `qwen4-flash` / `qwen4-air` / `qwen4-27b`; HF @Qwen has no matching weights either (401 control test is uninformative) | 🟢 | [Model list](https://www.alibabacloud.com/help/tc/model-studio/vision-model) |
| **Dec 9** | Unannounced model `qwen4-air` appeared in QwenLM/open-computer-use PR #9 (0.30.0, merged): OPCBench macOS 57/100 paired, R2 score 80.47; already used internally since 0.29.0. **Whether it is Flash's codename is community speculation only** — no official announcement | 🟢 | [PR #9](https://github.com/QwenLM/open-computer-use/pull/9) |
| **Dec 7** | Alibaba Model Studio list still shows only `qwen4-max` / `qwen4-35b-a3b` / `qwen3.8-flash` — no `qwen4-flash` | 🟢 | [Model list](https://www.alibabacloud.com/help/tc/model-studio/vision-model) |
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
