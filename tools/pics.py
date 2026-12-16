# 「絵で見る」の絵（自作の SVG）とたとえ → data/pics.json
# 定義・数字は公的資料で確かめたものだけ（docs/FACTS.md）
import json, pathlib

W, H = 240, 150
SKY, LINE = '#eef4fb', '#3a3a48'
def svg(body, alt):
    return f'<svg viewBox="0 0 {W} {H}" class="pic-svg" role="img" aria-label="{alt}"><rect width="{W}" height="{H}" fill="{SKY}"/>' + body + '</svg>'
def label(x, y, t, size=11, col='#222', anchor='middle', bold=True):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" font-family="sans-serif">{t}</text>'
def seg(x, w, y, h, col, t='', tc='#fff', size=9):
    return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{col}" stroke="#fff" stroke-width="1"/>' + (label(x + w / 2, y + h / 2 + size * 0.38, t, size, tc) if t else '')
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


# 3 情報機器作業（ガイドライン）
body = ('<rect width="240" height="150" fill="#eef4fb"/>'
        + '<circle cx="40" cy="44" r="12" fill="#f2d0b0" stroke="#3a3a48"/><rect x="30" y="58" width="22" height="34" rx="6" fill="#4a7ab8"/>'
        + '<rect x="110" y="32" width="44" height="32" rx="3" fill="#2a3345" stroke="#3a3a48"/><rect x="128" y="64" width="8" height="12" fill="#666"/>'
        + '<line x1="52" y1="44" x2="110" y2="44" stroke="#b0301a" stroke-dasharray="4 3"/>' + label(80, 38, '40cm以上', 9.5, '#b0301a')
        + label(196, 40, '画面の上端は', 9, '#333', 'middle', False) + label(196, 52, '目の高さまで', 9, '#333', 'middle', False)
        + '<rect x="20" y="92" width="150" height="6" fill="#b08050"/>'
        + seg(20, 140, 112, 18, '#3b6aa8', '作業 1時間以内', '#fff', 9) + seg(160, 40, 112, 18, '#f2a33a', '休止', '#5a3a00', 9)
        + label(180, 106, '10〜15分', 8.5, '#b0301a') + label(120, 144, '作業中にも1〜2回の小休止', 10, '#1d3d6b'))
add('vdt', '事務所のきまり', '情報機器作業', '40cm・1時間・10〜15分',
    'スマホを顔に近づけすぎると目がつかれるように、画面とは40cm以上はなれます。1時間ごとに10〜15分は画面からはなれて休みます。',
    'ディスプレイは目から40cm以上、画面の上端は目の高さまで。一連続作業時間は1時間以内、次までに10〜15分の作業休止、作業中に1〜2回の小休止。',
    body, '厚生労働省「情報機器作業における労働衛生管理のためのガイドライン」リーフレット（docs/FACTS.md）')


# 4 WBGT（暑さ指数）
body = (label(120, 16, 'WBGT（暑さ指数）の出し方', 11, '#1d3d6b')
        + label(14, 44, '日ざしなし', 10, '#b0301a', 'start') + label(14, 64, '0.7×自然湿球温度 ＋ 0.3×黒球温度', 9.5, '#222', 'start', False)
        + label(14, 92, '日ざしあり', 10, '#b0301a', 'start') + label(14, 112, '0.7×自然湿球 ＋ 0.2×黒球 ＋ 0.1×乾球', 9.5, '#222', 'start', False)
        + label(120, 142, 'いちばん重いのは「湿球（しめり具合）」', 10.5, '#1d3d6b'))
add('wbgt', '暑さのきまり', 'WBGT（暑さ指数）', '湿球が7割',
    '同じ気温でも、むしむしする日のほうが体にこたえます。WBGTは、気温だけでなく、しめり具合（湿球）や日ざし・照り返し（黒球）もまぜた「体に感じる暑さ」の目安です。',
    '日射なし＝0.7×自然湿球温度＋0.3×黒球温度。日射あり＝0.7×自然湿球＋0.2×黒球＋0.1×気温（乾球）。単位は℃。',
    body, '厚生労働省 職場のあんぜんサイト・職場における熱中症予防基本対策要綱（docs/FACTS.md M章）')


