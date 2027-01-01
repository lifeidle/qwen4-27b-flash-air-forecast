# Qwen4 27B / Flash 同档参照：Muse Glimmer 1.5-30B 与 Mistral 5 Nano 95B

> 2027-01-01 · 相关页面：[Flash / Air 追踪](../README.zh.md) · [Qwen4-27B 追踪](./qwen4-27b/README.zh.md) · [English](./alternatives.md)
> 证据分级：🟢 一手（官方模型卡 / 官方文本表 / 官方仓库） · 🟡 线索 · 🔴 传闻 · ⚫ 空白。未发布型号不做数字外推。

## 为什么关注这两款（以及它们不是 Qwen4）

Qwen4 全系在 12-20 阿姆斯特丹现场被转述为「下周上线」（🟡 现场转述，官方未公告）；27B、Flash、Air 仍无权重、无 model ID。等待期间，12-17～18 开源的两款模型正好落在两个参照位：

- **Muse Glimmer 1.5-30B** ≈ Qwen4-27B 的使用位：约 30B **稠密**、1M+ 上下文、文本 / 图像 / 视频输入、**Apache-2.0**；官方 INT4 QAT 权重 + 1M KV ≈ 22.1 GiB，24GB 卡能跑 512K（1M 需把视觉编码器卸载到 CPU）。
- **Mistral 5 Nano 95B-A7B** ≈ Qwen4 Flash 的路线参照：95.2B 总参 / 6.7B 激活的**稀疏 MoE**、1M 上下文、文本 / 图像输入；全驻留约 55.4 GiB（建议 96GB 卡），24GB 卡需专家缓存 + 系统内存 / PCIe 预取；许可也不是 Apache。

> ⚠ 两者都不是 Qwen4。下列官方分来自各自的测试协议与推理档，**不能外推成 27B / Flash 的分数**，也不拼成绝对总榜；等官方权重落地后以本仓实测为准。

## 一、横向定位（已发布 vs 未发布）

| 维度 | Qwen4-27B（未发布） | Muse Glimmer 1.5-30B | Qwen4 Flash（未发布） | Mistral 5 Nano 95B-A7B | Mistral 5 Flash 422B-A24B |
|---|---|---|---|---|---|
| 发布 / 状态 | 观察期；12-20 现场称下周随全系上线（🟡） | 2026-12-18 开源（Meta Superintelligence Labs） | 观察期；无独立 model ID | 2026-12-17 开源（Mistral AI × NVIDIA，Preview） | 2026-12-18 开源（Preview） |
| 许可 | ⚫ 未知 | **Apache-2.0** | ⚫ 未知 | Mistral 5 Ecosystem Open-Weight License（基于修改版 MIT，非 Apache；年营收 >$1B 或托管服务需另签协议） | 同左 |
| 架构 / 参数 | 稠密（transformers Qwen4 代码，🟡）；官方参数未公布 | ~29.6B 稠密（含 ~1.8B 视觉编码器）+ Perception Encoder | ⚫ 未知；上代 Flash-Next = 125B MoE / 6B 激活 + 51B n-gram | 95.2B 总参 / 6.7B 激活 MoE（32 Gated DeltaProduct 线性 + 8 Sparse MQA，512 专家 top-10） | 422.1B 总参 / 24.1B 激活 MoE |
| 上下文 / 模态 | 多模态（transformers 代码）；上下文未官方 | 原生 1M+；文本 + 图像 + 视频 → 文本 | ⚫ 未知；上代 256K→1M | 原生 1M；文本 + 图像 | 原生 1M；文本 + 图像 |
| 官方基准（各自口径） | ⚫ 无 | AA v5.0.2 34；DeepSWE v1.1 74.1；TB 4.1 34.9；FrontierCode 26.2；AutomationBench 65.0；AA-Briefcase 1547 Elo | ⚫ 无 | AA v5.0.2 35.7（Ollama 文案 35.6）；AutomationBench 70.2；TB 4.1 32.8；FrontierCode 28.2 | AA v5.x 40.4；TB 4.1 44.4；AutomationBench 71.4；monorepo PR 77.2% |
| 本地门槛 | 等权重 | 24GB 可跑：UD-Q5_K_XL 21.78GB（Top-1 97.49%）或 INT4 QAT（1M KV ≈22.1 GiB） | 上代 Flash-Next 最低档 66GB+ | 24GB 需专家缓存 + 系统内存；全驻留 ~55.4 GiB（96GB 卡） | 422B 级，不适合本地消费卡 |

