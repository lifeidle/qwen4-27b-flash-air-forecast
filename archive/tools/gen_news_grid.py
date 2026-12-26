#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the two homepage news-grid SVGs (light/dark, hub + qwen4-27b).

One grid only: news cards in reverse chronological order. Qwen4 family news
(27B / Flash / Air) and non-Qwen same-tier alternatives share the same timeline;
alternatives are blue cards (grade='alt') placed on their release dates, so no
separate strip is needed. Vendor-reported scores are direction-only, not Qwen4
predictions.

Outputs:
  archive/assets/qwen4-news-grid.svg / -dark.svg
  archive/qwen4-27b/archive/assets/qwen4-news-grid.svg / -dark.svg
"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H = 1000, 930


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


THEMES = {
    'light': {
        'bg': '#FFFFFF', 'title': '#2C2C2A', 'sub': '#56564F', 'foot': '#6B6B66',
        'green': '#1D9E75', 'amber': '#BA7517', 'pink': '#D4537E',
        'green_bg': '#E1F5EE', 'amber_bg': '#FAEEDA', 'pink_bg': '#FBEAF0',
        'alt_bar': '#2563EB', 'alt_bg': '#EEF4FF', 'alt_title': '#1D4ED8',
        'alt_sub': '#3D4A5C',
    },
    'dark': {
        'bg': '#0D1117', 'title': '#E6EDF3', 'sub': '#B1BAC4', 'foot': '#8B949E',
        'green': '#3FB950', 'amber': '#D29922', 'pink': '#F85149',
        'green_bg': '#12261E', 'amber_bg': '#2A1F0D', 'pink_bg': '#2C1820',
        'alt_bar': '#1F6FEB', 'alt_bg': '#131D2E', 'alt_title': '#79C0FF',
        'alt_sub': '#B1BAC4',
    },
}
GRADE = {'green': ('green', 'green_bg'), 'amber': ('amber', 'amber_bg'),
         'pink': ('pink', 'pink_bg'), 'alt': ('alt_bar', 'alt_bg')}

