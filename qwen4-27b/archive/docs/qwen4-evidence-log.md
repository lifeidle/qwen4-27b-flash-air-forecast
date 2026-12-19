# 证据追踪日志

> 每条消息标注证据等级与原始来源。等级定义见文末。
> 最后更新：2026-12-04

---

## ✅ 一手已核实（可直接引用）

| 日期 | 事件 | 来源 | 核实方式 |
|---|---|---|---|
| 2026-08 | Qwen3.8-Flash-Next 发布，125B MoE / 6B 激活，定义为 Qwen4 架构预览 | Qwen 官方 | 官方公告 |
| 2026-09-22 | 云栖大会官宣 Qwen4 系列，27B 列为开源权重档 | 云栖大会 | 官方 Keynote |
| 2026-10-26 | Intel 内核 PR #22 泄露 27B 架构线索 | `analytics-zoo/vllm-xpu-kernels` PR #22 | 虎嗅/AI前线原文报道；现 404 |
| 2026-11-16 | Qwen4-Max 发布，2.4T 总参 / 71B 激活 / 1M 上下文 / 仅 API | Qwen 官方 | 官方公告 + 多家媒体 |
| 2026-12-03 | transformers PR #51678「Add qwen4」合并，20 commits / +6977 行 | `huggingface/transformers` PR #51678 | 直接访问 PR 页面确认 |
| 2026-12-03 | transformers v5.26.0 发布，新增 Qwen4 / Qwen4 MoE 类 | GitHub Releases | Release note 确认 |
| 2026-12-04 | Qwen4-35B-A3B 正式开源，Apache 2.0，魔搭 + HF 上线 | Qwen 官方 | 财联社 / 第一财经 / 每经 / 证券时报 |
| 2026-12-04 | Hugging Face 官方博客发文《Welcome Qwen 4: Cutting-edge intelligence on-device》，主打端侧，未提 27B / 参数 / license / 日期 | Hugging Face Blog | 标题经多家转述核实；正文抓取受限 |
| 2026-12-04 | 35B-A3B 完整规格：256 专家、每层 8 路由 + 1 共享；语言 35B + n-gram 20B + MTP 2B；AA 智能指数 25 分，单任务成本 0.55 美元 | 智东西实测 + Artificial Analysis | [腾讯新闻](https://news.qq.com/rain/a/20261204A0925T00) |

### 35B-A3B 规格修正（12-04 新增）

- 此前社区推测「n-gram 嵌入 51B」来自 Qwen3.8-Flash-Next 的早期口径；**35B-A3B 官方口径为 n-gram 20B + MTP 2B**
- 这意味着 Qwen4 架构中 n-gram 模块规模可能按型号调整，不能直接用 Flash-Next 的数字外推 27B
- 27B 若走 dense 路线，大概率不含大规模 n-gram / MoE 专家模块，显存账需重算

### PR #51678 关键内容

- 作者：vasqu，合并时间 2026-12-03
- 新增类：`Qwen4ForCausalLM`（文本）、`Qwen4ForConditionalGeneration`（图像/视频）
- 示例 checkpoint：`Qwen/Qwen4-27B`
- 架构描述：Gated DeltaNet + Qwen Sparse Attention + GatedResidual + dense SwiGLU FFN
- 另有 Qwen4 MoE（Qwen4-Exp 技术报告），含 per-layer embeddings

### PR #22 关键内容（现 404，据虎嗅/AI前线存档）

- 标题：`Enable Qwen3.8-flash-next 8 cards fp8&int4 and optimize qwen4-27b`
- 作者：hzjane，10 commits / 56 files，已合并后被删
- 内核：TP2 FP8、TP1/TP2 INT4 的 SYCL/SYCL-TLA 实现
- 架构线索：5120 隐藏层、四路 Hyper-Connections、Sigmoid 门控、QSA 稀疏注意力
- 性能：8×B70，32K 输入首 token 延迟 37.41s → 21.84s（-42%）
- **重要限定**：PR 原文注明无 QSA 权重、未做端到端验证、QSA+MTP 未启用

---

## ⚠️ 社区推测（有代码线索，但非官方）

| 内容 | 线索来源 | 可信度 |
|---|---|:---:|
| 27B 保持 Dense 路线 | llama.cpp 开发者 adambenhassen 逆向对比 | 中 |
| 新增四路残差、Sigmoid 门控、QSA | PR #22 + llama.cpp 逆向 | 中 |
| 前馈网络中间维度可能缩减 | llama.cpp 逆向 | 低 |
| 低秩 640、24 query heads / 4 KV heads | Intel PR 代码线索转述 | 低 |
| 原生 4-token MTP | Intel XPU 内核 PR 线索 | 中 |
| 4bit 量化后 16–24GB 显存 | 社区估算 + 上代规格外推 | 中 |
| 上下文 1M 级 | 基于同代 35B-A3B 外推 | 低 |
| License 为 Apache 2.0 | 基于上代 Qwen3.8-27B 外推 | 低 |
| 35B-A3B 有 40 层 / 256 experts / 105GB BF16 | 已撤回的 AMD SGLang PR 转述；12-04 官方确认 256 专家属实，但 40 层 / 105GB 未证实 | 低（部分命中） |

---

## ❌ 已证伪 / 恶搞

| 内容 | 真相 | 处理 |
|---|---|---|
| HF 上的「Qwen4-27B-Preview」页面 | 瑞克摇恶搞页，源码自述「100% Rick, 0% 权重」，跑分全 99.9 | 不引用 |
| 「Qwen4-27B 对齐视频泄露」 | 帖子被版主删除，社区共识为玩笑 | 不引用 |
| 「从美国公司蒸馏」 | 无来源、无审计、无官方声明 | 不引用 |
| HF 上 52 个 Qwen4-27B 仓库 | 第三方抢注，零权重、零下载 | 避坑 |
| 各类「105GB 权重」「510 亿 n-gram 参数」等精确数字 | AI 内容农场互相转抄，无法回溯一手；12-04 官方口径 n-gram 为 20B，非 51B | 不引用 |
| 「Qwen4-27B 采用 Loop Transformer」（11-29 X @ItsmeAjayKV，9.2K 浏览） | 事实核查结论：引用链（Inkling 2 Mini 数据）属实，推断链零官方证据；推文把 27B 误读成「270」 | 不引用 |

---

## 证据等级定义

| 等级 | 定义 | 允许的用途 |
|:---:|---|---|
| 🟢 一手已核实 | 官方公告、官方代码、可直接访问的 PR / release | 可写入结论 |
| 🟡 社区推测 | 有代码或逆向线索，但非官方确认 | 仅作线索，须标注 |
| 🔴 未知 / 未证实 | 无可靠来源 | 不写入结论 |
| ⚫ 已证伪 | 明确为恶搞或无来源传闻 | 仅作避坑案例 |