## 二、Muse Glimmer 1.5-30B：与 Qwen4-27B 最接近的本地替代

### 规格（🟢 Meta 官方模型卡 / 博客）
- 2026-12-18 发布，**Apache-2.0**；~29.6B 稠密（含 ~1.8B ViT-G/14 视觉编码器）+ Perception Encoder；52 层；输入文本 / 图像 / 视频，输出文本；1M+ 上下文。
- 权重形态：BF16 59.6GB；官方 GGUF Q4_K 17.4GB；INT4 16.0GB；NVFP4 17.4GB；Unsloth UD 13 档 10.74–29.61GB；QAT 权重与 BF16 参考是两个不同口径。
- 24GB 部署：官方给 **INT4 QAT 权重 + 1M KV ≈ 22.1 GiB**（另需 2.5–3.5 GiB 计算 / 激活缓冲）；24 GiB 卡可跑 512K，1M 需把视觉编码器卸载到 CPU；32GB 卡可 NVFP4 满 1M。

### 官方评测（Meta 官方同协议 5 模型表，xhigh；🟢 厂商自报）
| 基准 | 分数 |
|---|---:|
| AA Intelligence Index v5.0.2 | **34** |
| AA-Briefcase v1.1（Elo） | 1547 |
| DeepSWE v1.1 | 74.1 |
| Terminal-Bench 4.1 | 34.9 |
| FrontierCode-AA 2.0 | 26.2 |
| AutomationBench（AA） | 65.0 |
| Terminal-Bench-Science 0.1 | 18.1 |
| HLE Diamond | 24.7 |
| GDP.pdf | 26.8 |
| ALE v1.1 | 39.7 |
| OSWorld v2.1 | 32.1 |
| DeepSearchQA | 90.7 |
| VideoMME v2 | 66.0 |
| Chartography（orig / +Python） | 29.8 / 78.0 |

- 官方称同表 17 项中 15 项最优；每任务输出 **66.2K token**（Qwen4-35B-A3B 为 205.1K，少 68%）。均为厂商自报，未独立复现。
- 与本仓 12 项估算图的口径：仅 **tb / ds / fc / brief / auto** 5 项与 Qwen 官方表同名同协议；chart、video 口径不同，其余未公布。

### 本地速度与量化（各自条件，摘录自实测姊妹仓）
| 场景 | 配置 | 代表数字 |
|---|---|---|
| 24GB 单卡（代码） | RTX 4090 · llama.cpp · Meta QAD INT4 Q4_K + DFlash-2 | code 190–222 tok/s；100K 后 146.6；400K 后 78–118 |
| 24GB 高吞吐（短代码） | RTX 3090 · llama.cpp b13413 · Unsloth UD-IQ4_XS + DFlash-2 | short_code 576（low）/ 667（off）tok/s |
| 32GB 满 1M | RTX 5090 32GB · vLLM（Triton 融合、1M 上下文）· NVFP4 QAT | reasoning 341–376 / prose 161 / code 256–296 tok/s；C4 聚合 818–878 |
| 统一内存 | Apple M5 Max · muse-inference · INT4 QAT（官方） | 55.6 tok/s @128 输入 |
| 轻量 16GB | RTX 5060 Ti 16GB · NVFP4 / INT4 QAT | 54.9 tok/s |

