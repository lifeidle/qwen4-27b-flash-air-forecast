# Qwen4 27B / Flash / Air Forecast

> 追踪 **Qwen4-27B / Flash / Air** 三个未发布档位的最新公开线索与预期表现 · 权重 / API 上线后切换为实测
> 当前阶段：**观察期** · 更新：2027-01-02 · [English](./README.md) · 本仓由 `qwen4-27b-forecast` 与 `qwen4-flash-air-forecast` 合并而来

## 🗂️ 本仓覆盖范围 / Scope

| 型号 | 位置 | 状态 |
|---|---|---|
| **Qwen4-27B** | [`qwen4-27b/README.md`](./archive/qwen4-27b/README.md)（[English](./archive/qwen4-27b/README.md)） | 观察期 · 权重未发布 |
| **Qwen4 Flash** | 本页（下方最新消息 / 规格 / 家族线路图 / 部署账本） | 观察期 · 无独立 model ID |
| **Qwen4 Air** | 本页 + [`qwen4-27b/README.md`](./archive/qwen4-27b/README.md)（12-09 PR #9 线索） | 观察期 · 疑似代号，未证实 |

> 两仓原有 `archive/` 档案均完整保留：Flash / Air 的档案在本仓根目录 `archive/`，27B 的档案在 `qwen4-27b/archive/`。消息按证据分级（🟢 一手 / 🟡 线索 / 🔴 传闻 / ⚫ 空白），未发布型号不做数字外推。

---

## 🔴 最新消息（倒序 · 最新在最上）

