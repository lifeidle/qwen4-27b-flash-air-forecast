# Qwen4-27B Forecast

> 追踪 Qwen4-27B 的最新公开线索与预期表现 · 权重发布后切换为实测
> 当前阶段：**观察期** · 更新：2027-01-02 · [English](./README.md) · [上一代实测档案](./archive/docs/qwen3.8-benchmark-archive.md)

---

## 🔴 最新消息（倒序 · 最新在最上）

![最新消息网格 · 浅色](./archive/assets/qwen4-news-grid.svg#gh-light-mode-only)
![最新消息网格 · 深色](./archive/assets/qwen4-news-grid-dark.svg#gh-dark-mode-only)

> 图中蓝色卡片 = 替代与 Qwen4 生态衍生（蚂蚁 Ling-3.3-flash 12-24、腾讯 Hy4.1 Flash 12-24 为 Flash 档参照；APUS Reflex4-10M 12-22 基于 35B-A3B 非 27B；Muse Glimmer 1.5-30B 12-18 为 27B 同级替代；Mistral 5 Nano 95B 12-17 为 Flash 档对照；按发布日插入时间线；官方自报分只判方向，不是 27B 预测，详见[同档参照专页](../alternatives.zh.md)）。

**当前判断（01-02）**：代码支持已就位（transformers v5.26.0），**发布只差权重**。12-20 阿姆斯特丹现场研究科学家郭旭东转述 CTO 口径：**Qwen4-27B 预计下周与 Qwen4 全系同步上线**（🟡 现场转述，官方仍未公告，HF 仍无权重）。12-18 爆料者 shaun 称 **27B 仍在训练中，能否推出取决于强化学习进展**，并透露 27B **不采用 Engram**、否认 Loop 循环架构——与 12-03 代码里的 GDN+QSA 稠密架构一致。等权重期间可先用同档 30B 稠密模型参照（见下方「同级参照」）。
01-02 复查：HF @Qwen 仍仅 35B-A3B / FP8，无 `qwen4-27b`；12-20 现场转述未兑现，官方从未公告日期。「伪 27B」谱系详见下方避坑段；UD3.5 保真度见上方速递，更多 24GB / 16–18GB 替代见[首页小体积速查](../../README.zh.md)。
其他新开源模型——APUS Reflex4-10M（基于 Qwen4-35B-A3B，非 27B）与腾讯 Hy4.1 Flash、蚂蚁 Ling-3.3-flash（均为 Flash 档参照，非 27B 同档）——见[同档参照专页](../alternatives.zh.md)。

<details><summary>逐条消息与来源链接（点击展开）</summary>

| 时间 | 消息 | 等级 | 来源 |
|---|---|:---:|---|
| **01-02** | 复查：HF @Qwen 仍仅 `Qwen4-35B-A3B` / FP8，仍无 `qwen4-27b` 权重 / 词条；官方无公告，12-20 现场转述未兑现 | 🟢 | [HF @Qwen](https://huggingface.co/Qwen) |
| **01-01** | 第三方 24GB 本地横比（1-1 更新）与低比特新线索：Muse Glimmer 1.5-30B Q5_K_M ~43–45 tok/s 居首，Gemma 4 26B-A4B UD-Q5_K_M ~142 tok/s、Qwen3.8-27B Q5_K_M ~41 tok/s、Qwen4-35B-A3B IQ4_XS ~134–146 tok/s；`QUASAR-QAT` Nano 95B-A7B MLX 2/3/4bit 与 DFlash2-OPD GGUF 仅登记观察——详见[首页表 C](../../README.zh.md) | 🟡 | [24GB 横比](https://studiotvai.com/best-llms-for/24gb-vram) |
| **12-30** | `GameAsset-dev/Qwen4-27B-A3B-REAP-NVFP4-QAT`（UTC 12-29 22:35 建仓）：基于 `Qwen/Qwen4-35B-A3B` 的 REAP 剪枝 + NVFP4 QAT（`modelopt` 4-bit 仅量化 40 层 MoE 专家，共享专家 / 视觉 / MTP 不量化），面向 Blackwell / DGX Spark / GB10 与 Infernix / vLLM / SGLang；仓库约 97.7GB（非运行显存），Apache-2.0——非官方 27B；01-01 复查已 404 下架 | 🟢 | HF（已下架） |
| **12-30** | **中国电信开源 Xing4.1-Flash**（Flash 档参照，非 27B）：285B-A17B 稀疏 MoE、1M、Apache-2.0；AA 智能指数 33、SWE-Bench ProMax 65.6；BF16 约需 8×80GB | 🟢 | [HF 官方](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) |
| **12-28** | **Unsloth Dynamic v3.5（UD3.5）**：Qwen4-35B-A3B GGUF 新 imatrix + 动态层量化，思维长度 −10~20%；UD-Q2_K_XL 15.7GB 保留 FP8 95.06%、UD-Q4_K_XL 24.5GB 97.08%；Engram 卸载 SSD 后 3-bit 可跑 18GB RAM，RTX 5090 达 400–450 tok/s | 🟢 | [Unsloth 文档](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/unsloth-dynamic-3.5-ggufs) |
| **12-27** | 「伪 27B」第二谱系：`InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition` 基座实为 `Qwen/Qwen3.8-27B`，配置却写 `Qwen4ForConditionalGeneration`，以私有 `.g8d`（约 16.9GB）+ 外挂 `engram_coding_1.9g.bin` 宣称 12GB/1M；许可 `apache2-invram-binary` | 🟢 | [HF 模型卡](https://huggingface.co/InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition) |
| **12-24** | 35B 剪枝谱系延伸：`ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF` 在三值 QAD（PTQ1_0 / PQ2_0）上再量化（主体约 20.7GB，另带 ngram / 视觉分片，12-27 更新）；`mlx-community/Qwen4-35B-A3B-OptiQ-4bit-REAP-27B` 为 MLX 侧 REAP 剪枝版——同属衍生，非官方 27B | 🟢 | [Ternary GGUF](https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF) · [MLX REAP-27B](https://huggingface.co/mlx-community/Qwen4-35B-A3B-OptiQ-4bit-REAP-27B) |
| **12-24** | 蚂蚁 Ling-3.3-flash 560B-A25B 开源（Flash 档新参照，非 27B）：1M、图文、MIT；8×H200 满 1M | 🟢 | [HF](https://huggingface.co/inclusionAI/Ling-3.3-flash) · [专页](../alternatives.zh.md) |
| **12-24** | 腾讯 Hy4.1 Flash 220B-A12B 开源（Flash 档新参照，非 27B）：1M、INT4 + GGUF、Tencent Hy License | 🟢 | [HF](https://huggingface.co/tencent/Hy4.1-flash) · [专页](../alternatives.zh.md) |
| **12-22** | APUS Reflex4-10M 开源（基于 Qwen4-35B-A3B，非 27B）：35B-A3B · 10M 上下文 · 6 榜 69.9% 第一 · Apache-2.0 | 🟢 | [HF 模型卡](https://huggingface.co/apus-ailab/APUS-Reflex4-10M) · [专页](../alternatives.zh.md) |
| **12-21** | `Qwen4-27B-A3B-Coder`：35B-A3B 剪掉 64/256 专家的衍生版，非官方 27B；12-21 新 GGUF 属同一剪枝谱系 | 🟡 | [HF 模型卡](https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder) |
| **12-20** | 阿姆斯特丹活动现场，千问团队研究科学家郭旭东转述 CTO 口径：**Qwen4-27B 预计下周与 Qwen4 全系同步上线**；官方仍未公告，HF 仍无权重 | 🟡 | 视频号「算力炼丹炉」现场转述 |
| **12-20** | 第三方代码层梳理（Low VRAM Lab，非官方）：transformers / llama.cpp / SGLang 已有 Qwen4 稠密 27B 支持；已删除的 Intel PR（10-23 合并）曾在双 Arc Pro B70 上用真实 FP8/INT4 权重验证 4-draft MTP 与 QSA 内核（无 QSA 权重）；20 题 GSM8K 旧候选小样本 13/20 FP8、14/20 INT4（对比 Flash-Next 18–19），作者明示样本太小不代表最终质量；另提醒 HF 上 `Qwen4-27B-A3B-*` 仓库实为 35B 剪枝或空壳 | 🟡 | [dev.to](https://dev.to/lowvramlab_official/qwen-4-27b-before-release-read-from-the-code-3bo8) |
| **12-18** | 爆料者 shaun：Qwen4-27B **仍在训练中**，是否推出取决于强化学习阶段进展；另发帖称 27B **不采用 Engram**、否认 Loop 循环架构；同期爆料 3000–4000 亿参数编程专用模型（可能即 `qwen4-coder-plus`，Qwen Code 仓 10-28 代码线索）——非官方声明，架构口径与 12-03 transformers 代码一致，日期未定 | 🟡 | [智猩猩/网易](https://www.163.com/dy/article/LEEI00LJ0556KHRQ.html) |
| **12-09** | QwenLM/open-computer-use PR #9（0.30.0 release，已合并）首次出现 `qwen4-air`：OPCBench macOS 100 任务、57/100 paired、R2 得分 80.47（gpt-6.1-sol 84.74 / deepseek-v4.1-flash 71.72 同场对照）；0.29.0 已用 air 内测，内部至少用了两个 release 周期；HF 无权重、无参数、无公告；后续 PR #10/#11（0.31.0/0.32.0）不再提及 | 🟢 | [PR #9](https://github.com/QwenLM/open-computer-use/pull/9) · [diff 原文](https://github.com/QwenLM/open-computer-use/pull/9/files) |
| **12-10** | r/LocalLLaMA 线程发酵（405+ upvotes）；社区推测 Air 定位 Flash 以下 / 内部代号，**均无官方依据**，不做数字外推 | 🟡 | [MindPattern 汇总](https://mindpattern.ai/f/38225) |
| **12-04 13:30** | 35B-A3B 规格披露：256 专家 / 智能指数 25 / 单任务成本 1/6 / 18GB 可跑；明确首开的是 35B | 🟢 | [智东西](https://news.qq.com/rain/a/20261204A0925T00) |
| **12-04** | HF 官博《Welcome Qwen 4》主打端侧，未提 27B / 参数 / license / 日期 | 🟢 | [HF Blog](https://huggingface.co/blog/qwen4) |
| **12-04** | Transformers v5.26.0 发布，Qwen4 stable，示例 `Qwen/Qwen4-27B` | 🟢 | [Releases](https://github.com/huggingface/transformers/releases) |
| **12-03** | PR #51678 合并，+6977 行，新增两个模型类 | 🟢 | [PR](https://github.com/huggingface/transformers/pull/51678) |
| **12-01** | 三档型号现于 OpenVINO/SGLang/ROCm；27B INT4 测于 Arc Pro B70 | 🟡 | [AlexTech](https://www.alextech.ai/en/news/qwen4-spotted-in-three-variants-across-openvino-sglang-and-rocm) |
| **11-29** | X 称 27B 用 Loop Transformer，事实核查否证 | 🔴 | [BestHub](https://besthub.dev/articles/qwen4-27b-loop-transformer-claim-fact-checking-the-viral-tweet-against-inkling-2-mini-7774071e017e) |
| **11-26** | HF 瑞克摇恶搞页，52 个抢注仓库零权重 | 🔴 | [今日头条](https://www.toutiao.com/article/7712380299459494410) |
| **11-16** | Qwen4-Max 发布，2.4T/71B，仅 API 闭源 | 🟢 | 官方 |
| **10-26** | Intel 内核 PR #22 泄露架构线索，后删 | 🟡 | [虎嗅](https://www.huxiu.com/article/4900440.html) |
| **09-22** | 云栖大会官宣，27B 列为开源档 | 🟢 | 官方 |

</details>

---

## 📊 规格预期：上代 vs Qwen4-27B

![规格对比 · 浅色](./archive/assets/qwen4-spec-compare.svg#gh-light-mode-only)
![规格对比 · 深色](./archive/assets/qwen4-spec-compare-dark.svg#gh-dark-mode-only)

🟢 多模态来自 transformers v5.26.0 官方文档；🟡 架构线索来自 Intel PR #22（注：PR 原文明确无 QSA 权重、未端到端验证）；🔴 上下文与 license 为同代外推。

---

## 📈 发布进度

![进度时间线 · 浅色](./archive/assets/qwen4-timeline-bar.svg#gh-light-mode-only)
![进度时间线 · 深色](./archive/assets/qwen4-timeline-bar-dark.svg#gh-dark-mode-only)

---

## 💾 显存需求

![显存柱状图 · 浅色](./archive/assets/qwen4-vram-bars.svg#gh-light-mode-only)
![显存柱状图 · 深色](./archive/assets/qwen4-vram-bars-dark.svg#gh-dark-mode-only)

**性能线索**（Intel PR #22，8×B70，32K 输入）：TP2 FP8 首 token 延迟 37.41s → 21.84s（-42%）。这是内核优化数据，**非模型质量评测**。

---

## 🧩 同级参照：Muse Glimmer 1.5-30B（30B 稠密本地档）

> 2026-12-18 Meta 开源，Apache-2.0；与 Qwen4-27B 同处 ~30B 稠密本地多模态档。完整规格 / 量化 / 硬件数据见 [同档参照专页](../alternatives.zh.md)（[English](../alternatives.md)），逐条实测矩阵见 [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks)。

- **为什么和 27B 相关**：~29.6B 稠密（含 ~1.8B 视觉编码器）+ Perception Encoder，1M+ 上下文，文本 / 图像 / 视频输入——是 27B 权重落地前最接近的本地替代，也是同级分数的参照上限。
- **官方分（Meta 官方同协议 5 模型表，xhigh，🟢 厂商自报）**：AA v5.0.2 **34**；DeepSWE v1.1 74.1；Terminal-Bench 4.1 34.9；FrontierCode 26.2；AutomationBench 65.0；AA-Briefcase 1547 Elo；HLE 24.7；输出 66.2K token/任务（比 Qwen4-35B-A3B 少 68%）；同表 17 项中 15 项最优（未独立复现）。
- **本地门槛**：官方 INT4 QAT 权重 + 1M KV ≈22.1 GiB（另需 2.5–3.5 GiB 计算缓冲）→ 24GB 卡可跑 512K，1M 需把视觉编码器卸载 CPU；32GB 可 NVFP4 满 1M；官方 GGUF Q4_K 17.4GB；Unsloth UD 13 档 10.74–29.61GB，24GB 内最优 UD-Q5_K_XL 21.78GB（Top-1 97.49%）。
- **上手通道（12-20）**：Ollama 已上架 `ollama run muse-glimmer-1.5`，默认 19GB（4-bit）、1M 上下文、文本 / 图像；官方页标明 24GB GPU / 32GB Mac 可跑，支持工具调用与 low / medium / high / xhigh 推理档。
- **速度代表（各自条件）**：RTX 4090 llama.cpp Q4_K + DFlash-2 code 190–222 tok/s；RTX 5090 32GB vLLM NVFP4 满 1M reasoning 341–376 tok/s；M5 Max muse-inference 55.6 tok/s @128（官方）。
- ⚠ **不是 Qwen4-27B**：官方分不是对 27B 的预测；Flash 侧的大 MoE 参照（Mistral 5 Nano 95B / Mistral 5 Flash 422B / INTELLECT-4 / Cascade-3）见[根页同档参照专页](../alternatives.zh.md)。

### 本地量化质量速递：Unsloth Dynamic v3.5（12-28，🟢）

等 27B 期间，已开源的 Qwen4-35B-A3B 通过 UD3.5 明显提高了低体积档保真度；完整新模型 / 引擎速递见[首页表格](../../README.zh.md)：

| UD3.5 档位（不含 Engram） | 体积 | FP8 综合保留率 | DeepSWE v1.1 | KLD (32K) |
|---|---:|---:|---:|---:|
| 官方 FP8（基线） | — | 100.00% | 65.49 | — |
| UD-Q2_K_XL | 15.7 GB | 95.06% | 64.60 | 0.0271 |
| UD-IQ3_S | 17.9 GB | 96.08% | 65.49 | 0.0181 |
| UD-Q4_K_XL | 24.5 GB | 97.08% | 64.52 | 0.0096 |
| UD-Q8_K_XL | 39.9 GB | 98.45% | 65.59 | 0.0055 |

新 imatrix + 思维长度减少 10–20%；Engram（n-gram 表）可卸载 SSD 使 3-bit GGUF 可在 **18GB RAM** 运行，MTP 内置于每个量化档；RTX 5090 + UD-Q4_K_XL 在 Unsloth Desktop 达 **400–450 tok/s**。12-31 更新的 PolyStrata 已集成 UD3.5 与 DFlash2，可在一套前端里横向对比 Qwen4 / Muse / Hy4-Flash 等。

---

## 🎯 观测源（真权重只会从这些地方出）

| 优先级 | 源 | 地址 | 看什么 |
|:---:|---|---|---|
| 1️⃣ | Hugging Face @Qwen | `huggingface.co/Qwen` | 模型卡、权重、license |
| 2️⃣ | 魔搭社区 | `modelscope.cn/organization/Qwen` | 国内镜像、首发 |
| 3️⃣ | GitHub transformers | `github.com/huggingface/transformers` | 新 PR、release |
| 4️⃣ | Qwen 博客 | `qwenlm.github.io/blog` | 官方公告 |
| 5️⃣ | r/LocalLLaMA | — | 社区线索（需验证） |

⚠️ **避坑**：HF 上 52 个 `Qwen4-27B` 仓库全是抢注，零真实权重；「Qwen4-27B-Preview」是瑞克摇恶搞页（跑分清一色 99.9）。12-20 还出现 `Qwen4-27B-A3B-*` 等仓库（如 DRYGLYPH、ManniX-ITA、Nitrals-Quants），代码层梳理其为 35B-A3B 剪枝或空壳，**都不是官方 27B**。12-21 的 `Qwen4-27B-A3B-Coder`（ManniX-ITA）已由模型卡明确：35B-A3B 剪掉 64/256 路由专家的衍生版（48.6B 参数），带 coding 微调；12-24 的三值 QAD 与 MLX REAP-27B、12-30 的 `GameAsset-dev/Qwen4-27B-A3B-REAP-NVFP4-QAT`（REAP 剪枝 + NVFP4 QAT，面向 Blackwell / DGX Spark / GB10；01-01 复查已 404 下架）均属这条剪枝谱系，**都不是官方 27B**。12-27 又出现第二类：`InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition` 的 `base_model` 是 `Qwen/Qwen3.8-27B`（上代），却在 `config.json` 写 `Qwen4ForConditionalGeneration` 并以私有 `.g8d` + 外挂 `engram_coding_1.9g.bin` 宣称 12GB/1M——**既非官方 27B，也不是 35B 剪枝**。官方只会从 `huggingface.co/Qwen` 发布。

---

## 📚 文档

- [证据日志](./archive/docs/qwen4-evidence-log.md) · [规格推导](./archive/docs/qwen4-spec-expectations.md)
- [同档参照：Muse Glimmer 1.5-30B（30B 稠密）与 Mistral 5 Nano 95B（Flash 档参照）](../alternatives.zh.md)（[English](../alternatives.md)）
- [Qwen3.8-27B 实测档案](./archive/docs/qwen3.8-benchmark-archive.md)（原仓库 338 行记录）· [English](./archive/docs/qwen3.8-benchmark-archive.en.md)

---

> **免责声明**：聚合公开信息，不对未发布模型做确定性承诺。所有「预期」均标注证据等级，官方发布前请勿据此采购。