# 5 腰痛予防：人力で持つ重さの目安
body = ('<rect width="240" height="150" fill="#eef4fb"/>' + label(120, 16, '人力だけで持つ重さの目安（満18歳以上）', 10, '#1d3d6b')
        + seg(20, 200, 34, 22, '#c9d2de', '体重 100%', '#333', 9.5)
        + seg(20, 80, 66, 22, '#3b6aa8', '男性 40%以下', '#fff', 9.5) + label(108, 81, '例：体重60kg → 24kgまで', 9, '#333', 'start', False)
        + seg(20, 48, 98, 22, '#c0587a', '女性', '#fff', 9.5) + label(76, 113, '男性の60%位（体重の約24%）', 9, '#333', 'start', False)
        + label(120, 142, '重い物は体に近づけ、重心を低く', 10, '#b0301a'))
add('yotsu', '作業のきまり', '腰痛予防：持つ重さ', '体重の40%まで',
    'ランドセルが重すぎると腰を痛めるように、人の力だけで持つ物には重さの目安があります。体重に対する割合で覚えます。',
    '満18歳以上の男性が人力のみで取り扱う重量は体重のおおむね40%以下、女性はその60%位（体重の約24%）。重量物は身体を近づけ重心を低く。',
    body, '厚生労働省「職場における腰痛予防対策指針」（平成25年。docs/FACTS.md）')


# 6 労働衛生の3管理
def card(x, t, col, lines):
    o = f'<rect x="{x}" y="24" width="74" height="92" rx="6" fill="{col}" stroke="#3a3a48" stroke-width="1"/>' + label(x + 37, 42, t, 10.5, '#1d3d6b')
    return o + ''.join(label(x + 37, 62 + i * 15, l, 8.5, '#333', 'middle', False) for i, l in enumerate(lines))
body = (label(120, 14, '労働衛生の3管理', 11, '#1d3d6b')
        + card(4, '作業環境管理', '#dbe8f6', ['局所排気装置', '密閉化・湿潤化', '有害性の低い物へ'])
        + card(83, '作業管理', '#fff6d0', ['ばく露時間の制限', '保護具の使用', '作業姿勢'])
        + card(162, '健康管理', '#d8ecd0', ['健康診断の', '事後措置', '配置転換など'])
        + label(42, 132, '場所', 10, '#1d3d6b') + label(120, 132, 'やり方', 10, '#1d3d6b') + label(198, 132, '人', 10, '#1d3d6b')
        )
add('kanri3', '作業のきまり', '労働衛生の3管理', '場所・やり方・人',
    '台所の換気扇（場所をよくする）、ゴム手袋をはめて短時間で済ませる（やり方）、体調を見る（人）、と分けて考えるのと同じです。',
    '作業環境管理＝局所排気装置の管理・密閉化・湿潤化・有害性の低い物への変更、作業管理＝ばく露時間の制限・保護具の使用・作業姿勢、健康管理＝健診の事後措置・配置転換など。',
    body, '公表問題（労働衛生対策）niwell.or.jp（docs/FACTS.md。2026-12-15 ユーザー判断で使用可）')


# 7 局所排気装置のしくみ
def part(x, y, w, t, col):
    return f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="4" fill="{col}" stroke="#3a3a48"/>' + label(x + w / 2, y + 17, t, 9)
body = ('<rect width="240" height="150" fill="#eef4fb"/>' + label(100, 14, '局所排気装置のしくみ', 10.5, '#1d3d6b')
        + '<path d="M14 96 l24 -20 h12 l24 20z" fill="#c9d2de" stroke="#3a3a48"/>' + label(44, 112, 'フード', 9.5) + label(44, 124, '（発生源の近く）', 8, '#555', 'middle', False)
        + '<path d="M44 76 V40 H200" fill="none" stroke="#7a8aa8" stroke-width="10"/>' + label(80, 34, 'ダクト', 9)
        + part(98, 28, 56, '空気清浄', '#d8ecd0') + part(160, 28, 44, '排風機', '#fde2d8')
        + '<path d="M204 41 H226 V20" fill="none" stroke="#7a8aa8" stroke-width="8"/>' + label(234, 64, '排気口↑', 8.5, '#333', 'end', False)
        + '<path d="M60 58 h30" stroke="#b0301a" stroke-width="1.5"/><path d="M90 58 l-5 -3 v6z" fill="#b0301a"/>' + label(96, 62, '空気の流れ', 8.5, '#b0301a', 'start', False)
        + label(150, 92, '空気清浄装置は', 9.5, '#1d3d6b') + label(150, 106, '排風機の手前', 11, '#1d3d6b')
        + label(120, 142, 'ダクトは太すぎると速さ不足、細すぎると抵抗が大きい', 8.5, '#333', 'middle', False))
