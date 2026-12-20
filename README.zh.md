# Qwen4 27B / Flash / Air Forecast

> 追踪 **Qwen4-27B / Flash / Air** 三个未发布档位的最新公开线索与预期表现 · 权重 / API 上线后切换为实测
> 当前阶段：**观察期** · 更新：2026-12-20 · [English](./README.md) · 本仓由 `qwen4-27b-forecast` 与 `qwen4-flash-air-forecast` 合并而来

## 🗂️ 本仓覆盖范围 / Scope

| 型号 | 位置 | 状态 |
|---|---|---|
| **Qwen4-27B** | [`qwen4-27b/README.md`](./qwen4-27b/README.md)（[English](./qwen4-27b/README.md)） | 观察期 · 权重未发布 |
| **Qwen4 Flash** | 本页（下方最新消息 / 规格 / 家族线路图 / 部署账本） | 观察期 · 无独立 model ID |
| **Qwen4 Air** | 本页 + [`qwen4-27b/README.md`](./qwen4-27b/README.md)（12-09 PR #9 线索） | 观察期 · 疑似代号，未证实 |

> 两仓原有 `archive/` 档案均完整保留：Flash / Air 的档案在本仓根目录 `archive/`，27B 的档案在 `qwen4-27b/archive/`。消息按证据分级（🟢 一手 / 🟡 线索 / 🔴 传闻 / ⚫ 空白），未发布型号不做数字外推。

---

## 🔴 最新消息（倒序 · 最新在最上）

![最新消息网格 · 浅色](./archive/assets/qwen4-news-grid.svg#gh-light-mode-only)
![最新消息网格 · 深色](./archive/assets/qwen4-news-grid-dark.svg#gh-dark-mode-only)

**当前判断（12-19）**：Qwen4 Flash **已官宣但尚未开放**——没有独立 model ID、权重、价格或参数表。12-18 爆料者 shaun 称自己掌握的是 Flash 的消息、**对 Air 并不确定**——既未证实也未否认 Air=Flash，社区关联仍属推测。家族已落地 Max（API）与 35B-A3B（开源权重），Flash 仍是下一档值得盯的发布窗口。

<details><summary>逐条消息与来源链接（点击展开）</summary>

| 时间 | 消息 | 等级 | 来源 |
|---|---|:---:|---|
| **12-20** | 阿姆斯特丹活动现场，千问团队研究科学家郭旭东转述 CTO 口径：**Qwen4 全系下周上线**（27B 同步登场）；Qoder 预告「下周新朋友」；社区在 qwen-code 代码里发现 `qwen4-omni-120b-think` 预埋配置。均为现场转述 / 社区挖掘，官方尚未公告 | 🟡 | 视频号「算力炼丹炉」现场转述 |
| **12-18** | 爆料者 shaun 被问及 `qwen4-air` 时表示：自己掌握的是 **Flash** 的消息，对 Air 并不确定；同期称 27B 仍在训练、并爆料 3000–4000 亿参数编程专用模型。官方口径仍无，Air 与 Flash 关系未定 | 🟡 | [智猩猩/网易](https://www.163.com/dy/article/LEEI00LJ0556KHRQ.html) |
| **12-12** | 百炼模型列表复查：仍无 `qwen4-flash` / `qwen4-air` / `qwen4-27b`；HF @Qwen 亦无对应权重（401 对照测试无信息量） | 🟢 | [Model list](https://www.alibabacloud.com/help/tc/model-studio/vision-model) |
| **12-09** | QwenLM/open-computer-use PR #9（0.30.0，已合并）出现未官宣型号 `qwen4-air`：OPCBench macOS 57/100 paired、R2 得分 80.47；0.29.0 已用其内测。**是否即 Flash 代号纯属社区推测**，官方无公告 | 🟢 | [PR #9](https://github.com/QwenLM/open-computer-use/pull/9) |
| **12-07** | 阿里云百炼模型列表仍只有 `qwen4-max` / `qwen4-35b-a3b` / `qwen3.8-flash`，无 `qwen4-flash` | 🟢 | [Model list](https://www.alibabacloud.com/help/tc/model-studio/vision-model) |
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
- [完整迭代史（2026-09 → 11）](./archive/docs/history-legacy.md) · [原始结果数据](./archive/results/README.md)

---

> **免责声明**：聚合公开信息，不对未发布型号做确定性承诺。所有「预期」均标注证据等级；官方发布前请勿据此采购硬件。

- 姊妹仓：[qwen4-35b-a3b-benchmarks](https://github.com/lifeidle/qwen4-35b-a3b-benchmarks) · [mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks) · [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks) · [llm-quant-benchmarks](https://github.com/lifeidle/llm-quant-benchmarks) · [qwen4-27b-flash-air-forecast](https://github.com/lifeidle/qwen4-27b-flash-air-forecast)