- 量化后估算（本仓统一口径）：满血 AA 六项 index 78.8；24GB 内最优档 UD-Q5_K_XL（21.78GB，Top-1 97.49%）→ 估算 76.8；更轻的 UD-IQ4_XS（15.68GB，94.86%）→ 估算 74.7。
- **Ollama 上架（12-20）**：`ollama run muse-glimmer-1.5`，默认 19GB（4-bit）、1M 上下文、文本 / 图像；Ollama 页写明 24GB GPU / 32GB Mac 可跑，支持工具调用与 low / medium / high / xhigh 推理档，基准表与 Meta 官方一致（AA 34 / DeepSWE 74.1 / TB 4.1 34.9 / Auto 65.0 / OSWorld 32.1 / HLE 24.7）。
- 完整 75 条实测 / 量化 × 硬件 × 引擎矩阵：[muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks)。

## 三、Mistral 5 Nano 95B-A7B：Flash 路线的稀疏 MoE 参照

### 规格（🟢 Mistral 官方模型卡 / 实测姊妹仓）
- 2026-12-17 发布 Preview；**Mistral 5 Ecosystem Open-Weight License**（基于修改版 MIT；非 Apache；年营收 >$1B 或对外提供托管服务需另签协议，用前读条款）。
- 95.2B 总参 / 6.7B 激活 MoE；40 层（32 层 Gated DeltaProduct 线性 + 8 层 Sparse MQA，512 路由专家 top-10）；原生 1M 上下文；文本 + 图像输入。
- 权重：原生 MXFP4 experts + Q8_0 trunk（chonk.cpp 全驻留峰值 ~55.4 GiB）；Magnitude GGUF：MXFP4 58.5GB 无损 / IQ3_XXS 41.0GB（Top-1 95.04%）/ IQ2_XXS 29.7GB（91.10%）；Unsloth UD 6 档 26.76–58.02GB（Top-1 81.84–100，参考 UD-Q8_K_XL 无损）。
- 24GB 不能全驻留：chonk.cpp `Q8_0 trunk + MXFP4 experts + MTP-2` 在 RTX 3090 108.2 / 4090 112.2 tok/s（同权重 stock llama.cpp 仅 37.2；2.45× 来自专家缓存 + PCIe 预取，需要足够系统内存）。全驻留 RTX PRO 6000 96GB：266.3 tok/s；RTX 5090 32GB：122；RTX A4000 16GB：54.4；RTX 3060 12GB：18.3。

- **Ollama 上架（12-21）**：`ollama run mistral-5-nano`，提供 53–54GB（`q4_K_M` 53GB / `bf16` 59–60GB / MLX NVFP4 54GB）多档，1M 上下文；同门 `mistral-5-flash`（232–234GB；Q4_K_M 232GB / BF16 255GB / MLX NVFP4 234GB）同步上架。

### 官方评测（Mistral 官方 AA v5.0.2 表，对比 Inkling 2 Small；🟢 官方自报）
| 基准 | 分数 |
|---|---:|
| AA Intelligence Index v5.0.2 | **35.7**（Ollama 页文案 35.6） |
| AutomationBench | 70.2 |
| Terminal-Bench 4.1 | 32.8 |
| FrontierCode 2.0 | 28.2 |
| AA-Briefcase | 54.6（百分制口径，非 Elo，勿与他行 Elo 混读） |
| GDP.pdf | 23.6 |
| HLE Diamond | 24.6 |
| TB-Science | 18.1 |

- 缺 DeepSWE 等同协议分；无逐档下游基准保持率表——本仓估算图仅以 Unsloth Top-1 保真度、同名同协议 3 项（tb / fc / auto）把它标进（虚线 / 部分覆盖）。
- Mistral 公告 / Ollama 页补充（🟢 官方自报，另一组评测）：hard real-world agentic tasks 66.7%、Mistral monorepo PRs（200 个真实 PR pass@1）68.3%、internal frontend 68.8%、AA Cyber Index 64、CritPt v2 hard 40；对比 Mistral 5 Flash 分别为 72.1% / 77.2% / 74.6% / 65 / 54。
- 全驻留 chonk.cpp 质量示例：LiveCodeBench v6 89.1%（156/175）、GPQA-D 82.3%（163/198）。
- 完整 43 条实测 / 量化 × 硬件 × 引擎矩阵：[mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks)。

