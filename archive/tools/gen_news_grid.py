#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the two homepage news-grid SVGs (light/dark, hub + qwen4-27b).

Each has an alternatives strip at top: non-Qwen same-tier models (Muse Glimmer
1.5-30B / Mistral 5 Nano 95B-A7B) as a standalone selection hint, clearly
labelled vendor-reported scores and "not a Qwen4 prediction". Below: latest news
cards, newest first.

Outputs:
  archive/assets/qwen4-news-grid.svg / -dark.svg
  qwen4-27b/archive/assets/qwen4-news-grid.svg / -dark.svg
"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H = 1000, 628


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


THEMES = {
    'light': {
        'bg': '#FFFFFF', 'title': '#2C2C2A', 'sub': '#56564F', 'foot': '#6B6B66',
        'green': '#1D9E75', 'amber': '#BA7517', 'pink': '#D4537E',
        'green_bg': '#E1F5EE', 'amber_bg': '#FAEEDA', 'pink_bg': '#FBEAF0',
        'alt_bg': '#EEF4FF', 'alt_stroke': '#2563EB', 'alt_head': '#2563EB',
        'alt_card': '#FFFFFF', 'alt_card_stroke': '#BCD0FF', 'alt_accent': '#1D4ED8',
        'alt_muted': '#3D4A5C',
    },
    'dark': {
        'bg': '#0D1117', 'title': '#E6EDF3', 'sub': '#B1BAC4', 'foot': '#8B949E',
        'green': '#3FB950', 'amber': '#D29922', 'pink': '#F85149',
        'green_bg': '#12261E', 'amber_bg': '#2A1F0D', 'pink_bg': '#2C1820',
        'alt_bg': '#131D2E', 'alt_stroke': '#1F6FEB', 'alt_head': '#1F6FEB',
        'alt_card': '#182434', 'alt_card_stroke': '#2F4766', 'alt_accent': '#79C0FF',
        'alt_muted': '#B1BAC4',
    },
}
GRADE = {'green': ('green', 'green_bg'), 'amber': ('amber', 'amber_bg'), 'pink': ('pink', 'pink_bg')}

ALT_CARDS = [
    (38, 'Muse Glimmer 1.5-30B', '≈ Qwen4-27B 使用位',
     'Meta 12-18 开源 · Apache-2.0 · 30B 稠密 · 1M · 图文/视频',
     'AA 34 · DeepSWE 74.1 · TB 4.1 34.9 · Auto 65.0',
     '24GB 可跑（INT4 QAT + 1M KV≈22.1GiB）· Ollama 19GB 已上架'),
    (506, 'Mistral 5 Nano 95B-A7B', '≈ Qwen4 Flash 路线参照',
     'Mistral 12-17 开源 · 95.2B-A7B MoE · 1M · 图文 · 非 Apache',
     'AA 35.6–35.7 · Auto 70.2 · TB 4.1 32.8 · FC 28.2',
     '全驻留≈55.4GiB（96GB 卡）· 24GB 需专家缓存 · Ollama 53GB 已上架'),
]