# (date, grade, title, line1, line2, footer)
# grade: green=一手 / amber=线索 / pink=传闻 / alt=本地替代与 Qwen4 生态衍生（蓝色，按发布日插入）
HUB_NEWS = [
    ('12-26', 'green', '复查：下周窗口仅剩 2 天',
     'HF @Qwen 仍仅 35B-A3B / FP8',
     '仍无 27B / Flash / Air',
     '官方复查 · 一手'),
    ('12-25', 'green', '复查：下周窗口仅剩 3 天',
     'HF @Qwen 仍仅 35B-A3B / FP8',
     '仍无 27B / Flash / Air',
     '官方复查 · 一手'),
    ('12-24', 'alt', 'Ling-3.3-flash 560B-A25B',
     '蚂蚁开源 · MIT · 1M · 图文',
     '社区 GGUF 从 IQ2_S 171GB 起',
     'Flash 档新参照 · 25B 激活'),
    ('12-24', 'alt', 'Hy4.1 Flash 220B-A12B',
     '腾讯开源 · 1M · INT4 + GGUF',
     'Tencent Hy License（非 MIT）',
     'Flash 档新参照 · 12B 激活'),
    ('12-23', 'green', '复查：百炼仍只有两款 Qwen4',
     '定价页仅 qwen4-max / qwen4-35b-a3b',
     'HF @Qwen 仍无 27B / Flash / Air',
     '官方复查 · 一手'),
    ('12-22', 'alt', 'APUS Reflex4-10M 开源',
     '基于 Qwen4-35B-A3B · Apache-2.0',
     '35B-A3B · 10M · 6 榜 69.9% 第一',
     '96GB+ 完整版 / GGUF 37.5GB'),
    ('12-22', 'green', '复查：HF 仍无 27B / Flash',
     'HF @Qwen 最新仍是 35B-A3B / FP8',
     'Ollama qwen4 库仍为 35B-A3B',
     '官方复查 · 一手'),
    ('12-21', 'amber', 'Coder 版 27B-A3B 实为剪枝',
     'Qwen4-27B-A3B-Coder 剪掉 64/256 专家',
     '非官方 27B · 衍生自 35B-A3B',
     'HF 模型卡 · 一手'),
    ('12-20', 'amber', '阿姆斯特丹：全系下周上线',
     'CTO 口径（郭旭东转述）：全系 + 27B',
     '同步登场 · omni-120b 预埋配置',
     '现场转述 · 线索'),
    ('12-20', 'amber', '代码层梳理 27B 稠密线索',
     'Intel 旧 PR 真权重验 4-draft MTP',
     'HF Qwen4-27B-A3B-* 实为 35B 剪枝',
     '第三方梳理 · 线索'),
    ('12-18', 'amber', 'shaun：掌握 Flash，Air 未定',
     'Flash 消息在手 · Air=Flash 仍未定',
     '27B 仍在训练 · 取决于 RL 进展',
     '爆料 · 线索'),
    ('12-18', 'alt', 'Muse Glimmer 1.5-30B',
     '替代 27B 使用位 · Meta Apache-2.0',
     'AA 34 · DeepSWE 74.1 · TB 34.9 · Auto 65',
     '30B 稠密 · 1M · 24GB 可跑 · Ollama 19GB'),
    ('12-17', 'alt', 'Mistral 5 Nano 95B-A7B',
     'Flash 路线参照 · 非 Apache 许可',
     'AA 35.6–35.7 · Auto 70.2 · TB 32.8 · FC 28.2',
     '95B-A7B MoE · 1M · 全驻留≈55GiB'),
    ('12-12', 'green', '复查：仍无 Flash / Air',
     '百炼无 qwen4-flash',
     '也无 qwen4-air / qwen4-27b',
     '官方复查 · 一手'),
    ('12-09', 'green', 'qwen4-air 泄露',
     'open-computer-use PR #9',
     'OPCBench 57/100 · R2 80.47',
     'GitHub · 一手'),
    ('12-03', 'green', 'Qwen4-35B-A3B 开源',
     'Apache-2.0 · 1M 上下文 · 256 专家',
     '首开 35B-A3B 档（非 Flash）',
     '官方 · 一手'),
    ('11-26', 'amber', '第三方：无 Flash 正式型号',
     '无官方 model ID / 价格 / 额度',
     'Early 榜单 ≠ 正式产品',
     'KoalaAPI · 线索'),
    ('09-22', 'green', '云栖大会四档公布',
     'Max / Plus / Flash / 27B',
     'Qwen4 全系训练中 · 官方',
     '官方 · 一手'),
]

