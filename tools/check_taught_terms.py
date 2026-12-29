# 「習っていない用語で問わない」チェック（用語の単位）
# 問題文と選択肢に出てくる用語が、その問題が出るステージまでの「必ず聞く授業」（はじめて来たときの授業）に出ているかを調べる。
# 用語の一覧＝全ステージの授業の《》で囲んだ語（読みがなは外す）＋ EXTRA（授業で《》にしていないが、知らないと解けない語）。
# 使い方：python3 tools/check_taught_terms.py [町の頭文字…]   例：python3 tools/check_taught_terms.py S1
import json, re, sys
w = json.load(open('data/world.json', encoding='utf-8'))
Q = [q for q in json.load(open('data/questions.json', encoding='utf-8'))['questions'] if q['pool'] != 'mock']
TOWNS = ['S1', 'S2', 'S3', 'S4', 'K1', 'K2', 'K3', 'K4', 'E1', 'E2', 'E3', 'E4', 'Y1', 'Y2', 'Y3', 'Y4', 'Z1', 'Z2', 'Z3']
only = sys.argv[1:] or TOWNS
# 知らないと選べない語で、授業では《》にしていないもの（見つけたら足す）
EXTRA = ['門脈', '骨髄', '溶血', '大静脈', '浸透圧', '特異的', '偽足', '自律神経', '交感神経', '副交感神経', '正常値']
STOP = {'ガス', '状態', '作業', '職場', '事業者', '労働者', '健康', '注意', '使用', '禁止', '掲示', '距離', '療養', '製造業', '騒音', '毎月'}  # ふつうの言葉（用語として数えない）
YOMI = re.compile(r'（[ぁ-んァ-ヶー・]+）')  # 読みがな（ひらがな・カタカナだけのかっこ）
txt = lambda L: ' '.join(l[1] if isinstance(l, list) else l for l in L)
def terms_of(t):
    out = set()
    for m in re.findall(r'《([^》]+)》', t):
        m = YOMI.sub('', m)
        for part in re.split(r'[（）・、／]', m):
            part = part.strip()
            if len(part) >= 2 and part not in STOP and 'の' not in part and not re.search(r'[0-9０-９]', part) and not re.search(r'[ぁ-ん]$', part) and not re.fullmatch(r'[0-9０-９.%〜～、ー\-–約回日年人Lkgm分時間]+', part): out.add(part)
    return out
key = lambda s: (TOWNS.index(s.split('-')[0]), 9 if s.endswith('boss') else int(s.split('-')[1]))
stages = sorted([k for k in w['stages'] if k.split('-')[0] in TOWNS], key=key)
VOCAB = set(EXTRA)
for k in stages: VOCAB |= terms_of(txt(w['stages'][k].get('lesson', [])))
VOCAB = sorted(VOCAB, key=len, reverse=True)
taught = ''; at = {}
for k in stages:
    taught += ' ' + YOMI.sub('', txt(w['stages'][k].get('lesson', [])))
    at[k] = taught
def used(t):
    t = YOMI.sub('', t); found = []
    for v in sorted(STOP, key=len, reverse=True): t = t.replace(v, '＊')  # ふつうの言葉は先に消す（「家庭裁判所」の中の「裁判所」などを数えない）
    i = 0  # 前から順に、その位置で始まるいちばん長い語を取る（「登記名義」は「登記」と読み、「記名」とは数えない）
    while i < len(t):
        v = next((v for v in VOCAB if t.startswith(v, i)), None)
        if v: (found.append(v) if v not in found else None); i += len(v)
        else: i += 1
    return found
problems = []
for q in Q:
    if q['town'] not in only or q['town'] not in TOWNS or str(q['stage']) == '0': continue
    sid = f"{q['town']}-{q['stage']}"
    if sid not in at: continue
    T = at[sid]
    for v in used(q['question'] + ' ' + ' '.join(q['choices'])):
        if v not in T: problems.append((sid, q['id'], v))
print('習う前の用語で問う問題：', len(problems), '（対象：' + ' '.join(only) + '）')
for p in problems[:400]: print(' ', *p)
sys.exit(1 if problems else 0)
