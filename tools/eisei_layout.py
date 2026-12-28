# 衛生RPGの地図を「本社ビルの階（エレベーター）」と「工場の敷地」に作りかえる（eisei_world.py の最後で呼ぶ）
# 記号：# 壁 . 床（魔物が出る） = 通路（出ない） R 部屋 D 扉 W 机・テーブル・機械 T 植木・棚
#       1-4,B 現場（S） e エレベーター（第2部は敷地への出口） o 総務窓口 i 休憩室 h 売店 m 医務室 a,b,c 人 x 出口
from collections import deque
T = {}
T['office'] = """
##################
#RRR..RRRR..RRRR.#
#RRR..RRRR..RRRR.#
#.e.....o.....i..#
#================#
#.......=........#
#.WWW...=..WWW.1.#
#.WWW...=..WWW...#
#.....a.=........#
#....2..=.......b#
#.WWW...=..WWW...#
#.WWW...=..WWW...#
#.......=......3.#
#T..c...=...T....#
#..4....=.....B.T#
##################"""
T['canteen'] = """
##################
#RRRRRR..RRR..RRR#
#RRRRRR..RRR..RRR#
#..i.....e.....o.#
#================#
#.WW.WW..=.WW.WW.#
#.WW.WW..=.WW.WW.#
#..1....a=.......#
#.WW.WW..=.WW.WW.#
#.WW.WW..=.WW.WW.#
#......b.=..2....#
#.WW.WW..=.WW.WW.#
#.WW.WW..=.WW.WW.#
#..3.....=...c...#
#T...4...=....B.T#
##################"""
T['call'] = """
##################
#RRR..RRRR..RRRR.#
#RRR..RRRR..RRRR.#
#.e.....o.....i..#
#================#
#.WWWWWWW.WWWWWW.#
#...1............#
#.WWWWWWW.WWWWWW.#
#.........2......#
#.WWWWWWW.WWWWWW.#
#......3.........#
#.WWWWWWW.WWWWWW.#
#..b...c.....a...#
#================#
#T...4.......B..T#
##################"""
T['warehouse'] = """
##################
#RRR..RRRR..RRRR.#
#RRR..RRRR..RRRR.#
#.e.....o.....i..#
#================#
#.TTTTT.=.TTTTTT.#
#.......=..1.....#
#.TTTTT.=.TTTTTT.#
#.......=........#
#.TTTTT.=.TTTTTT.#
#...2...=....3...#
#.TTTTT.=.TTTTTT.#
#...a...=....b...#
#.c..WW.=.WW..4..#
#....WW.=.WW...B.#
##################"""
T['roof'] = """
##################
#TTTTTTTTTTTTTTTT#
#T..RRRR....RRR.T#
#T..RRRR....RRR.T#
#T..e.i.....o...T#
#T==============T#
#T.1....a.....2.T#
#T..WW.....WW...T#
#T..WW.....WW...T#
#T.b......3.....T#
#T.....=========T#
#T.....=.....c..T#
#T..4..=...WW...T#
#T.....=...WW.B.T#
#TTTTTTTTTTTTTTTT#
##################"""
T['line'] = """
##################
#RRRR..RRRR..RRR.#
#RRRR..RRRR..RRR.#
#..o.....i....e..#
#================#
#.WWWWW.=.WWWWW..#
#.WWWWW.=.WWWWW.1#
#.......=........#
#....2..=........#
#.WWWWW.=.WWWWW..#
#.WWWWW.=.WWWWW..#
#.......=....3...#
#TT..c..=......TT#
#T...4..=....B..T#
#.a.....=......b.#
##################"""
T['clinic'] = """
##################
#RRR..RRRR..RRRR.#
#RRR..RRRR..RRRR.#
#.e.....o.....i..#
#================#
#RRR....=....RRRR#
#RRR..1.=.a..RRRR#
#.D.....=......D.#
#.......=........#
#.WW..b.=..2..WW.#
#.WW....=.....WW.#
#.......=........#
#RRRR..3=...RRRR.#
#.D....c=....D...#
#...4...=.....B..#
##################"""
T['meeting'] = """
##################
#RRR..RRRR..RRRR.#
#RRR..RRRR..RRRR.#
#.e.....o.....i..#
#================#
#.....=..........#
#.1...=.RRRRRRR..#
#.....=.RRRRRRR..#
#.WW..=.RRRRRRR..#
#.WW..=....D...a.#
#...b.=..........#
#.....=..2....WW.#
#.WW..=.......WW.#
#.WW..=..3.c.....#
#..4..=......B.T.#
##################"""
LOBBY = """
##################
#RRR..RRRR..RRRR.#
#RRR..RRRR..RRRR.#
#.m.....o.....e..#
#================#
#T......=.......T#
#..RRR..=..RRR...#
#..RRR..=..RRR...#
#...i...=...h....#
#.......=........#
#.a.....=....b...#
#..WW...=...WW...#
#..WW...=...WW.c.#
#T......=.......T#
#.......=........#
########xx########"""
SITE = """
########xx########
#TT.....==.....TT#
#RRR.RRR==RRR.RRR#
#RRR.RRR==RRR.RRR#
#.A...B.==.C...D.#
#================#
#.......==.......#
#RRR.RRR==RRR.RRR#
#RRR.RRR==RRR.RRR#
#.E...F.==.G...o.#
#================#
#..T....==....T..#
#.RRR...==...RRR.#
#.RRR...==...RRR.#
#..i....==.......#
##################"""
def grid(s, flip=False):
    g = [list(r) for r in s.strip('\n').split('\n')]
    assert all(len(r) == 18 for r in g) and len(g) == 16, [len(r) for r in g]
    if flip: g = [r[::-1] for r in g]
    return g
