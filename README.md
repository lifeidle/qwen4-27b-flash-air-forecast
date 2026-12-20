# Qwen4 27B / Flash / Air Forecast

> Tracking the latest public leads on the unreleased **Qwen4-27B / Flash / Air** tiers · switches to measured results once weights land
> Status: **watch** · Updated 2026-12-20 · [简体中文](./README.zh.md) · Merged from `qwen4-27b-forecast` + `qwen4-flash-air-forecast`

## 🗂️ Scope

| Tier | Location | Status |
|---|---|---|
| **Qwen4-27B** | [`qwen4-27b/README.md`](./qwen4-27b/README.md) ([中文](./qwen4-27b/README.zh.md)) | Watch · no weights |
| **Qwen4 Flash** | This page (news / specs / family lineup / deployment ledger below) | Watch · no model ID |
| **Qwen4 Air** | This page + [`qwen4-27b/README.md`](./qwen4-27b/README.md) (Dec 09 PR #9 lead) | Watch · rumored codename |

> Both repos' `archive/` trees are preserved: Flash / Air at the repo root, 27B under `qwen4-27b/archive/`. Evidence grading applies (🟢 first-party / 🟡 lead / 🔴 rumor / ⚫ blank); no numeric extrapolation for unreleased tiers.

---

## 🔴 Latest news (newest first)

![News grid light](./archive/assets/qwen4-news-grid.svg#gh-light-mode-only)
![News grid dark](./archive/assets/qwen4-news-grid-dark.svg#gh-dark-mode-only)

**Current assessment (Dec 19)**: Qwen4 Flash is **announced but not available** — no model ID, weights, pricing or spec sheet. On Dec 18 leaker shaun said he has information on **Flash** but is **unsure about Air** — neither confirming nor denying Air=Flash, so the community link remains speculation. The family has shipped Max (API-only) and 35B-A3B (open weights); Flash remains the next release window worth watching.

<details><summary>Full news list with source links (click to expand)</summary>

| Time | News | Grade | Source |
|---|---|:---:|---|
| **Dec 20** | At the Amsterdam event, Qwen research scientist Guo Xudong relayed the CTO's line that the **full Qwen4 family launches next week** (27B said to arrive alongside); Qoder teased "a new friend next week"; community spotted a `qwen4-omni-120b-think` pre-embedded config in qwen-code. On-stage relay / community dig only, no official announcement yet | 🟡 | WeChat Channels 「算力炼丹炉」 event relay |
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
- [Full iteration history (Sep–Nov 2026)](./archive/docs/history-legacy.md) · [Raw results](./archive/results/README.md)

---

> **Disclaimer**: aggregates public information; no certainty is claimed about an unreleased model. Every expectation carries an evidence grade — do not make hardware purchasing decisions before official weights.

- Sister repos: [qwen4-35b-a3b-benchmarks](https://github.com/lifeidle/qwen4-35b-a3b-benchmarks) · [mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks) · [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks) · [llm-quant-benchmarks](https://github.com/lifeidle/llm-quant-benchmarks) · [qwen4-27b-flash-air-forecast](https://github.com/lifeidle/qwen4-27b-flash-air-forecast)