add('kyokusho', '作業のきまり', '局所排気装置', 'フード→清浄→排風機',
    '台所の換気扇のフードのように、よごれた空気をできるだけ発生源の近くで吸いこみ、きれいにしてから外へ出します。',
    'フードで吸い、ダクトで運び、空気清浄装置できれいにしてから排風機で排気口へ。空気清浄装置は排風機の手前。ダクトは太すぎると搬送速度不足、細すぎると圧力損失が増える。屋内の第1種・第2種有機溶剤業務は、密閉設備・局所排気装置・プッシュプル型換気装置のいずれか。',
    body, '公表問題（労働衛生対策）niwell.or.jp（2026-12-15 ユーザー判断で使用可）、有機溶剤中毒予防規則 第5条（docs/FACTS.md）')

# 8 酸素濃度と体への影響（東京労働局のリーフレットの表、FACTS 339行）
rows = [(21, 'ふつうの空気', '#5a9a4a'), (18, '安全の限界（連続換気）', '#c9a227'), (16, '頭痛・吐き気', '#e08a2a'),
        (12, 'めまい・筋力低下', '#d0602a'), (8, '失神・7〜8分で死亡', '#b8381e'), (6, '瞬時に昏倒・呼吸停止', '#8a1e10')]
body = label(120, 14, '酸素の濃さと体への影響', 10.5, '#1d3d6b')
for i, (pc, t, col) in enumerate(rows):
    y = 24 + i * 18
    body += f'<rect x="14" y="{y}" width="46" height="15" rx="3" fill="{col}"/>' + label(37, y + 11.5, f'{pc}%', 10, '#fff')
    body += label(68, y + 11.5, t, 9.5, '#222', 'start', i in (0, 1))
body += f'<line x1="10" y1="{24 + 18 + 16.5}" x2="230" y2="{24 + 18 + 16.5}" stroke="#b0301a" stroke-width="1.4" stroke-dasharray="4 3"/>'
body += label(120, 144, '点線より下（18%未満）が酸素欠乏', 10, '#b0301a')
add('sanso', '有害な環境', '酸素濃度と体への影響', '18%未満が酸素欠乏',
    '信号のように、18%を下回ると赤信号の始まりです。そこから濃度が下がるほど、体への影響は急に重くなります。',
    '酸素欠乏＝空気中の酸素が18%未満。21%ふつう、18%安全限界（連続換気が必要）、16%頭痛・吐き気、12%めまい・筋力低下、8%失神昏倒・7〜8分以内に死亡、6%瞬時に昏倒・呼吸停止。',
    body, '酸素欠乏症等防止規則 第2条、東京労働局 酸素欠乏症等の防止のリーフレット（docs/FACTS.md 143・339行）')

# 9 衛生管理者の選任人数（安衛則7条1項4号、FACTS 29行）
steps = [('50〜200', 1), ('〜500', 2), ('〜1,000', 3), ('〜2,000', 4), ('〜3,000', 5), ('3,000超', 6)]
body = label(120, 14, '働く人の数と衛生管理者の人数', 10.5, '#1d3d6b')
base = 116
for i, (t, n) in enumerate(steps):
    x = 12 + i * 37; h = n * 13
    body += f'<rect x="{x}" y="{base - h}" width="33" height="{h}" fill="#3b6aa8" stroke="#2a4a7a" stroke-width="1"/>' + label(x + 16.5, base - h - 4, f'{n}人', 10, '#b0301a') + label(x + 16.5, base + 12, t, 7.5, '#333', 'middle', False)