### 与 Qwen4 Flash 的对照意义
同样走「大总参 + 小激活」稀疏 MoE + 1M 上下文路线；Nano 95B-A7B 总参比上代 Flash-Next（125B+51B n-gram）还小，但 24GB 单卡仍不能全驻留。同门更大的 **Mistral 5 Flash 422B-A24B**（422.1B / 24.1B 激活）更贴近 Qwen4 Flash 的体量级。⚠ 许可与 Preview 状态限制商用。

## 四、同期其他值得留存的开源动态（12-18～19，🟢 HF 模型卡）

| 模型 | 发布 / 许可 | 规格 | 官方要点 | 与我们的关系 |
|---|---|---|---|---|
| **Mistral 5 Flash 422B-A24B Preview** | 12-18 · Mistral · 同 Nano 生态许可 | 422.1B 总参 / 24.1B 激活 MoE；1M；图文 | AA v5.x 40.4；TB 4.1 44.4；AutomationBench 71.4；monorepo PR 77.2%；CritPt 54；Cyber 65；Ollama 232–234GB（Q4） | Qwen4 Flash 的直接参照档（体量过大，非消费卡；Ollama 已上架） |
| **INTELLECT-4** | 12-19 · Prime Intellect · **MIT** | 284B 总参 / 13B 激活 MoE；1M；基于 DeepSeek-V4-Flash-Base 后训练 | 官方自报均值 54.3%（coding 43.2% / knowledge 62.0%）；原生递归语言模型（RLM）agent 定位 | 大 MoE Flash 档参照；MIT 许可 |
| **Nemotron-Labs Cascade-3-30B-A3B** | 12-19 · NVIDIA · OpenMDW 1.1 | 31.6B 总参 / ~3B 激活混合 Mamba+MoE+attention；1M；agentic coding | 官方主打 agentic coding（自报评分见模型卡，测试协议不同） | 30B 级稀疏 coding 路线；BF16 约 63GB，24GB 需量化 / offload |

### 观察中：Kimi K3.2 Flash（12-22 发布，🟡 权重尚未落地）

- 月之暗面 12-22 推出首款 Flash 档模型：**1.05M 上下文、原生文本 / 图像 / 视频输入**；官方自报 Terminal-Bench 4.1 60.6%（对比 DeepSeek-V4.1-Flash-1214 61.1%）、APEX-Agents 76.2%；第三方 AA 智能指数 44 / 编程 47，登上 Arena 网页编程榜前五；API ¥2 / ¥8 每百万 token（$0.30 / $1.20，缓存输入 $0.006）；已适配华为昇腾 950DT、平头哥真武 M890。
- 官方称「未来几周内上线 API 并公开模型权重」；但截至 **01-01 HF `moonshotai` 组织仍无该仓库**，第三方目录已预标 Modified MIT / vLLM / SGLang。权重落地前**不作为本地替代**，仅作 Flash 档观察对象；届时再补规格、显存门槛与实测。

### 新开源：中国电信 Xing4.1-Flash（12-30，🟢 Apache-2.0）