HUB_NEWS = [
    ('12-21', 'green', '复查：HF 仍无 27B / Flash',
     'HF @Qwen 最新仍是 35B-A3B / FP8',
     'Ollama qwen4 库仍为 35B-A3B',
     '官方复查 · 一手'),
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
    ('12-21', 'green', '复查：HF 仍无 27B 权重',
     'HF @Qwen 最新仍为 35B-A3B / FP8',
     'Ollama qwen4 库也无 27B',
     '官方复查 · 一手'),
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


def render(theme_name, cfg):
    T = THEMES[theme_name]
    news, alt_header, headline, footer = cfg['news'], cfg['alt_header'], cfg['headline'], cfg['footer']
    out = [
        f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" xmlns="http://www.w3.org/2000/svg">',
        f'<title>{esc(cfg["title"])}</title>',
        '<desc>顶部为等 Qwen4 期间可用的同档替代模型（Muse Glimmer 1.5-30B / Mistral 5 Nano 95B-A7B，官方自报分只判方向）；下方为按时间倒序的消息卡片，颜色标注证据等级。</desc>',
        '<style>text{font-family:system-ui,-apple-system,"Segoe UI","PingFang SC",sans-serif}</style>',
        f'<rect width="{W}" height="{H}" fill="{T["bg"]}"/>',
        f'<text x="24" y="30" font-size="19" font-weight="700" fill="{T["title"]}">{esc(cfg["title"])}</text>',
    ]
    for x, label, key in [(700, '一手', 'green'), (760, '线索', 'amber'), (820, '传闻', 'pink')]:
        col = T[key]
        out.append(f'<rect x="{x}" y="16" width="52" height="22" rx="11" fill="{col}"/>')
        out.append(f'<text x="{x+26}" y="31" font-size="12" font-weight="600" fill="#fff" text-anchor="middle">{label}</text>')

    # alternatives strip
    ay, ah = 46, 154
    out.append(f'<rect x="24" y="{ay}" width="952" height="{ah}" rx="8" fill="{T["alt_bg"]}" stroke="{T["alt_stroke"]}" stroke-width="0.8"/>')
    out.append(f'<rect x="24" y="{ay}" width="952" height="30" rx="8" fill="{T["alt_head"]}"/>')
    out.append(f'<rect x="24" y="{ay+20}" width="952" height="10" fill="{T["alt_head"]}"/>')
    out.append(f'<text x="36" y="{ay+20}" font-size="13.5" font-weight="700" fill="#fff">{esc(alt_header)}</text>')
    for cx, name, role, l1, l2, l3 in ALT_CARDS:
        cw = 456
        out.append(f'<rect x="{cx}" y="{ay+38}" width="{cw}" height="106" rx="6" fill="{T["alt_card"]}" stroke="{T["alt_card_stroke"]}" stroke-width="0.6"/>')
        out.append(f'<text x="{cx+12}" y="{ay+60}" font-size="15" font-weight="700" fill="{T["title"]}">{esc(name)}</text>')
        out.append(f'<text x="{cx+cw-12}" y="{ay+60}" font-size="11.5" font-weight="600" fill="{T["alt_accent"]}" text-anchor="end">{esc(role)}</text>')
        out.append(f'<text x="{cx+12}" y="{ay+82}" font-size="11.5" fill="{T["alt_muted"]}">{esc(l1)}</text>')
        out.append(f'<text x="{cx+12}" y="{ay+103}" font-size="12" fill="{T["title"]}">{esc(l2)}</text>')
        out.append(f'<text x="{cx+12}" y="{ay+126}" font-size="11.5" fill="{T["alt_accent"]}">{esc(l3)}</text>')

    # news cards (3 x 3)
    cols = 3
    cw, ch, gap, y0 = 310, 116, 12, 214
    xs = [24, 350, 676]
    for i, (date, grade, title, l1, l2, foot) in enumerate(news):
        x = xs[i % cols]
        y = y0 + (i // cols) * (ch + gap)
        bar, fill = GRADE[grade]
        col = T[bar]
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{T[fill]}" stroke="{col}" stroke-width="0.6"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="28" rx="8" fill="{col}"/>')
        out.append(f'<rect x="{x}" y="{y+18}" width="{cw}" height="10" fill="{col}"/>')
        out.append(f'<text x="{x+12}" y="{y+20}" font-size="14" font-weight="700" fill="#fff">{esc(date)}</text>')
        out.append(f'<text x="{x+12}" y="{y+49}" font-size="15" font-weight="700" fill="{T["title"]}">{esc(title)}</text>')
        out.append(f'<text x="{x+12}" y="{y+70}" font-size="12.5" fill="{T["sub"]}">{esc(l1)}</text>')
        out.append(f'<text x="{x+12}" y="{y+88}" font-size="12.5" fill="{T["sub"]}">{esc(l2)}</text>')
        out.append(f'<text x="{x+12}" y="{y+107}" font-size="11.5" fill="{T["foot"]}">{esc(foot)}</text>')

    out.append(f'<text x="24" y="{H-16}" font-size="10" fill="{T["foot"]}">{esc(headline)}</text>')
    out.append(f'<text x="984" y="{H-16}" font-size="10" fill="{T["foot"]}" text-anchor="end">{esc(footer)}</text>')
    out.append('</svg>')
    return '\n'.join(out)


CONFIGS = {
    'hub': dict(
        title='Qwen4 Flash 最新消息 · 倒序',
        alt_header='替代选择 · 非千问系同档模型（等 Qwen4 期间可先选；官方自报分只判方向，不是 Qwen4 预测）',
        news=HUB_NEWS,
        headline='详见 alternatives.zh.md · 实测矩阵见各姊妹基准仓',
        footer='github.com/lifeidle/qwen4-27b-flash-air-forecast',
        out=os.path.join(ROOT, 'archive', 'assets'),
    ),
    'q27': dict(
        title='Qwen4-27B 最新消息 · 倒序',
        alt_header='替代与对照 · 非千问系（等 27B 期间参考；官方自报分只判方向，不是 27B 预测）',
        news=Q27_NEWS,
        headline='详见 ../alternatives.zh.md · 实测矩阵见各姊妹基准仓',
        footer='github.com/lifeidle/qwen4-27b-flash-air-forecast · qwen4-27b',
        out=os.path.join(ROOT, 'qwen4-27b', 'archive', 'assets'),
    ),
}

for key, cfg in CONFIGS.items():
    for theme, suffix in [('light', ''), ('dark', '-dark')]:
        p = os.path.join(cfg['out'], 'qwen4-news-grid' + suffix + '.svg')
        io.open(p, 'w', encoding='utf-8').write(render(theme, cfg))
        print('written', p)