body += f'<line x1="8" y1="{base}" x2="232" y2="{base}" stroke="#3a3a48" stroke-width="1.2"/>'
body += label(120, 144, '常時50人以上で選任・14日以内に', 9.5, '#1d3d6b')
add('eiseikanri', '衛生管理体制', '衛生管理者の人数', '50人から1人、階段で6人まで',
    '階段を1段ずつのぼるように、働く人がふえると衛生管理者の人数も1人ずつふえます。いちばん上は6人です。',
    '常時50人以上で選任。50〜200人1人、201〜500人2人、501〜1,000人3人、1,001〜2,000人4人、2,001〜3,000人5人、3,001人以上6人。事由発生から14日以内に選任し、遅滞なく報告。',
    body, '労働安全衛生規則 第7条（docs/FACTS.md 28〜30行）')

# 10 健康診断の時期（雇入時・定期・特定業務従事者、FACTS 49〜51行）
X = lambda m: 28 + m * 8.4     # 0〜24か月
body = label(120, 14, '健康診断はいつ受ける？（2年間の例）', 10, '#1d3d6b')
for y, t, col, marks in ((44, 'ふつうの人', '#3b6aa8', [(0, '雇入れ'), (12, '1年'), (24, '2年')]),
                         (92, '深夜業など', '#b0301a', [(0, '配置替え'), (6, '6か月'), (12, ''), (18, ''), (24, '')])):
    body += label(4, y - 14, t, 9.5, col, 'start') + f'<line x1="{X(0)}" y1="{y}" x2="{X(24)}" y2="{y}" stroke="#9aa0aa" stroke-width="2"/>'
    for m, lab in marks:
        body += f'<circle cx="{X(m)}" cy="{y}" r="6" fill="{col}"/>' + (label(X(m), y + 18, lab, 8.5, '#333', 'middle', False) if lab else '')
body += label(120, 130, '定期は1年以内ごと、深夜業などは6か月以内ごと', 9.5, '#1d3d6b')
body += label(120, 145, '（深夜業などの胸部エックス線は1年以内ごとでよい）', 8.5, '#555', 'middle', False)
add('kenshin', '健康管理', '健康診断の時期', '雇入れ・1年ごと・6か月ごと',
    '車の点検に「買ったとき」と「定期点検」があるように、健康診断にも雇い入れるときと、決まった間かくでの定期があります。深夜の仕事などは、点検の間かくが半分の6か月です。',
    '雇入時の健康診断は雇い入れる際。定期健康診断は1年以内ごとに1回。深夜業などの特定業務従事者は、配置替えの際と6か月以内ごとに1回（胸部エックス線は1年以内ごとに1回で足りる）。',
    body, '労働安全衛生規則 第43条〜第45条（docs/FACTS.md 49〜51行）')

# 11 作業環境測定の頻度（FACTS 155・156行）
rows = [('半月', '暑熱・寒冷・多湿の屋内', '#8a1e10'), ('1か月', '坑内の炭酸ガス・放射線', '#c04a1e'), ('2か月', '空気調和設備のある事務所', '#d88a2a'),
        ('6か月', '粉じん・有機溶剤・特化物・騒音・石綿', '#3b6aa8'), ('1年', '鉛', '#5a7a9a')]
body = label(120, 14, '作業環境測定はどのくらいごと？', 10.5, '#1d3d6b')
for i, (t, what, col) in enumerate(rows):
    y = 24 + i * 22
    body += f'<rect x="8" y="{y}" width="46" height="17" rx="3" fill="{col}"/>' + label(31, y + 12.5, t, 9.5, '#fff') + label(60, y + 12.5, what, 8.8, '#222', 'start', False)
body += label(120, 144, 'どれも「○○以内ごとに1回」測る', 9.5, '#b0301a')
add('sokutei', '作業環境', '作業環境測定の頻度', '半月・1か月・2か月・6か月・1年',
    '電車の時刻表のように、測る間かくが種類ごとに決まっています。いちばん短いのは暑さ・寒さ・湿気の半月、いちばん長いのは鉛の1年です。',
    '暑熱・寒冷・多湿の屋内作業場は半月以内ごと、坑内の炭酸ガス・放射線は1か月以内ごと、空気調和設備のある事務所は2か月以内ごと、粉じん・有機溶剤・特化物・騒音・石綿は6か月以内ごと、鉛は1年以内ごとに1回。',
    body, '安衛則・粉じん則・有機則・特化則・鉛則・電離則・事務所則ほか（docs/FACTS.md 155・156行）')

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pics.json'
out.write_text(json.dumps(PICS, ensure_ascii=False, indent=1) + '\n')
print('wrote', len(PICS), 'pics ->', out)