Q27_NEWS = [
    ('12-26', 'green', '复查：下周窗口仅剩 2 天',
     'HF @Qwen 仍仅 35B-A3B / FP8',
     '仍无 qwen4-27b 权重',
     '官方复查 · 一手'),
    ('12-25', 'green', '复查：下周窗口仅剩 3 天',
     'HF @Qwen 仍仅 35B-A3B / FP8',
     '仍无 qwen4-27b 权重',
     '官方复查 · 一手'),
    ('12-24', 'alt', 'Ling-3.3-flash 560B-A25B',
     '蚂蚁开源 · MIT · 1M · 图文',
     'Flash 档新参照 · 非 27B 同档',
     '25B 激活 · 8×H200 满 1M'),
    ('12-24', 'alt', 'Hy4.1 Flash 220B-A12B',
     '腾讯开源 · 1M · INT4 + GGUF',
     'Tencent Hy License（非 MIT）',
     'Flash 档新参照 · 12B 激活'),
    ('12-23', 'green', '复查：百炼仍只有两款 Qwen4',
     '定价页仅 qwen4-max / qwen4-35b-a3b',
     'HF @Qwen 仍无 27B / Flash / Air',
     '官方复查 · 一手'),
    ('12-22', 'alt', 'APUS Reflex4-10M 开源',
     '基于 Qwen4-35B-A3B · Apache-2.0',
     '35B-A3B · 10M · 6 榜 69.9% 第一',
     '96GB+ 完整版 / GGUF 37.5GB'),
    ('12-22', 'green', '复查：HF 仍无 27B 权重',
     'HF @Qwen 最新仍为 35B-A3B / FP8',
     'Ollama qwen4 库也无 27B',
     '官方复查 · 一手'),
    ('12-21', 'amber', 'Coder 版 27B-A3B 实为剪枝',
     'Qwen4-27B-A3B-Coder 剪掉 64/256 专家',
     '非官方 27B · 衍生自 35B-A3B',
     'HF 模型卡 · 一手'),
    ('12-20', 'amber', '阿姆斯特丹：27B 下周上线',
     '郭旭东转述 CTO 口径：全系下周上线',
     '27B 预计同步 · 官方仍未公告',
     '现场转述 · 线索'),
    ('12-20', 'amber', '代码层梳理：27B 稠密线索',
     'Intel 旧 PR 真权重验 4-draft MTP',
     'HF Qwen4-27B-A3B-* 实为 35B 剪枝',
     '第三方梳理 · 线索'),
    ('12-18', 'amber', '仍在训练：取决于 RL 进展',
     'shaun：27B 不采用 Engram',
     '否认 Loop 架构 · 日期未定',
     '爆料 · 线索'),
    ('12-18', 'alt', 'Muse Glimmer 1.5-30B',
     '27B 同级替代 · Meta Apache-2.0',
     'AA 34 · DeepSWE 74.1 · TB 34.9 · Auto 65',
     '30B 稠密 · 1M · 24GB 可跑 · Ollama 19GB'),
    ('12-17', 'alt', 'Mistral 5 Nano 95B-A7B',
     'Flash 路线参照 · 非 Apache 许可',
     'AA 35.6–35.7 · Auto 70.2 · TB 32.8 · FC 28.2',
     '95B-A7B MoE · 1M · 全驻留≈55GiB'),
    ('12-09', 'green', 'qwen4-air 泄露',
     'open-computer-use PR #9',
     'OPCBench 57/100 · R2 80.47',
     'GitHub · 一手'),
    ('12-04', 'green', '代码支持就位',
     'transformers v5.26.0 · Qwen4 stable',
     '示例 Qwen/Qwen4-27B',
     'HF / GitHub · 一手'),
    ('12-03', 'green', 'PR #51678 合并',
     '+6977 行 · 新增 qwen4 模型类',
     '稠密 27B 代码级线索',
     'GitHub · 一手'),
    ('12-01', 'amber', '三档点名 27B',
     '4B / 27B dense / 35B-A3B',
     '27B INT4 测于 Arc Pro B70',
     'OpenVINO · 线索'),
    ('09-22', 'green', '云栖大会官宣',
     'Qwen4 系列规划',
     '27B 列为开源权重档',
     '官方 · 一手'),
]


def card_style(T, grade):
    bar_key, fill_key = GRADE[grade]
    if grade == 'alt':
        return T['alt_bar'], T['alt_bg'], T['alt_title'], T['alt_sub'], T['alt_sub'], T['alt_title']
    return T[bar_key], T[fill_key], T['title'], T['sub'], T['sub'], T['foot']