![最新消息网格 · 浅色](./archive/assets/qwen4-news-grid.svg#gh-light-mode-only)
![最新消息网格 · 深色](./archive/assets/qwen4-news-grid-dark.svg#gh-dark-mode-only)

> 图中蓝色卡片 = 本地替代与 Qwen4 生态衍生（蚂蚁 Ling-3.3-flash 12-24、腾讯 Hy4.1 Flash 12-24、APUS Reflex4-10M 12-22、Muse Glimmer 1.5-30B 12-18、Mistral 5 Nano 95B 12-17，按各自发布日插入时间线）；官方自报分只判方向，不是 Qwen4 预测。详情见[同档参照专页](./archive/alternatives.zh.md)。

**当前判断（01-02）**：Qwen4 Flash **已官宣但尚未开放**——没有独立 model ID、权重、价格或参数表；12-20 阿姆斯特丹现场研究科学家郭旭东转述 CTO 口径「Qwen4 全系下周上线（27B 同步）」（🟡 现场转述，官方仍未公告），社区还在 qwen-code 中挖到 `qwen4-omni-120b-think` 预埋配置。12-18 爆料者 shaun 称自己掌握的是 Flash 的消息、**对 Air 并不确定**——Air=Flash 仍属推测。家族已落地 Max（API）与 35B-A3B（开源权重），Flash 仍是头号观察对象。
01-02 复查：HF @Qwen 仍仅 35B-A3B / FP8，五个候选 model ID 全 404，官方仍未公告任何日期（🟡 12-20 现场转述未兑现）。下方新增「小体积本地替代速查」，汇总 24GB / 16–18GB 可落地的 27B / Flash 参照。
等待期间可参照三款已开源模型（详见[同档参照专页](./archive/alternatives.zh.md)）：**腾讯 Hy4.1 Flash 220B-A12B**（1M、INT4 + GGUF，Tencent Hy License，非新闻误传的 MIT）、**蚂蚁 Ling-3.3-flash 560B-A25B**（1M、MIT）与 **APUS Reflex4-10M**（首款基于 Qwen4-35B-A3B 的第二方衍生，Apache-2.0、10M 上下文）。

> 等 Qwen4 期间想先上手同档模型：见下节「同档开放模型参照」（Muse Glimmer 1.5-30B / Mistral 5 Nano 95B）。

<details><summary>逐条消息与来源链接（点击展开）</summary>

| 时间 | 消息 | 等级 | 来源 |
|---|---|:---:|---|
| **01-02** | 复查：HF @Qwen 仍仅 `Qwen4-35B-A3B` / FP8，五个候选 model ID 全 404，仍无 27B / Flash / Air 权重；官方无公告，12-20 现场转述未兑现 | 🟢 | [HF @Qwen](https://huggingface.co/Qwen) |
| **01-01** | 24GB 本地选型横比（第三方，1-1 更新）与低比特新线索：24GB 全驻留 32K 档 Muse Glimmer 1.5-30B Q5_K_M（~43–45 tok/s，评分 1462）居首，Gemma 4 26B-A4B UD-Q5_K_M ~142 tok/s、Qwen4-35B-A3B IQ4_XS ~134–146 tok/s；另有 `QUASAR-QAT` Nano 95B-A7B MLX 2/3/4bit 与 `Scientist42` Qwen4-35B-A3B DFlash2-OPD GGUF 早期量化——详见下方表 C | 🟡 | [24GB 横比](https://studiotvai.com/best-llms-for/24gb-vram) · [aiunzipped](https://aiunzipped.com/models/best/macbook-air-24gb) |
| **12-30** | 35B 剪枝谱系新增 REAP-NVFP4-QAT：`GameAsset-dev/Qwen4-27B-A3B-REAP-NVFP4-QAT`（UTC 12-29 22:35 建仓）基于 `Qwen/Qwen4-35B-A3B`，NVFP4 QAT（`modelopt` 4-bit 仅量化 40 层 MoE 专家，共享专家 / 视觉 / MTP 不量化），面向 Blackwell / DGX Spark / GB10 与 Infernix / vLLM / SGLang；仓库占用约 97.7GB（非运行显存），Apache-2.0——**仍非官方 27B；01-01 复查已 404 下架** | 🟢 | HF（已下架） |
| **12-30** | **中国电信开源 Xing4.1-Flash**：285B-A17B 稀疏 MoE、1M、**Apache-2.0**，8192×昇腾 910C + MindSpore 训练；AA 智能指数 33、官方 SWE-Bench ProMax 65.6；BF16 约需 8×80GB（Flash 档开源参照，非消费级单卡） | 🟢 | [HF 官方](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) |
| **12-28** | **Unsloth Dynamic v3.5（UD3.5）发布**：Qwen4-35B-A3B GGUF 新 imatrix 与动态层量化，思维长度 −10~20%；UD-Q2_K_XL 15.7GB 保留 FP8 95.06%、UD-Q4_K_XL 24.5GB 97.08%；Engram 可卸载 SSD、内置 MTP，RTX 5090 达 400–450 tok/s | 🟢 | [Unsloth 文档](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/unsloth-dynamic-3.5-ggufs) |
| **12-27** | 「伪 27B」出现第二谱系：`InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition` 基座实为 `Qwen/Qwen3.8-27B`，配置却写 `Qwen4ForConditionalGeneration`，以私有 `.g8d` + 外挂 `engram_coding_1.9g.bin` 宣称 12GB/1M；另有 12-24 三值 QAD 与 MLX REAP-27B 延续 35B 剪枝谱系——**均非官方 27B** | 🟢 | [HF 模型卡](https://huggingface.co/InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition) |
| **12-24** | **蚂蚁 Ling-3.3-flash 560B-A25B 开源**（MIT、FP8、1M、图文）：Terminal-Bench-Science 0.1 39.0%（前代 19.1%）、HLE Diamond 37.1%；官方 SGLang 8×H200 满 1M，社区 GGUF IQ2_S 约 171GB；Flash 档 MIT 新参照 | 🟢 | [HF 官方](https://huggingface.co/inclusionAI/Ling-3.3-flash) · [专页](./archive/alternatives.zh.md) |
| **12-24** | **腾讯 Hy4.1 Flash 220B-A12B 开源**：220B 总参（含 63.5B Engram）/ 12B 激活 MoE、1M、图文；OSWorld 2.1 74.9%；官方 INT4 + GGUF + vLLM/SGLang 配方；许可 **Tencent Hy License**（非 MIT / 非 Apache），为 Qwen4 Flash 路线最直接的新参照 | 🟢 | [HF Instruct](https://huggingface.co/tencent/Hy4.1-flash) · [专页](./archive/alternatives.zh.md) |
| **12-22** | **APUS Reflex4-10M 开源**：首款基于 `Qwen4-35B-A3B` 的第二方权重（Apache-2.0），35B-A3B、原生 1M→10M 上下文；6 项长上下文榜等权宏均 69.9% 第一（基座 69.5%），AutomationBench 1.5 90.0%（+10pp）；完整版 96GB+，GGUF 约 37.5GB / MLX 约 33.2GB | 🟢 | [HF 模型卡](https://huggingface.co/apus-ailab/APUS-Reflex4-10M) · [专页](./archive/alternatives.zh.md) |
| **12-21** | `Qwen4-27B-A3B-Coder`（ManniX-ITA，12-16）实为 **35B-A3B 剪掉 64/256 路由专家**的衍生版，非官方 27B；GGUF 由 mradermacher 等转出（IQ4_XS 27.2GB / IQ2_XXS 20.6GB）。12-21 又有一批同名 GGUF 更新，均属剪枝谱系 | 🟡 | [HF 模型卡](https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder) |
| **12-20** | 阿姆斯特丹活动现场，千问团队研究科学家郭旭东转述 CTO 口径：**Qwen4 全系下周上线**（27B 同步登场）；Qoder 预告「下周新朋友」；社区在 qwen-code 代码里发现 `qwen4-omni-120b-think` 预埋配置。均为现场转述 / 社区挖掘，官方尚未公告 | 🟡 | 视频号「算力炼丹炉」现场转述 |
| **12-20** | 第三方代码层梳理（Low VRAM Lab）：transformers / llama.cpp / SGLang 已有 Qwen4 稠密 27B 支持；已删除的 Intel PR（10-23 合并）曾用真实 FP8/INT4 权重在双 Arc Pro B70 上验 4-draft MTP，并写了 QSA 内核但无 QSA 权重；20 题 GSM8K 旧候选小样本 13/20 FP8、14/20 INT4（对比 Flash-Next 18–19），作者明示样本太小不代表最终质量；同时提醒 HF 的 `Qwen4-27B-A3B-*` 仓库多为 35B 剪枝或空壳 | 🟡 | [dev.to](https://dev.to/lowvramlab_official/qwen-4-27b-before-release-read-from-the-code-3bo8) |
| **12-18** | 爆料者 shaun 被问及 `qwen4-air` 时表示：自己掌握的是 **Flash** 的消息，对 Air 并不确定；同期称 27B 仍在训练、并爆料 3000–4000 亿参数编程专用模型。官方口径仍无，Air 与 Flash 关系未定 | 🟡 | [智猩猩/网易](https://www.163.com/dy/article/LEEI00LJ0556KHRQ.html) |
| **12-09** | QwenLM/open-computer-use PR #9（0.30.0，已合并）出现未官宣型号 `qwen4-air`：OPCBench macOS 57/100 paired、R2 得分 80.47；0.29.0 已用其内测。**是否即 Flash 代号纯属社区推测**，官方无公告 | 🟢 | [PR #9](https://github.com/QwenLM/open-computer-use/pull/9) |
| **12-04** | HF 官博《Welcome Qwen 4》主打端侧，未提 Flash 档规格、日期或 license | 🟢 | [HF Blog](https://huggingface.co/blog/qwen4) |
| **12-03** | Qwen4-35B-A3B 开源：Apache-2.0 / 1M 上下文 / 256 专家 + MTP，首日框架全适配 | 🟢 | [腾讯新闻](https://news.qq.com/rain/a/20261204A0CG0F00) |
| **11-26** | 第三方梳理确认：Flash 无正式 model ID / 价格；榜单 Early 版不等于正式型号 | 🟡 | [KoalaAPI](https://api.koalaapi.com/blog/qwen4-flash-api-preview-developer-readiness) |
| **11-16** | Qwen4-Max 正式发布：2.4T / 71B 激活 / 1M / QSA，仅 API；预告中小模型陆续开源 | 🟢 | 官方 |
| **11-11** | Qwen4-Max 预览版上线 Token Plan，Flash 档未列入 | 🟢 | 官方 |
| **11-08** | GameFeel Bench 出现 `Qwen4-Flash-Early`，49.9 分（第三方早期测试） | 🟡 | [DataLearner](https://www.datalearner.com/ai-models/pretrained-models/qwen4-flash) |
| **10-28** | Qwen Code PR #15762：`qwen4` 前缀上下文回退 1M；作者注明未在真实端点验证 | 🟢 | [GitHub](https://github.com/QwenLM/QwenCode) |
| **09-22** | 云栖大会公布四档：Max / Plus / **Flash** / 27B，Qwen4 已在训练 | 🟢 | 官方 |
| **08-26** | Qwen3.8-Flash-Next 开源，官方定义为 Qwen4 架构预览：125B + 51B n-gram / 6B 激活 / 256K→1M | 🟢 | [Qwen Blog](https://qwen.ai/blog?id=qwen3.8-flash-next) |

</details>

---

## 📊 规格预期：上代 vs Qwen4 Flash

![规格对比 · 浅色](./archive/assets/qwen4-spec-compare.svg#gh-light-mode-only)
![规格对比 · 深色](./archive/assets/qwen4-spec-compare-dark.svg#gh-dark-mode-only)

🟢 上代规格来自 Qwen 官方博客；🟡 架构预期来自「Flash-Next 是 Qwen4 架构预览」这一官方定位与已发布型号；⚫ 参数 / 激活量 / 价格 / 日期目前**官方完全空白**，本仓库不做数字猜测。

---

## 🧭 家族线路图：Flash 在哪一格

![四档产品线 · 浅色](./archive/assets/qwen4-family-lineup.svg#gh-light-mode-only)
![四档产品线 · 深色](./archive/assets/qwen4-family-lineup-dark.svg#gh-dark-mode-only)

**关键区分**：12-03 开源的 `Qwen4-35B-A3B` 是 Qwen4 第一个开放权重的型号，但它是 35B-A3B 档，**不是 Flash 档**；Flash 仍无独立模型卡。

---

## 🧩 同档开放模型参照：Qwen4 还没到，先用谁对照？

> 2026-12-17～18 开源的两款模型正好落在 27B 与 Flash 的参照位；完整规格 / 量化 / 硬件 / 来源见 **[同档参照专页](./archive/alternatives.zh.md)**（[English](./archive/alternatives.md)）。

| 参照位 | 模型 | 一句话规格 | 官方关键分（各自口径，🟢 官方自报） | 本地门槛 | 与 Qwen4 的关系 |
|---|---|---|---|---|---|
| **27B / 30B 稠密本地档** | **Muse Glimmer 1.5-30B**（Meta，12-18，Apache-2.0） | ~29.6B 稠密 + 视觉编码器，1M+，文本 / 图像 / 视频 | AA v5.0.2 34；DeepSWE 74.1；TB 4.1 34.9；FrontierCode 26.2；AutomationBench 65.0 | INT4 QAT + 1M KV ≈22.1 GiB → 24GB 跑 512K（1M 需视觉卸载）；24GB 最优档 UD-Q5_K_XL 21.78GB | **像 Qwen4-27B 的使用位**：同级稠密、长上下文、多模态；27B 上线前最接近的本地替代与分数参照（非预测） |
| **Flash / 大 MoE 稀疏档** | **Mistral 5 Nano 95B-A7B**（Mistral × NVIDIA，12-17，基于改版 MIT 的生态许可，非 Apache） | 95.2B 总参 / 6.7B 激活 MoE，1M，图文 | AA v5.0.2 35.7（Ollama 文案 35.6）；AutomationBench 70.2；TB 4.1 32.8；FrontierCode 28.2 | 全驻留 ~55.4 GiB（96GB 卡 266.3 tok/s）；24GB 需专家缓存 + 系统内存（3090 108.2 / 4090 112.2）；Ollama 53–54GB | **像 Qwen4 Flash 的路线参照**：大总参小激活 + 1M 上下文；但单卡 24GB 不是「装下即用」 |

- **Flash 档 MIT 新参照**：12-24 蚂蚁开源 `Ling-3.3-flash`（560B-A25B、1M、图文、MIT；8×H200 满 1M），见专页第七节。
- **Flash 档新参照**：12-24 腾讯开源 `Hy4.1-flash`（220B-A12B、1M、INT4 + GGUF；Tencent Hy License），见专页第六节。
- **Qwen4 生态已开始生长**：12-22 APUS AI 开源 `Reflex4-10M`（基于 Qwen4-35B-A3B，Apache-2.0，10M 上下文；长上下文 6 榜 69.9% 第一），见专页第五节。
- **已可一键试**：Ollama 已上架 `ollama run muse-glimmer-1.5`（19GB · 1M · 图文，12-20）与 `ollama run mistral-5-nano`（53–54GB · 1M，12-21）；同门 `mistral-5-flash`（232–234GB）一并上架。
- 同期更大的 **Mistral 5 Flash 422B-A24B**（422.1B / 24.1B 激活，AA 40.4，1M）与 **INTELLECT-4**（284B-A13B，MIT，1M，基于 DeepSeek-V4-Flash）、**NVIDIA Cascade-3-30B-A3B** 也在[专页](./archive/alternatives.zh.md)收录，作为 Flash / 30B 档观察对象。
- ⚠ 以上均为跨发布方、各自 harness 的官方自报分；**不能当 Qwen4-27B / Flash 的预测，也不要拼成绝对总榜**。量化 × 硬件 × 引擎实测矩阵见各自的姊妹基准仓（专页附链接）。

---

## 🆕 新模型与本地部署质量速递（12-22 → 01-01）

> 与上方「同档参照」互补：这里收录**近期新发布的模型动态**与**直接提升本地运行质量的量化 / 引擎进展**。数字均来自一手模型卡 / 官方文档或注明的第三方榜单，**不外推为 Qwen4-27B / Flash 的预测**。

### A. 近期新模型

| 模型 / 日期 | 规格与许可 | 关键分（各自口径） | 本地可用性 | 来源 |
|---|---|---|---|---|
| **Kimi K3.2 Flash**（12-22 · 月之暗面 · 🟡 权重未落地） | 首款 Flash 档；1.05M 上下文、文本 / 图像 / 视频；API ¥2 / ¥8 每百万 token（$0.30 / $1.20） | 官方 TB 4.1 60.6%、APEX-Agents 76.2%；AA 智能指数 44 / 编程 47；Arena 网页编程榜前五 | 官方称「未来几周开放权重」，01-01 HF `moonshotai` 仍无仓库 → **暂不可本地部署**；已适配昇腾 950DT / 真武 M890 | [专页观察](./archive/alternatives.zh.md) · [AA 镜像](https://arena.atease.dev/aa/) |
| **Xing4.1-Flash**（12-30 · 中国电信星辰 AGI · 🟢 已开源） | 285B 总参 / 17B 激活稀疏 MoE、1M、**Apache-2.0**；8192×昇腾 910C + MindSpore 训练；MLA + DSA + IndexShare（每 4 层共享 Top-K 索引，Indexer 执行次数 −75%） | AA 智能指数 33；官方 SWE-Bench ProMax 65.6（同表 DeepSeek-V4.1-Flash-1017 为 45） | PyTorch safetensors / MindSpore 权重，Transformers / vLLM / SGLang 加载；BF16 约需 8×80GB → **Flash 档开源参照，非消费级单卡**；社区已有 GGUF / NVFP4 早期量化 | [HF 官方](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) |

### B. 本地量化与运行质量

| 进展 / 日期 | 核心改进 | 关键实测（一手） | 对你意味着什么 | 来源 |
|---|---|---|---|---|
| **Unsloth Dynamic v3.5（UD3.5）**（12-28 发布 / 12-29 更新 · 🟢） | 首发 `unsloth/Qwen4-35B-A3B-GGUF`；新 imatrix（样本外 agentic coding / 推理 + 10+ 语言聊天、指令、JSON）；思维长度减少 10–20%、更接近 FP8 | 16–19GB 同体积 KLD 比 GSQ-RCO 低 11–23%；UD-IQ2_XS 12.5GB 保留 FP8 **93.35%**、UD-Q2_K_XL 15.7GB **95.06%**（DeepSWE 64.60% vs FP8 65.49%）、UD-IQ3_S 17.9GB **96.08%**、UD-Q4_K_XL 24.5GB **97.08%**、UD-Q8_K_XL 39.9GB **98.45%** | 16GB RAM 档也能跑近满血 Qwen4；UD-Q5_K_S / Q5_K_M / Q6_K_XL 本轮暂未更新 | [Unsloth 文档](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/unsloth-dynamic-3.5-ggufs) · [HF 权重](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **Engram SSD 卸载 + 内置 MTP + 引擎提速**（12-28～30 · 🟢） | Engram（n-gram 表）可卸载到 SSD 以降低 RAM/VRAM；MTP 已内置每个量化档；Unsloth Desktop 自动完成卸载 | 3-bit GGUF 可在 **18GB RAM** 运行；RTX 5090 + UD-Q4_K_XL 经 Unsloth Desktop / `unsloth run` 达 **400–450 tok/s**（高吞吐 vLLM 每任务 150–250） | 等 27B / Flash 期间，先用 35B-A3B 的实际硬件门槛明显下降 | [HF 模型卡](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **PolyStrata 多引擎本地运行器**（12-31 更新 · MIT · 🟢） | C++、3,369★；一套前端覆盖 Qwen4-35B-A3B / Muse-Glimmer-1.5-30B / Qwen3.8-Flash-Next / Hy4-Flash / GLM 5.3 Flash / DeepSeek V4 Flash；集成 UD3.5 GGUF、DFlash2 / DBlaze-FT、可选 `--basinkv` / `--kv-block-cache` | Windows / Linux CUDA & HIP + macOS Metal，一键安装，本地 OpenAI/Anthropic API | 横向对比多款替代模型时不必每换一个模型重搭运行时 | [GitHub](https://github.com/simplexai-labs/PolyStrata) |
| **27B 档端侧 NPU 多并发**（12-31 · 🟢） | AXERA `Qwen3.8-27B-AX8860-llama.cpp`：MXFP4 主权重 14.8GB + DFlash2 草稿 1.92GiB + 视觉编码器，16 路并发自适应投机 | 官方称 16 路并发聚合解码最高 575.0 tok/s（数学）/ 468.3（综合峰值）/ 243.1（混合负载） | 27B 档端侧 NPU 并发参考；限 AX8860 平台，非通用 GPU 结论 | [ModelScope](https://modelscope.cn/models/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp) |
| **UD 量化已覆盖 Muse / Nano 参照模型**（12-19～21 · 🟢） | `unsloth/Muse-Glimmer-1.5-30B-GGUF`、`unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` 及 bnb-4bit 版 | 逐档 Top-1 / 速度矩阵见 muse / nano 姊妹基准仓 | 27B 与 Flash 两个替代位都有统一口径的 UD 量化可直接上手 | [Muse GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF) · [Nano GGUF](https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF) |

### C. 小体积本地替代速查（24GB 单卡 / 16–18GB 内存）

> 面向「权重尽量小、本地跑得好」的选型：以下均为**已开放权重**、可在单张 24GB 卡或 16–18GB 内存设备上落地的 27B / 30B / 35B 档。速度为各自条件（RTX 4090 32K 上下文横比 / 官方实测 / 模型拟合估算），**口径不同，不可拼成绝对总榜**。

| 模型与推荐档 | 权重体积 / 硬件 | 速度（各自条件） | 许可与定位 | 来源 |
|---|---|---|---|---|
| **Muse Glimmer 1.5-30B**（UD GGUF Q5_K_M / INT4 QAT） | ~18–22 GiB；24GB 卡跑 512K（1M 需视觉卸载）；Ollama 19GB | ~43–45 tok/s（4090，24GB 横比）；4090 llama.cpp Q4_K+DFlash-2 190–222 tok/s（自有条件） | Apache-2.0 · 30B 稠密 1M+ 图文视频，**最接近 27B 使用位** | [姊妹仓](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks) · [24GB 横比](https://studiotvai.com/best-llms-for/24gb-vram) |
| **Qwen4-35B-A3B**（UD3.5 UD-Q2_K_XL / IQ4_XS） | 15.7GB（UD-Q2_K_XL，不含 Engram）/ ~21GB 4-bit（Engram 11.1 GiB 可 SSD 卸载） | RTX 5090 400–450 tok/s（UD3.5 + Unsloth Desktop）；4090 ~134–146 tok/s（IQ4_XS，24GB 横比） | Apache-2.0 · 同架构首发，不是 27B / Flash | [UD3.5 文档](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/unsloth-dynamic-3.5-ggufs) |
| **Qwen3.8-27B**（Q5_K_M / MXFP4 14.8GB） | ~18GB（Q5_K_M）；14.8GB MXFP4（AX8860 NPU 包） | ~41 tok/s（4090，24GB 横比）；16 路并发最高 575 tok/s（AX8860 NPU） | Apache-2.0 · 上代 27B 稠密，横比中编程档最优 | [24GB 横比](https://studiotvai.com/best-llms-for/24gb-vram) · [ModelScope](https://modelscope.cn/models/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp) |
| **Gemma 4 26B-A4B**（UD-Q5_K_M / UD GGUF） | ~16GB | ~142 tok/s（4090，24GB 横比）/ ~168 tok/s（aiunzipped Q4 估算） | Apache-2.0 · 26B MoE 4B 激活，速度与数学突出 | [24GB 横比](https://studiotvai.com/best-llms-for/24gb-vram) |
| **Inkling-2-Mini**（UD GGUF Q5_K_M） | ~16GB（24GB Mac / 16.8GB 可用档友好） | ~102 tok/s（4090，24GB 横比）/ ~199 tok/s（aiunzipped Q4 估算） | Apache-2.0 · 26B MoE 3.4B 激活，Apple 内存档首选之一 | [aiunzipped](https://aiunzipped.com/models/best/macbook-air-24gb) |
| **GLM-4.7-Flash 31B-A3.6B** / **Nemotron 3.5 Lightning 30B-A3B** | Q4_K_M / IQ4_XS，24GB 单卡 | ~161 / ~184 tok/s（4090，24GB 横比） | 小激活 MoE · Flash 路线低门槛参照 | [24GB 横比](https://studiotvai.com/best-llms-for/24gb-vram) |
| 🟡 **01-01 早期低比特线索**（无独立质量评测） | `QUASAR-QAT` Nano 95B-A7B MLX 2/3/4bit（3-bit 约 49GB，Apple 统一内存）；`Scientist42` Qwen4-35B-A3B DFlash2-OPD Q4_K_M GGUF | 未公布独立复现 | 仅登记观察，不进推荐档 | [QUASAR 3bit](https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit) |

---

## 📈 发布进度

![进度时间线 · 浅色](./archive/assets/qwen4-timeline-bar.svg#gh-light-mode-only)
![进度时间线 · 深色](./archive/assets/qwen4-timeline-bar-dark.svg#gh-dark-mode-only)

---

## 💾 本地部署账本

![显存账本 · 浅色](./archive/assets/qwen4-vram-ledger.svg#gh-light-mode-only)
![显存账本 · 深色](./archive/assets/qwen4-vram-ledger-dark.svg#gh-dark-mode-only)

上代 Qwen3.8-Flash-Next 已在 **RTX 5090 Laptop 24GB + 63.4GB RAM** 上实测跑通：IQ1_S 双路每路 104.8 tok/s，专家常驻显存 15.9 GiB、锁页内存 15.2 GiB、SSD 专家读取为 0。新 Flash 的参数与 n-gram 规模未公布，**这张账要等权重发布后重算**；历史数字全部保留在[实测档案](./archive/docs/qwen3.8-flash-next-benchmark-archive.md)。

---

## ⚔️ 基准对照：架构预览已经交棒

![基准对照 · 浅色](./archive/assets/qwen4-bench-duel.svg#gh-light-mode-only)
![基准对照 · 深色](./archive/assets/qwen4-bench-duel-dark.svg#gh-dark-mode-only)

厂商公布数据：35B-A3B 在 12 项核心评测中反超 125B / 6B 激活的 Flash-Next 共 6 项。这是**厂商自报基准**，不是本机实测；可用于判断「小激活量」路线的演进方向，不可直接换算为本地 tok/s。

---

## 🧪 证据分级

![证据分级 · 浅色](./archive/assets/qwen4-evidence-tiers.svg#gh-light-mode-only)
![证据分级 · 深色](./archive/assets/qwen4-evidence-tiers-dark.svg#gh-dark-mode-only)

---

## 🎯 观测源（真权重 / 真 model ID 只会从这些地方出）

| 优先级 | 源 | 地址 | 看什么 |
|:---:|---|---|---|
| 1️⃣ | Hugging Face @Qwen | `huggingface.co/Qwen` | 模型卡、权重、license |
| 2️⃣ | 魔搭社区 | `modelscope.cn/organization/Qwen` | 国内镜像、首发 |
| 3️⃣ | 阿里云百炼 | `help.aliyun.com` 模型列表 | `qwen4-flash` model ID 是否上线 |
| 4️⃣ | Qwen Code | `github.com/QwenLM` | `qwen4-flash` 客户端适配 PR |
| 5️⃣ | Qwen 博客 | `qwen.ai/blog` | 官方参数与发布日期 |

⚠️ **避坑**：Runware 页面把 `Qwen4-Flash` 标成「Released 16 Nov 2026」，但同页仍写 Coming soon，且无价格与额度；`Qwen4-Flash-Early` 只是第三方榜单标识，**都不是正式发布**。

---

## 📚 文档

- [项目总结](./archive/docs/project-summary.md) · [AI 交接文档](./archive/docs/ai-handoff.md)
- [证据日志](./archive/docs/qwen4-evidence-log.md) · [规格推导](./archive/docs/qwen4-spec-expectations.md)
- [Qwen3.8-Flash-Next 实测档案](./archive/docs/qwen3.8-flash-next-benchmark-archive.md)（原仓库 5090 实测全文，数据原样保留）· [English](./archive/docs/qwen3.8-flash-next-benchmark-archive.en.md)
- [同档参照：Muse Glimmer 1.5-30B / Mistral 5 Nano 95B / 同期开放模型](./archive/alternatives.zh.md)（[English](./archive/alternatives.md)）
- [完整迭代史（2026-09 → 11）](./archive/docs/history-legacy.md) · [原始结果数据](./archive/results/README.md)

---

> **免责声明**：聚合公开信息，不对未发布型号做确定性承诺。所有「预期」均标注证据等级；官方发布前请勿据此采购硬件。

- 姊妹仓：[qwen4-35b-a3b-benchmarks](https://github.com/lifeidle/qwen4-35b-a3b-benchmarks) · [mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks) · [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks) · [llm-quant-benchmarks](https://github.com/lifeidle/llm-quant-benchmarks) · [qwen4-27b-flash-air-forecast](https://github.com/lifeidle/qwen4-27b-flash-air-forecast)