# 人（a・b・c）は、机や棚の間の通路に立たせない（通る人のじゃまになるため。2026-12-28）
# 職場ごとの型と、左右反転・屋内の種類・エレベーターの表示
ROOMS = dict(meeting=['会議室'], clinic=['相談室', '検査室', '休養室', '記録室'])
ROOMTXT = {'会議室': ['会議室だ。長い机に、議事録のファイルが置いてある。', '（衛生委員会は《毎月1回以上》開く。議事録は《3年間》保存）'],
           '相談室': ['相談室だ。面接指導や健康相談に使う、静かな部屋。', '（話の中身は、本人の同意なく広めない）'],
           '検査室': ['検査室だ。身長計や血圧計が並んでいる。', '（雇い入れ時と、年1回の定期健康診断で使う）'],
           '休養室': ['休養室だ。ベッドが静かに並んでいる。', '（常時《50人以上》か、女性《30人以上》なら、男女別の休養室か休養所が要る）'],
           '記録室': ['記録室だ。健康診断の個人票が、鍵つきの棚にしまわれている。', '（健康診断個人票は《5年間》保存）']}
PART1 = [('tS1', 'office', 0, 'office', '2F 営業部'), ('tS2', 'canteen', 0, 'canteen', 'B1 社員食堂'), ('tS3', 'office', 1, 'office', '3F 設計部'), ('tS4', 'call', 0, 'office', '4F 夜間コールセンター'),
         ('tK1', 'meeting', 0, 'office', '5F 総務部・役員会議室'), ('tK2', 'clinic', 0, 'office', '6F 健康管理室'), ('tK3', 'office', 0, 'office', '7F 新しい事務所フロア'), ('tK4', 'meeting', 1, 'office', '8F 人事部・勤怠管理室'),
         ('tE1', 'warehouse', 0, 'factory', 'B2 物流倉庫'), ('tE2', 'call', 1, 'office', '9F システム開発部'), ('tE3', 'roof', 0, 'roof', 'R 休憩室と屋上'), ('tE4', 'canteen', 1, 'canteen', 'B1 厨房・救護室')]