def render(theme_name, cfg):
    T = THEMES[theme_name]
    news, headline, footer = cfg['news'], cfg['headline'], cfg['footer']
    out = [
        f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" xmlns="http://www.w3.org/2000/svg">',
        f'<title>{esc(cfg["title"])}</title>',
        '<desc>按时间倒序的消息卡片：Qwen4 家族（27B / Flash / Air）动态与非千问系同档替代模型。'
        '蓝色卡片为替代模型，按其发布日插入时间线；官方自报分只判方向，不是 Qwen4 预测。</desc>',
        '<style>text{font-family:system-ui,-apple-system,"Segoe UI","PingFang SC",sans-serif}</style>',
        f'<rect width="{W}" height="{H}" fill="{T["bg"]}"/>',
        f'<text x="24" y="30" font-size="19" font-weight="700" fill="{T["title"]}">{esc(cfg["title"])}</text>',
    ]
    # legend: green / amber / pink / blue(alternative)
    for x, label, key in [(600, '一手', 'green'), (660, '线索', 'amber'),
                          (720, '传闻', 'pink'), (780, '替代', 'alt_bar')]:
        col = T[key]
        out.append(f'<rect x="{x}" y="16" width="52" height="22" rx="11" fill="{col}"/>')
        out.append(f'<text x="{x+26}" y="31" font-size="12" font-weight="600" fill="#fff" text-anchor="middle">{label}</text>')

    # 11 cards: 3 columns x 4 rows, reverse chronological
    cols, cw, ch, gap, y0 = 3, 310, 131, 8, 48
    xs = [24, 350, 676]
    for i, (date, grade, title, l1, l2, foot) in enumerate(news):
        x = xs[i % cols]
        y = y0 + (i // cols) * (ch + gap)
        bar, fill, tcol, s1, s2, fcol = card_style(T, grade)
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{fill}" stroke="{bar}" stroke-width="0.7"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="28" rx="8" fill="{bar}"/>')
        out.append(f'<rect x="{x}" y="{y+18}" width="{cw}" height="10" fill="{bar}"/>')
        out.append(f'<text x="{x+12}" y="{y+20}" font-size="14" font-weight="700" fill="#fff">{esc(date)}</text>')
        if grade == 'alt':
            out.append(f'<rect x="{x+cw-64}" y="{y+5}" width="52" height="18" rx="9" fill="#fff" fill-opacity="0.22"/>')
            out.append(f'<text x="{x+cw-38}" y="{y+18}" font-size="11" font-weight="700" fill="#fff" text-anchor="middle">替代</text>')
        out.append(f'<text x="{x+12}" y="{y+50}" font-size="15" font-weight="700" fill="{tcol}">{esc(title)}</text>')
        out.append(f'<text x="{x+12}" y="{y+74}" font-size="12" fill="{s1}">{esc(l1)}</text>')
        out.append(f'<text x="{x+12}" y="{y+95}" font-size="12" fill="{s2}">{esc(l2)}</text>')
        out.append(f'<text x="{x+12}" y="{y+117}" font-size="11" fill="{fcol}">{esc(foot)}</text>')

    out.append(f'<text x="24" y="{H-16}" font-size="10" fill="{T["foot"]}">{esc(headline)}</text>')
    out.append(f'<text x="984" y="{H-16}" font-size="10" fill="{T["foot"]}" text-anchor="end">{esc(footer)}</text>')
    out.append('</svg>')
    return '\n'.join(out)


CONFIGS = {
    'hub': dict(
        title='Qwen4 家族最新消息 · 27B / Flash / Air · 倒序',
        news=HUB_NEWS,
        headline='详见 archive/alternatives.zh.md · 实测矩阵见各姊妹基准仓',
        footer='github.com/lifeidle/qwen4-27b-flash-air-forecast',
        out=os.path.join(ROOT, 'archive', 'assets'),
    ),
    'q27': dict(
        title='Qwen4-27B 最新消息 · 倒序',
        news=Q27_NEWS,
        headline='详见 ../alternatives.zh.md · 实测矩阵见各姊妹基准仓',
        footer='github.com/lifeidle/qwen4-27b-flash-air-forecast · qwen4-27b',
        out=os.path.join(ROOT, 'archive', 'qwen4-27b', 'archive', 'assets'),
    ),
}

for key, cfg in CONFIGS.items():
    for theme, suffix in [('light', ''), ('dark', '-dark')]:
        p = os.path.join(cfg['out'], 'qwen4-news-grid' + suffix + '.svg')
        io.open(p, 'w', encoding='utf-8').write(render(theme, cfg))
        print('written', p)
