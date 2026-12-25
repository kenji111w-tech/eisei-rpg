# 攻略サイトの、このゲームだけの設定（tools/guide/build.py が読む）
GAME = '衛生管理者RPG'
GOAL = 'ゲームの目的：会社の各フロアの「元気がなくなる事件」を解決しながら、第一種衛生管理者の知識（労働生理・関係法令・労働衛生）を学ぶ。'
FLOW = '進め方：フロアの現場に入る → 授業を聞く → 魔物と戦う（問題に答える）→ 手がかりを集める → ボスを倒す → エレベーターで次の階へ。'
IDENTIFY = '見立て'       # 正体を見抜くとくぎ
GUARD = 'よく観察する'    # 予告中に身構えるとくぎ
TUTORIAL = 'はじまり（チュートリアル）'
WHERE_TUTORIAL = 'チュートリアルなど'
ASK = 'こまったら、1階の医務室のドクター・ミマモリに話しかけると、次に行く所を教えてくれます。'
EXIT_NOTE = 'エレベーターで行ける階は、前の階のボスを倒すと増えます（「世界のマップ」の階の表）。'
CHART_SKIP = ('company', 'site')

REGIONS = [
    ('lobby', '本社ビル 1階', '旅のはじまり。医務室・総務部・エレベーター。', ['company']),
    ('S', '労働生理のフロア', '体のしくみ（血液・心臓・呼吸・神経・感覚・代謝・睡眠など）。', ['tS1', 'tS2', 'tS3', 'tS4']),
    ('K', '関係法令のフロア', '労働安全衛生法・労働基準法（体制・健康診断・労働時間など）。', ['tK1', 'tK2', 'tK3', 'tK4']),
    ('E', '労働衛生のフロア', '作業環境・情報機器作業・腰痛・メンタル・救急など（有害業務以外）。', ['tE1', 'tE2', 'tE3', 'tE4']),
    ('Y', '新工場（有害業務の労働衛生）', '化学物質・粉じん・騒音・測定・保護具など。', ['site', 'tY1', 'tY2', 'tY3', 'tY4']),
    ('Z', '新工場（有害業務の関係法令）', '有害業務の法令（作業主任者・特殊健康診断・測定など）。', ['tZ1', 'tZ2', 'tZ3']),
]

STUDY_GROUPS = [('労働生理', ['S1', 'S2', 'S3', 'S4']), ('関係法令（有害業務以外）', ['K1', 'K2', 'K3', 'K4']), ('労働衛生（有害業務以外）', ['E1', 'E2', 'E3', 'E4']),
                ('労働衛生（有害業務）', ['Y1', 'Y2', 'Y3', 'Y4']), ('関係法令（有害業務）', ['Z1', 'Z2', 'Z3'])]
INN = '休憩室'    # 休んで回復する所（負けたときにもどる所）
SHOP = '売店'
SPELL = '5択'   # じゅもんの問題の形

# 攻略サイトの図（ステージIDごと）。数字は docs/FACTS.md（酸欠則第2条、東京労働局リーフレット）で確かめたもの
def _o2_fig():
    x0, w = 20, 300
    X = lambda p: x0 + p * w / 21
    marks = [(21, '通常の空気', '#2e7d32'), (18, '酸素欠乏の境（これ未満が酸欠）', '#b26a00'), (16, '頭痛・吐き気', '#c62828'),
             (12, 'めまい・筋力低下', '#c62828'), (8, '失神（数分で死亡のおそれ）', '#8e1b1b'), (6, '瞬時に昏倒・呼吸停止', '#8e1b1b')]
    H = 58 + len(marks) * 24
    o = [f'<svg viewBox="0 0 340 {H}" role="img" aria-label="酸素濃度と体への影響" style="width:100%;max-width:520px;display:block;margin:8px auto">',
         '<style>.s{font:11px sans-serif;fill:#333}.b{font:bold 12px sans-serif}</style>',
         '<defs><linearGradient id="o2g" x1="0" x2="1"><stop offset="0" stop-color="#f3b3ad"/><stop offset=".75" stop-color="#fbe3a6"/><stop offset="1" stop-color="#bfe3c3"/></linearGradient></defs>',
         f'<text class="s" x="{x0}" y="12">酸素濃度（%）→ 少ないほど危ない</text>',
         f'<rect x="{x0}" y="18" width="{w}" height="18" rx="4" fill="url(#o2g)" stroke="#666"/>']
    for i, (p, lab, col) in enumerate(marks):
        y = 58 + i * 24
        o.append(f'<line x1="{X(p):.1f}" y1="18" x2="{X(p):.1f}" y2="40" stroke="{col}" stroke-width="2"/>')
        o.append(f'<text class="b" x="{X(p):.1f}" y="50" text-anchor="middle" fill="{col}">{p}</text>' if i in (0, 1, 3, 5) else '')
        o.append(f'<text class="b" x="4" y="{y+8}" fill="{col}">{p}%</text><text class="s" x="40" y="{y+8}">{lab}</text>')
    o.append('</svg>')
    return ''.join(o)

FIGURES = {
    'Y2-3': [('図：酸素濃度と体への影響', _o2_fig(), '空気の酸素は約21%。18%未満が「酸素欠乏」です。16・12・8・6%の症状は厚生労働省（東京労働局）の資料にある目安です。')],
}
# 絵と要点（data/pics.json。ゲームの「絵で見る」と同じ絵）
import json as _json, pathlib as _pl
_R = _pl.Path(__file__).resolve().parents[2]
_PICS = {f['id']: f for f in _json.loads((_R / 'data' / 'pics.json').read_text())}
for _sid, _st in _json.loads((_R / 'data' / 'world.json').read_text())['stages'].items():
    for _k in _st.get('pics', []):
        _f = _PICS[_k]; FIGURES.setdefault(_sid, []).append((f"絵：{_f['name']}（{_f['short']}）", _f['svg'], f"ひとことで：{_f['analogy']}　覚えるポイント：{_f['point']}"))

# 分野（topic）が oboe.js の __OTHER にあるときに出す予備のこつ（build.py の tip_for が使う）
OTHER_TIP = None  # この本では __OTHER が空なので使わない