PART2 = [('tY1', 'line', 0, 'A', '塗装・化学ライン'), ('tY2', 'line', 1, 'B', '研磨・粉体ライン'), ('tY3', 'line', 0, 'C', 'プレス・検査棟'), ('tY4', 'warehouse', 1, 'D', '設備保全課と測定室'),
         ('tZ1', 'meeting', 1, 'E', '安全衛生管理室'), ('tZ2', 'warehouse', 0, 'F', '化学物質倉庫'), ('tZ3', 'clinic', 1, 'G', '健康管理センター')]
SHORT = dict(tY1='塗装', tY2='研磨', tY3='プレス', tY4='保全', tZ1='安全衛生', tZ2='薬品庫', tZ3='健康管理')
WALK = lambda c: c not in 'T~#RWX'
def check(mid, g, evs):
    H, W = len(g), len(g[0]); start = next((e['x'], e['y']) for e in evs if e['type'] in ('exit', 'building'))
    sx, sy = start; seen = set(); q = deque()
    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0), (0, 0)]:
        a, b = sx + dx, sy + dy
        if 0 <= a < W and 0 <= b < H and WALK(g[b][a]): seen.add((a, b)); q.append((a, b))
    while q:
        x, y = q.popleft()
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            a, b = x + dx, y + dy
            if 0 <= a < W and 0 <= b < H and (a, b) not in seen and WALK(g[b][a]): seen.add((a, b)); q.append((a, b))
    for e in evs:
        assert (e['x'], e['y']) in seen, (mid, 'unreachable', e)
