# 「絵で見る」の絵（自作の SVG）とたとえ → data/pics.json
# 定義・数字は公的資料で確かめたものだけ（docs/FACTS.md）
import json, pathlib

W, H = 240, 150
SKY, LINE = '#eef4fb', '#3a3a48'
def svg(body, alt):
    return f'<svg viewBox="0 0 {W} {H}" class="pic-svg" role="img" aria-label="{alt}"><rect width="{W}" height="{H}" fill="{SKY}"/>' + body + '</svg>'
def label(x, y, t, size=11, col='#222', anchor='middle', bold=True):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" font-family="sans-serif">{t}</text>'
PICS = []
def add(id, group, name, short, analogy, point, body, src):
    PICS.append(dict(id=id, group=group, name=name, short=short, analogy=analogy, point=point, svg=svg(body, name), src=src))

# 1 照度（事務所則第10条）
def desk(x, lux, lamp_h, lab, sub):
    o = f'<path d="M{x+10} 30 l20 0 l8 {lamp_h} l-36 0z" fill="#f2d23a" stroke="#3a3a48"/>' if lamp_h else ''
    o += f'<path d="M{x+20} 30 l-30 70 l60 0z" fill="#fff6c4" opacity="{0.9 if lux == 300 else 0.45}"/>'
    o += f'<rect x="{x-14}" y="100" width="68" height="8" fill="#b08050" stroke="#3a3a48"/><rect x="{x-10}" y="108" width="6" height="20" fill="#8a6040"/><rect x="{x+38}" y="108" width="6" height="20" fill="#8a6040"/>'
    return o + label(x + 20, 22, lab, 11, '#ffd75a') + label(x + 20, 142, sub, 12, '#ffb08a')
body = ('<rect width="240" height="150" fill="#2a3345"/>' + desk(40, 300, 12, '一般的な事務作業', '300ルクス以上') + desk(160, 150, 8, '付随的な事務作業', '150ルクス以上'))
add('shodo', '事務所のきまり', '照度', '書類を読むなら300ルクス',
    'ふだんの書類仕事のように細かい物を見る作業ほど、明るさ（照度）が必要です。単位はルクスです。',
    '一般的な事務作業は300ルクス以上、付随的な事務作業は150ルクス以上。照明設備は6か月以内ごとに点検。',
    body, '事務所衛生基準規則第10条（厚生労働省 資料、愛知労働局 資料。docs/FACTS.md）')

# 2 気積（事務所則第2条）
body = ('<path d="M30 40 l120 0 l40 -20 l-120 0z" fill="#dfe6ef" stroke="#3a3a48"/><path d="M150 40 l0 80 l40 -20 l0 -80z" fill="#c9d2de" stroke="#3a3a48"/><rect x="30" y="40" width="120" height="80" fill="#e9eef5" stroke="#3a3a48"/>'
        + '<line x1="30" y1="64" x2="150" y2="64" stroke="#b0301a" stroke-dasharray="4 3"/>' + label(90, 58, '床から4mをこえる所は数えない', 8, '#b0301a')
        + ''.join(f'<circle cx="{50+i*24}" cy="92" r="6" fill="#4a7ab8"/><rect x="{45+i*24}" y="99" width="10" height="14" rx="3" fill="#4a7ab8"/>' for i in range(4))
        + label(208, 64, '1人', 11, '#1d3d6b') + label(208, 82, '10㎥', 15, '#1d3d6b') + label(208, 98, '以上', 11, '#1d3d6b')
        + label(120, 142, '設備の容積もひいて、人数で割る', 10.5))
add('kiseki', '事務所のきまり', '気積', '1人あたりの空気の量',
    'エレベーターに人がぎゅうぎゅうだと息苦しいように、部屋の空気の量（気積）には、1人あたりの最低限があります。',
    '気積は1人10㎥以上。設備の容積と、床から4mをこえる空間はふくめない。',
    body, '事務所衛生基準規則第2条（docs/FACTS.md）')

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