- **规格**：285B 总参 / 17B 激活稀疏 MoE、原生 1M 上下文、文本；8192×昇腾 910C + MindSpore 全程国产算力训练；45 层「矮胖型」结构，MLA + DSA + IndexShare（每 4 层共享一组 Top-K 索引，组内 Indexer 执行次数 −75%）；定制 Agent/代码词表（Agent token 压缩 +16%、Coding +23%）。
- **分数与门槛**：AA 智能指数 **33**（高于 DeepSeek-V4.1-Flash-1017 的 31、Hy4 的 32），官方 SWE-Bench ProMax 65.6；PyTorch safetensors / MindSpore 权重，Transformers / vLLM / SGLang 可加载，**BF16 约需 8×80GB**，社区已有早期 GGUF / NVFP4 量化。Flash 档开源新参照，但非消费级单卡。
- **来源**：[HF 官方模型卡](https://huggingface.co/XingChen-AGI/Xing4.1-Flash) · [电子技术应用](https://chinaaet.cn/article/3000183212)。

> 以上均只作情报 / 选型参照，不进 Qwen4 估算线，也不与 Muse / Nano 做绝对分横比。

## 五、Qwen4 生态首个重要衍生：APUS Reflex4-10M（12-22，🟢 HF 模型卡）

> 这是**第一款明确基于 Qwen4 权重开源的第二方模型**，不是 Qwen4-27B / Flash 本身，但说明 Qwen4 生态已开始生长；对「等 27B / Flash 期间用什么」也有实际参考价值。

- **身份**：APUS AI（麒麟合盛）12-21/22 发布，[`apus-ailab/APUS-Reflex4-10M`](https://huggingface.co/apus-ailab/APUS-Reflex4-10M)，**`base_model: Qwen/Qwen4-35B-A3B`**，Apache-2.0；35B-A3B 稀疏 MoE（57.24B safetensors），文本 + 图像，面向本地通用智能体决策。
- **架构**：在 Qwen4-35B-A3B 上做分层精调（非全量重训），加 64M 决策头、六槽隐循环（T1/T2/T3，零 CoT），APUS-HASA 稀疏注意力 + APUS-FlashKV 将 KV 分层下沉到 RAM / NVMe，把原生 1M 上下文扩到 **10M token**。
- **官方评测（APUS 自报，同表对比，🟢 厂商自报）**：6 项长上下文基准（AA-LCR / MRCR v2 / LongBench-Pro / RULER-13 / LongMemEval / BEAM-1M，631 题）等权宏均 **69.9% 第一**，高于基座 Qwen4-35B-A3B 的 69.5%、Qwen3.8-27B 的 68.3%；AA-LCR 81.0（vs 77.0 / 80.0）、MRCR v2 63.6（vs 62.1 / 58.9）、GPQA-Diamond 87.4；AutomationBench 1.5 任务通过率 90.0% vs 基座 80.0%（+10pp）。
- **本地门槛**：完整 `unified` 版需 Linux x86-64 + 96GB+ NVIDIA GPU（已在 H200 141GB 验证），权重约 115GB；满血 10M 还建议 256GB+ 主机内存与约 245GiB NVMe（预检要求 202GiB 文档生成 / 242GiB 长决策 scratch）。官方另提供 [`APUS-Reflex4-GGUF-Q4_K_M`](https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M)（约 37.5GB）与 [`APUS-Reflex4-MLX-4bit`](https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit)（约 33.2GB），16GB Mac 可跑日常任务。
- **能力边界（重要）**：`vllm` / `sglang` 只激活 ≤1M 的 APUS-HASA 稀疏注意力（聊天与工具调用）；64M 决策头、六槽隐循环、1M–10M FlashKV NVMe 卸载需 `unified` 模式。量化版常规窗口 4096 token，长文档模式实验性，百万 / 千万上下文尚未端到端验证。
- **与 Qwen4 的关系**：不是 27B，也不是 Flash；它是 Qwen4-35B-A3B 的 agentic 长上下文衍生。若要「Qwen4 生态 + 超长记忆 + 本地决策」，这是目前唯一已开源权重的选项；若要最接近 Qwen4-27B 的通用 30B 稠密档，仍看 Muse Glimmer 1.5-30B。

## 六、Flash 档新替代：腾讯 Hy4.1 Flash 220B-A12B（12-24，🟢 官方模型卡）

> 与 Qwen4 Flash 的「大总参、小激活、1M 上下文」路线高度一致，是目前除 Mistral 5 Nano / Flash 422B 外最值得对照的 Flash 档开放权重模型。**许可纠正**：部分 12-25 报道称 MIT，但 HF 官方模型卡写明为 **Tencent Hy License**（`license: other`），商用前须读条款。

- **官方权重**：[`tencent/Hy4.1-flash`](https://huggingface.co/tencent/Hy4.1-flash)（Instruct，12-22 建 / 12-24 更新）、[`tencent/Hy4.1-flash-INT4`](https://huggingface.co/tencent/Hy4.1-flash-INT4)（INT4 量化）、[`AngelSlim/Hy4.1-flash-GGUF`](https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF)（12-24）；[GitHub](https://github.com/Tencent-Hunyuan/Hy4.1-flash) · [ModelScope](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)。
- **规格**：约 **220B 总参（含 63.5B Engram）**，主干 155.5B（不含 Engram / ViT 0.43B / DFly2.1 0.85B），每 token 激活 **约 12B**（文本 11.3B + 视觉 0.43B）；42 层（1 dense + 41 MoE），LatentMoE 每层 512 路由专家选 16 + 1 共享，SWA + IndexPool 稀疏注意力 1:3，MLA，1M 上下文，原生文本 + 图像；内置 5 层 DFly2.1 草稿模型（0.85B，复用主模型 KV cache，零额外 KV 显存）。
- **官方评测（各自口径，🟢 厂商自报）**：OSWorld 2.1 任务成功率 **74.9%**（比 Hy4 Flash +6.8pp）；PPT / Word / 表格处理与前端生成（SVG、2D 动画、Code2Img）显著提升；预训练 few-shot 表 MMLU 88.7、MMLU-Pro 71.1、SuperGPQA 57.8、C-Eval 92.0（同表 Hy4 Base 分别为 91.6 / 73.9 / 62.7 / 95.0）。**与 Qwen4 12 项同协议表无直接对应项，不拼绝对分**。
- **部署**：生产建议 vLLM（`vllm/vllm-openai:hy41-flash` 镜像）或 SGLang，官方给出 [vLLM recipe](https://recipes.vllm.ai/tencent/Hy4.1-flash) 与 [SGLang cookbook](https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4.1-flash)；量化工具 AngelSlim。12-24 起社区已有 GGUF / Basalt / REXL3 等衍生量化，但多为 0–2 赞早期版本，尚无横比数据。
- **与 Qwen4 Flash 的关系**：体量（220B-A12B、1M、多模态、Engram + 稀疏注意力）与 Qwen4 Flash 的预期路线最接近，但**不是 Qwen4**，且许可非 Apache；若等 Qwen4 Flash 期间要预演 220B 级稀疏 MoE + 1M，这是目前最直接的参照之一。

## 七、Flash 档又一 MIT 参照：蚂蚁 Ling-3.3-flash 560B-A25B（12-24，🟢 官方模型卡）

- **官方权重**：[`inclusionAI/Ling-3.3-flash`](https://huggingface.co/inclusionAI/Ling-3.3-flash)（12-24 建，12-25 更新；**MIT 许可**，FP8 safetensors 564.5B）、[ModelScope](https://modelscope.cn/models/inclusionAI/Ling-3.3-flash)，另有同组织 `Ling-3.3-flash-dspark`。社区 12-25～26 已有 GGUF / NVFP4 / MLX 量化（如 [Xylolabs GGUF](https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF)，IQ2_S 约 171GB，仍需自编译 llama.cpp 分支）。
- **规格**：**560B 总参 / 25B 激活**，Hybrid-linear MoE（72 层、512 路由专家选 8 + 1 共享、4 层 dense），原生 **1M 上下文**，图文输入（`bailing_moe_v3_vl`）。
- **官方评测（与 Ling-3.2-flash 同表自报，🟢 厂商自报）**：Terminal-Bench-Science 0.1 19.1% → **39.0%**；HLE Diamond 18.5 → **37.1**；GDP.pdf 24.8% → **38.0%**；AA-Omniscience 幻觉率降低 40%。**与 Qwen4 12 项同协议表无直接对应项，不拼绝对分**。
- **本地门槛**：官方 SGLang 配方为 8×141GB H200/B200（TP8，原生 1M）或 4×GB300（TP4）；社区量化版 IQ2_S 已 171GB，**不属于消费级单卡**。
- **与 Qwen4 Flash 的关系**：大总参小激活 + 1M + 多模态的 Flash 档参照，且 **MIT 许可**比 Hy4.1 Flash（Tencent Hy License）与 Mistral 5 Nano（生态许可）更宽松；但体量翻倍、本地部署门槛更高。同期 12-22 的 `inclusionAI/Agent-Venus-125BA6B` / `35BA3B` 也可作 Agent 路线旁参。

## 八、怎么用、不该怎么用

- 现在就要 **30B 级、24GB 可跑、1M 上下文、多模态** → **Muse Glimmer 1.5-30B**（Apache-2.0，商用最省心）；要满 1M 流畅可看 32GB 5090 NVFP4 配置。
- 要预演 **稀疏 MoE + 1M 上下文 + agentic workflow**，且有 64GB+ 内存 / 96GB 卡 → **Mistral 5 Nano 95B-A7B**；注意基于改版 MIT 的生态许可（非 Apache）与 Preview 状态。
- 要预演 **Qwen4 生态 + 超长记忆 + 本地 Agent 决策** → **APUS Reflex4-10M**（基于 Qwen4-35B-A3B，Apache-2.0，10M 上下文；完整版 96GB+，量化版 MLX 33.2GB / GGUF 37.5GB）；注意量化版未端到端验证百万/千万上下文。
- 要预演 **220B 级大总参小激活 + 1M 上下文 + 多模态**（最接近 Qwen4 Flash 预期路线）→ **腾讯 Hy4.1 Flash 220B-A12B**（Tencent Hy License，非 Apache / 非 MIT；官方 INT4 + GGUF + vLLM/SGLang 配方）。
- 要 **MIT 许可的 Flash 档大 MoE**（但接受多卡门槛）→ **蚂蚁 Ling-3.3-flash 560B-A25B**（1M、图文、8×H200 满 1M；社区 IQ2_S 约 171GB）。
- **不该做**：把 Muse / Nano / Reflex4 / Hy4.1 Flash / Ling-3.3-flash 的官方自报分当作 Qwen4-27B / Flash 的预测；把不同发布方 / 推理档 / harness 的分数拼成总榜；把 24GB offload 速度当作全驻留速度。
- 等 Qwen4 权重落地后，本仓和姊妹仓会按同一「量化 × 硬件 × 引擎」方法补实测并切换主页。

## 九、来源与延伸

- Muse：[HF 模型卡](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) · [Meta 博客](https://research.meta.ai/blog/muse-glimmer-1-5) · [Ollama](https://ollama.com/library/muse-glimmer-1.5) · [Unsloth GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF) · 实测矩阵：[muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks)
- Nano：[HF 模型卡](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) · [Ollama](https://ollama.com/library/mistral-5-nano) · [Magnitude GGUF](https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF) · 实测矩阵：[mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks)
- APUS Reflex4-10M：[HF 模型卡](https://huggingface.co/apus-ailab/APUS-Reflex4-10M) · [部署指南](https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/docs/GUIDE.md) · [GGUF Q4_K_M](https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M) · [MLX 4bit](https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit) · [智东西报道](https://www.163.com/dy/article/LEPFHPK505568W0A.html)
- 12-22 第三方核查（百炼定价页仅两款 Qwen4）：[Yotta Labs](https://www.yottalabs.ai/post/qwen-4-flash-release-date-what-is-confirmed)
- Ling-3.3-flash：[HF 官方](https://huggingface.co/inclusionAI/Ling-3.3-flash) · [ModelScope](https://modelscope.cn/models/inclusionAI/Ling-3.3-flash) · [SGLang Cookbook](https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash) · [Xylolabs GGUF](https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF)
- Hy4.1 Flash：[HF Instruct](https://huggingface.co/tencent/Hy4.1-flash) · [HF INT4](https://huggingface.co/tencent/Hy4.1-flash-INT4) · [官方 GGUF](https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF) · [GitHub](https://github.com/Tencent-Hunyuan/Hy4.1-flash)
- 统一估算与开放模型全景：[llm-quant-benchmarks](https://github.com/lifeidle/llm-quant-benchmarks)（open-models 全景 + 按基准估算图）
- Flash 422B：[HF](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) · [Ollama](https://ollama.com/library/mistral-5-flash) · INTELLECT-4：[HF](https://huggingface.co/PrimeIntellect/INTELLECT-4) · Cascade-3：[HF](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- Ollama 库页（12-20/21 上架）：[muse-glimmer-1.5](https://ollama.com/library/muse-glimmer-1.5) · [mistral-5-nano](https://ollama.com/library/mistral-5-nano) · [mistral-5-flash](https://ollama.com/library/mistral-5-flash)