def build(W):
    M = W['maps']; old = {k: v for k, v in M.items()}
    wild = {}; prev = {'tS1': 'yume1'}
    order = [p[0] for p in PART1] + [p[0] for p in PART2]
    for i, mid in enumerate(order): wild[mid] = (old.get('yume%d' % (i + 1)) or {}).get('wild') or []
    floors = []; new = {}
    def make(mid, tmpl, flip, indoor, label, part):
        o = old[mid]; g = grid(T[tmpl], flip); evs = []; rk = [0]; npcs = list(o.get('npcs', [])); spots = {}
        tw = mid[1:]; lab = {e['id']: e.get('label') for e in o['events'] if e['type'] == 'building'}
        for y, r in enumerate(g):
            for x, c in enumerate(r):
                if c in '1234B': g[y][x] = 'S'; evs.append(dict(x=x, y=y, type='stage', id=tw + '-' + ('boss' if c == 'B' else c)))
                elif c == 'e':
                    g[y][x] = 'D'
                    if part == 1: evs.append(dict(x=x, y=y, type='building', id='elevator', label='エレベーター'))
                    else: evs.append(dict(x=x, y=y, type='exit', to='site', tx=0, ty=0, label='工場の敷地へ'))
                elif c == 'o': g[y][x] = 'D'; evs.append(dict(x=x, y=y, type='building', id='office', label=lab.get('office') or '総務部窓口'))
                elif c == 'i': g[y][x] = 'D'; evs.append(dict(x=x, y=y, type='building', id='inn', label=lab.get('inn') or '休憩室', price=0))
                elif c in 'abc': g[y][x] = '.'; spots[c] = (x, y)
                elif c == 'D':
                    nm = ROOMS[tmpl][rk[0] % len(ROOMS[tmpl])]; rk[0] += 1
                    evs.append(dict(x=x, y=y, type='building', id='room', label=nm, text=ROOMTXT[nm]))
                elif c == 'x': g[y][x] = '='; evs.append(dict(x=x, y=y, type='exit', to='site', tx=0, ty=0))
        for n, c in zip(npcs, 'abc'): n['x'], n['y'] = spots[c]
        stg = {e['id'] for e in evs if e['type'] == 'stage'}; assert all(tw + '-' + k in stg for k in ['1', '2', '3', '4', 'boss']), (mid, stg)
        check(mid, g, evs)
        new[mid] = dict(arrive=o.get('arrive'), name=o['name'], tiles=[''.join(r) for r in g], encounter=True, encTiles=['.'], indoor=indoor, bgm=o.get('bgm', 'town_law'), wild=wild[mid], wildPre=wild[mid][:1], events=evs, npcs=npcs)
        return g
    for i, (mid, tmpl, flip, indoor, label) in enumerate(PART1):
        g = make(mid, tmpl, flip, indoor, label, 1); el = next(e for e in new[mid]['events'] if e.get('id') == 'elevator')
        floors.append(dict(map=mid, label=label, x=el['x'], y=el['y'] + 1, need=(PART1[i - 1][0][1:] + '-boss') if i else None))
    # 1階ロビー
    g = grid(LOBBY); evs = []; spots = {}; lab = {'m': ('mentor', '医務室'), 'o': ('office', '総務部'), 'e': ('elevator', 'エレベーター'), 'i': ('inn', '休憩室'), 'h': ('shop', '売店')}
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            if c in lab: g[y][x] = 'D'; ev = dict(x=x, y=y, type='building', id=lab[c][0], label=lab[c][1]); ev.update(price=0) if c == 'i' else None; evs.append(ev)
            elif c in 'abc': g[y][x] = '.'; spots[c] = (x, y)
            elif c == 'x': g[y][x] = '='; evs.append(dict(x=x, y=y, type='exit', to='site', tx=8 + (x - 8), ty=1, need='E4-boss', needmsg='（正面玄関の外は、新しい工場の敷地につながる。いまは用がない）'))
    npcs = list(old['company'].get('npcs', []))
    for n, c in zip(npcs, 'abc'): n['x'], n['y'] = spots[c]
    check('company', g, evs)
    new['company'] = dict(arrive=old['company'].get('arrive'), name='ハタラク商事 本社 1階ロビー', tiles=[''.join(r) for r in g], encounter=False, indoor='office', bgm=old['company'].get('bgm', 'village'), events=evs, npcs=npcs)
    floors.insert(0, dict(map='company', label='1F ロビー（医務室・総務部・売店）', x=next(e['x'] for e in evs if e.get('id') == 'elevator'), y=4, need=None))
    # 工場の敷地
    g = grid(SITE); evs = []; doors = {}
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            if c in 'ABCDEFG': g[y][x] = 'D'; doors[c] = (x, y)
            elif c == 'o': g[y][x] = 'D'; evs.append(dict(x=x, y=y, type='building', id='office', label='総務部工場窓口'))
            elif c == 'i': g[y][x] = 'D'; evs.append(dict(x=x, y=y, type='building', id='inn', label='工場の食堂', price=0))
            elif c == 'x': evs.append(dict(x=x, y=y, type='exit', to='company', tx=x, ty=14))
    for i, (mid, tmpl, flip, d, label) in enumerate(PART2):
        make(mid, tmpl, flip, 'factory' if tmpl != 'meeting' else 'office', label, 2)
        dx, dy = doors[d]; need = (PART2[i - 1][0][1:] + '-boss') if i else None
        ev = dict(x=dx, y=dy, type='exit', to=mid, label=label, short=SHORT[mid])
        back = next(e for e in new[mid]['events'] if e['type'] == 'exit')
        ev['tx'], ev['ty'] = back['x'], back['y'] + 1
        if need: ev.update(need=need, needmsg='（この建物は、前の建物の立入調査が終わってから）')
        evs.append(ev)
        for e in new[mid]['events']:
            if e['type'] == 'exit': e['tx'], e['ty'] = dx, dy + 1
    wsite = sorted({m for p in PART2[:4] for m in wild[p[0]]})
    check('site', g, evs)
    new['site'] = dict(arrive=['新工場の敷地に出た。', '正門の先に、塗装棟・研磨棟・プレス棟・保全棟が並んでいる。建物には、左上から順に入っていこう。'], name='新工場の敷地', tiles=[''.join(r) for r in g], encounter=True, encTiles=[], bgm='field', wild=wsite, wildPre=wsite[:1], events=evs, npcs=[])
    # 古い屋外の地図（yume*）は使わない
    for k in list(M):
        if k.startswith('yume') or k in new: M.pop(k)
    M.update(new)
    # 本社ロビーの正面玄関の着地点
    W['floors'] = floors
    W['start'] = dict(map='company', x=8, y=12, night=False, inn=dict(map='company', x=4, y=9))
    return W
