# 规格预期的推导过程

> 记录每个预期「从哪里来、怎么推的、可信度多少」。
> 这份文档的作用是：当官方规格发布时，逐条对照，看社区线索预测得准不准。

---

## 推导链

```mermaid
flowchart TD
    A["Qwen3.8-Flash-Next<br/>125B MoE / 6B 激活<br/>官方定义为 Qwen4 架构预览"] --> D["Qwen4-27B 架构预期"]
    B["Intel vllm-xpu-kernels PR #22<br/>27B Dense 内核代码"] --> D
    C["transformers PR #51678<br/>v5.26.0 官方文档"] --> D
    D --> E["隐藏层 5120"]
    D --> F["GDN + QSA 混合注意力"]
    D --> G["四路 Hyper-Connections"]
    D --> H["文本 + 图像 + 视频"]
```

---

## 逐项推导

### 1. Dense 稠密路线 · 可信度：中

- **依据**：PR #22 明确写 `Qwen4-27B Dense`，提供 TP1/TP2 INT4、TP2 FP8 内核
- **对照**：上代 Qwen3.8-27B 也是 Dense
- **反例风险**：官方从未确认 27B 是否换 MoE；今日开源的 35B-A3B 就是 MoE

### 2. 隐藏层 5120 · 可信度：中

- **依据**：PR #22 张量尺寸；llama.cpp 逆向对比确认与上代一致
- **反例风险**：前馈网络中间维度可能缩减（未证实）

### 3. GDN + QSA 混合注意力 · 可信度：中

- **依据**：PR #22 出现 QSA 稀疏注意力算子；transformers 官方文档写 `Gated DeltaNet and Qwen Sparse Attention`
- **关键限定**：PR #22 原文注明**没有 QSA 权重**，端到端验证未完成

### 4. 四路 Hyper-Connections · 可信度：中

- **依据**：PR #22 残差结构；llama.cpp 逆向发现 Sigmoid 输出门控
- **影响**：四路残差改变内部信息传递，现有 qwen3_5 推理实现无法直接加载，部分推测解码辅助模型需重训

### 5. 文本 + 图像 + 视频 · 可信度：高

- **依据**：transformers v5.26.0 官方文档直接用 `Qwen4ForConditionalGeneration` 演示图像与视频输入，示例 checkpoint 就是 `Qwen/Qwen4-27B`
- **这是目前最硬的一条规格预期**

### 6. 显存 16–24GB（INT4）· 可信度：中

- **依据**：27B × 0.5 byte = 13.5GB 理论下限，加 KV Cache 与激活开销
- **对照**：上代 Qwen3.8-27B 4bit ≈ 16GB，17GB GPU 可跑
- **注意**：PR #22 面向 SYCL/SYCL-TLA 内核（Intel GPU），**不代表普通消费级显卡已跑通**

### 7. 上下文 1M · 可信度：低

- **依据**：同为 Qwen4 新一代架构的 35B-A3B 支持百万上下文
- **风险**：27B 是否同配未知， Dense 模型长上下文成本更高

### 8. Apache 2.0 · 可信度：低

- **依据**：上代 Qwen3.8-27B 与今日 35B-A3B 均为 Apache 2.0
- **风险**：官方尚未公布 27B license

---

## 对照表（发布后填写）

| 项目 | 社区预期 | 官方实际 | 命中 |
|---|---|---|:---:|
| 架构 | Dense | — | — |
| 隐藏层 | 5120 | — | — |
| 注意力 | GDN + QSA | — | — |
| 残差 | 四路 HC | — | — |
| 多模态 | 文本/图像/视频 | — | — |
| 上下文 | 1M 级 | — | — |
| License | Apache 2.0 | — | — |
| INT4 显存 | 16–24GB | — | — |
