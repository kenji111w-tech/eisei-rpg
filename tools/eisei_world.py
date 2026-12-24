# 衛生管理者RPG「ハタラク商事 衛生管理者 事件簿」の世界データ（data/world.json）を作る
# 地図の形は乙4 RPGの地図（tools/base_maps.json）を借りて、名前・出来事・人を入れ替える（会社の敷地＝屋外、職場＝屋内）
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__))
BASE = json.load(open(os.path.join(H, 'base_maps.json')))
from eisei_story import STORY, STAGES, ENEMIES, SKILLS, MYSTERIES, MAPS_EXTRA

def tiles(k): return copy.deepcopy(BASE[k]['tiles'])

MAPS = {}
# ---- ハタラク商事 本社（はじまりの場所。本社の建物が並ぶ敷地） ----
COMPANY_TILES = [r.replace('X', '.') for r in tiles('village')]
MAPS['company'] = dict(name='ハタラク商事 本社', tiles=COMPANY_TILES, encounter=False, bgm='village', events=[
    dict(x=3, y=4, type='building', id='mentor', label='医務室'),
    dict(x=12, y=4, type='building', id='office', label='総務部'),
    dict(x=3, y=10, type='building', id='inn', label='休憩室', price=0),
    dict(x=12, y=10, type='building', id='shop', label='売店'),
    dict(x=7, y=0, type='exit', to='yume1', tx=9, ty=15), dict(x=8, y=0, type='exit', to='yume1', tx=10, ty=15),
    dict(x=6, y=1, type='sign', label='↑北 中庭', text='看板：「↑ 本社の中庭　この先、営業部フロアなどの各職場」'),
], npcs=[
    dict(x=5, y=7, look='villager', talk=['最近、なんだか疲れが取れなくて……。', '会社に来ると、肩がずしっと重くなる気がするんだ。'], aiko='V0'),
    dict(x=10, y=12, look='child', talk=['今日は、家族の職場見学の日なんだ！ ミマモリ先生は医務室にいるよ。', '昔は大きな工場の産業医だったんだって！']),
    dict(x=13, y=7, look='villager2', talk=['社長は、これから人をどんどん増やすつもりらしい。', '人が増えると、決まりごとも増えるんだってさ。']),
])
# 職場（町）の短い呼び名（看板用）
SHORT = dict(tS1='営業部', tS2='社員食堂', tS3='設計部', tS4='コールセンター', tK1='総務部', tK2='健康管理室', tK3='新事務所', tK4='人事部',
             tE1='物流倉庫', tE2='開発部', tE3='休憩室・屋上', tE4='厨房・救護室', tY1='塗装ライン', tY2='研磨ライン', tY3='プレス棟', tY4='保全課',
             tZ1='安全衛生管理室', tZ2='化学物質倉庫', tZ3='健康管理センター')
# ---- 本社の中庭（屋外。不調の原因の魔物が出る） ----
MAPS['yume1'] = dict(name='本社の中庭', tiles=tiles('field'), encounter=True, bgm='field', wild=['tsukare', 'hemato', 'shinzou', 'mumeneki', 'katamarazu'], wildPre=['tsukare'], events=[
    dict(x=9, y=1, type='exit', to='tS1', tx=8, ty=14), dict(x=10, y=1, type='exit', to='tS1', tx=9, ty=14),
    dict(x=9, y=16, type='exit', to='company', tx=7, ty=1), dict(x=10, y=16, type='exit', to='company', tx=8, ty=1),
    dict(x=11, y=15, type='sign', label='↓本社', text='看板：「↓ 本社（医務室・総務部・休憩室・売店）」'),
    dict(x=11, y=2, type='sign', label='↑営業部', text='看板：「↑ 本館　営業部フロア」'),
], npcs=[])
def town(mid, base, tid, name, back, fwd, office='総務部窓口', bgm='town_law', npcs=(), back_label='', fwd_label='', fwd_need=True):
    """乙4の町の地図を借りて、職場をつくる。back＝南の出口の行き先、fwd＝東の出口の行き先"""
    B = BASE[base]; ev = []; old = None
    for e in B['events']:
        e = dict(e)
        if e['type'] == 'stage':
            old = old or e['id'].split('-')[0]; e['id'] = tid + '-' + e['id'].split('-')[1]
        elif e['type'] == 'exit' and e['y'] >= 14: e['to'] = back; e['tx'], e['ty'] = e['x'] + 1, 2
        elif e['type'] == 'exit':
            if not fwd: continue
            e['to'] = fwd; e['tx'], e['ty'] = 1, 8
            if fwd_need: e.update(need=tid + '-boss', needmsg='（この先は、この職場の事件が片づくまで通れないようだ）')
            else: e.pop('need', None); e.pop('needmsg', None)
        elif e['type'] == 'building' and e['id'] == 'office': e['label'] = office
        elif e['type'] == 'building' and e['id'] == 'inn': e['label'] = '休憩室'
        elif e['type'] == 'building' and e['id'] == 'shop': e['label'] = '売店'
        elif e['type'] == 'building': continue
        elif e['type'] == 'sign':
            if '南' in e['label']: e.update(label='↓出口', text='看板：「↓ 南の出口　' + back_label + '」')
            elif fwd: e.update(label='→東', text='看板：「→ 東の出口　' + fwd_label + '（この職場の事件を解決すると通れる）」')
            else: continue
        ev.append(e)
    MAPS[mid] = dict(name=name, tiles=tiles(base), encounter=False, bgm=bgm, events=ev, npcs=list(npcs))

def field(mid, base, name, back, back_xy, fwd, wild, back_label, fwd_label):
    """乙4の草原の地図を借りて、会社の敷地（屋外）をつくる。西（または南）の出口＝back、北の出口＝fwd"""
    B = BASE[base]; ev = []
    for e in B['events']:
        e = dict(e)
        if e['type'] == 'stage': continue
        if e['type'] == 'exit':
            if e['y'] <= 1: e['to'] = fwd; e['tx'], e['ty'] = (8 if e['x'] == 9 else 9), 14
            else: e['to'] = back; e['tx'], e['ty'] = back_xy
            if 'need' in e:
                if mid != 'yume13': continue
                e.pop('need', None); e.pop('needmsg', None)  # 新工場の正門前：北の出口（工場へ）が消えていたのを残す
        if e['type'] == 'sign':
            if e['y'] <= 2 or e['label'].startswith('↑'): e['text'] = '看板：「↑ ' + fwd_label + '」'; e['label'] = '↑' + SHORT.get(fwd, fwd_label[:5])
            elif e['label'].startswith('→'): continue
            else: e['text'] = '看板：「' + back_label + '」'; e['label'] = '←' + SHORT.get(back, '')
        ev.append(e)
    tl = tiles(base); exits = {(e['x'], e['y']) for e in ev if e['type'] == 'exit'}
    for y, row in enumerate(tl):  # 乙4の地図にあったダンジョンの入口（石の壁と扉）は、会社の敷地では木にする
        tl[y] = ''.join('T' if c in '#DX' and (x, y) not in exits else c for x, c in enumerate(row))
    MAPS[mid] = dict(name=name, tiles=tl, encounter=True, bgm='field', wild=wild, wildPre=wild[:1], events=ev, npcs=[])

# ---- 第1部 本社編：からだの章（労働生理） ----
town('tS1', 'town1', 'S1', '営業部フロア', 'yume1', 'yume2', back_label='中庭をぬけて、本社の医務室・総務部へ', fwd_label='遊歩道をぬけて、社員食堂へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['朝から、めまいと息切れがひどくて……。', '顔色が悪いって、お客さんにまで言われるんだ。'], aiko='S1'),
    dict(x=11, y=9, look='villager2', talk=['昼休みも外回り、帰りは毎晩おそい。', '朝ごはん？ そんなひま、ないよ。']),
    dict(x=6, y=12, look='child', talk=['新人です！ 夜おそく、部長の席のあたりで、黒いマントみたいな影を見ました……。']),
])
field('yume2', 'field2', '本社の遊歩道', 'tS1', (16, 7), 'tS2', ['hemato', 'shinzou', 'mumeneki', 'katamarazu', 'ikitome', 'kamado', 'shoukaf', 'kanzou'], '← 営業部フロア', '社員食堂')
town('tS2', 'town2', 'S2', '社員食堂', 'yume2', 'yume3', back_label='遊歩道をぬけて、営業部フロアへ', fwd_label='駐車場わきの通りをぬけて、設計部・デザイン室へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['換気扇が止まってから、食堂の空気がよどんでる。', '階段をのぼるだけで、息が切れちまうよ。'], aiko='S2'),
    dict(x=11, y=10, look='villager2', talk=['昼休みは15分。大盛りをかきこんで、すぐ仕事さ。', '午後は、おなかが重くて動けないんだ。']),
    dict(x=6, y=13, look='child', talk=['食堂のパートです。倉庫のおくから、ごうごうって大きな寝息が聞こえるの……。']),
])
field('yume3', 'field3', '駐車場わきの通り', 'tS2', (16, 8), 'tS3', ['ikitome', 'kamado', 'shoukaf', 'kanzou', 'nyuron', 'jiritsu', 'pinboke', 'kinniku'], '← 社員食堂', '設計部・デザイン室')
town('tS3', 'town4', 'S3', '設計部・デザイン室', 'yume3', 'yume4', back_label='駐車場わきの通りをぬけて、社員食堂へ', fwd_label='小道をぬけて、夜間コールセンターへ', npcs=[
    dict(x=5, y=5, look='villager', talk=['手首がしびれて、マウスがうまく動かせないんだ。', '夕方になると、図面の細かい線が見えなくなる。'], aiko='S3'),
    dict(x=12, y=10, look='villager2', talk=['床にも机にも、ケーブルが張りめぐらされている。', 'さわると、ぴりっとしびれるんだ。']),
    dict(x=6, y=13, look='child', talk=['アルバイトです。天井裏で、何かがカサカサ動く音がするんです……。']),
])
field('yume4', 'field2', '別館への小道', 'tS3', (16, 8), 'tS4', ['nyuron', 'jiritsu', 'pinboke', 'kinniku', 'jinzou', 'hormon', 'taion', 'yofukashi'], '← 設計部・デザイン室', '夜間コールセンター')
town('tS4', 'town5', 'S4', '夜間コールセンター', 'yume4', 'yume5', back_label='小道をぬけて、設計部・デザイン室へ', fwd_label='本館前の広場をぬけて、総務部と役員会議室へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['もう何日も、夜に眠れないんだ。', '昼間は頭がぼんやりして、仕事にならないよ。'], aiko='S4'),
    dict(x=12, y=10, look='villager2', talk=['昼番と夜番が、毎日でたらめに入れかわる。', 'あれじゃ、体のリズムがくるっちまう。']),
    dict(x=6, y=13, look='child', talk=['夜勤の新人です。真夜中、サーバー室から、ひづめの音みたいなのが聞こえました……。']),
])
field('yume5', 'field3', '本館前の広場', 'tS4', (16, 7), 'tK1', ['jinzou', 'hormon', 'taion', 'yofukashi', 'kuseki', 'mujunkai', 'hatarakanai', 'iinkai'], '← 夜間コールセンター', '総務部と役員会議室')
# ---- 法令の章（関係法令）：社員が50人に ----
town('tK1', 'town6', 'K1', '総務部と役員会議室', 'yume5', 'yume6', back_label='本館前の広場をぬけて、夜間コールセンターへ', fwd_label='本館うらの庭をぬけて、健康管理室へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['社員が50人になったのに、衛生の担当者の席は空っぽなんだ。', 'だれが何をするのか、だれも知らない。'], aiko='K1'),
    dict(x=12, y=10, look='villager2', talk=['役員会議室には、ほこりがつもっている。', '「話し合いなんて時間のむだだ」って、だれかが言ったそうだ。']),
    dict(x=6, y=13, look='child', talk=['新人です。役員会議室の黒いいすに、王冠をかぶった大男がすわってたんです！']),
])
field('yume6', 'field2', '本館うらの庭', 'tK1', (16, 8), 'tK2', ['kuseki', 'mujunkai', 'hatarakanai', 'iinkai', 'kenwasure', 'shinyagyo', 'karuteyabu', 'choujikan'], '← 総務部と役員会議室', '健康管理室')
town('tK2', 'town7', 'K2', '健康管理室', 'yume6', 'yume7', back_label='本館うらの庭をぬけて、総務部と役員会議室へ', fwd_label='通りをぬけて、新しい事務所フロアへ', npcs=[
    dict(x=5, y=5, look='villager', talk=['入社してから、一度も健康診断を受けていないんだ。', '自分の体がどうなってるのか、わからない。'], aiko='K2'),
    dict(x=12, y=10, look='villager2', talk=['毎晩おそくまで働いて、へとへとだよ。', '相談しようにも、だれに言えばいいのか……。']),
    dict(x=6, y=13, look='child', talk=['新人です。地下の書庫で、ガイコツみたいな人が書類を燃やしてたんです！']),
])
field('yume7', 'field3', '新しい事務所ビルへの通り', 'tK2', (16, 7), 'tK3', ['kenwasure', 'shinyagyo', 'karuteyabu', 'choujikan', 'gyuugyuu', 'kuchou', 'kurayami', 'benjo'], '← 健康管理室', '新しい事務所フロア')
town('tK3', 'town8', 'K3', '新しい事務所フロア', 'yume7', 'yume8', back_label='通りをぬけて、健康管理室へ', fwd_label='社員寮への道をぬけて、人事部・勤怠管理室へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['新しい事務所が、ぎゅうぎゅうづめで息苦しいんだ。', '窓も開かないし、頭が痛くなってくる。'], aiko='K3'),
    dict(x=12, y=10, look='villager2', talk=['照明は切れたまま、そうじもしない。', 'トイレの前には、いつも長い行列さ。']),
    dict(x=6, y=13, look='child', talk=['新人です。地下室から、カビくさいにおいがするんです。何か大きいのが動いてました！']),
])
field('yume8', 'field2', '社員寮への道', 'tK3', (16, 8), 'tK4', ['gyuugyuu', 'kuchou', 'kurayami', 'benjo', 'yasumasen', 'zangyou', 'yuukyuu', 'kisoku'], '← 新しい事務所フロア', '人事部・勤怠管理室')
town('tK4', 'town9', 'K4', '人事部・勤怠管理室', 'yume8', 'yume9', back_label='社員寮への道をぬけて、新しい事務所フロアへ', fwd_label='構内道路をぬけて、物流倉庫へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['朝から晩まで、休みなしで働いてるんだ。', '昼ごはんを食べるひまもない。'], aiko='K4'),
    dict(x=12, y=10, look='villager2', talk=['有給休暇？ そんなもの、とったことがないね。', '妻は妊娠中なのに、夜中まで働いている……。']),
    dict(x=6, y=13, look='child', talk=['新人です。ロビーの大時計の上に、マントの男がいて、針を止めてたんです！']),
])
field('yume9', 'field3', '物流倉庫への構内道路', 'tK4', (16, 7), 'tE1', ['yasumasen', 'zangyou', 'yuukyuu', 'kisoku', 'mushiatsu', 'atsusa', 'mabushi', 'yodomi'], '← 人事部・勤怠管理室', '物流倉庫')
# ---- 労働衛生の章：社員は200人をこえた ----
town('tE1', 'town10', 'E1', '物流倉庫', 'yume9', 'yume10', bgm='town_chem', back_label='構内道路をぬけて、人事部・勤怠管理室へ', fwd_label='トラック置き場わきの通りをぬけて、システム開発部へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['倉庫の中が、むしむしして息苦しいんだ。', 'まぶしいのに、手もとは暗い。目がしょぼしょぼするよ。'], aiko='E1'),
    dict(x=12, y=10, look='villager2', talk=['夏になると、仕事中にたおれる人が出るんだ。', '水を飲むひまも、休むひまもないってさ。']),
    dict(x=6, y=13, look='child', talk=['新人です。地下のボイラー室から、白いゆげがもくもく出てるんです。何か大きいのがいます！']),
])
field('yume10', 'field2', 'トラック置き場わきの通り', 'tE1', (16, 8), 'tE2', ['mushiatsu', 'atsusa', 'mabushi', 'yodomi', 'gansei', 'katakori', 'youtsuu', 'fukai'], '← 物流倉庫', 'システム開発部')
town('tE2', 'town11', 'E2', 'システム開発部', 'yume10', 'yume11', bgm='town_chem', back_label='トラック置き場わきの通りをぬけて、物流倉庫へ', fwd_label='渡りろうかの下の庭をぬけて、休憩室と屋上へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['一日中、画面を見ていて目がしょぼしょぼする。', '肩も首もがちがちだよ。'], aiko='E2'),
    dict(x=12, y=10, look='villager2', talk=['重いサーバーを、ひとりで持ち上げさせられて、腰を痛めたんだ。', '休む場所も、着がえる場所もない。']),
    dict(x=6, y=13, look='child', talk=['新人です。サーバー室の床下に、背中をまるめた大きなヘビがいたんです！']),
])
field('yume11', 'field3', '渡りろうかの下の庭', 'tE2', (16, 7), 'tE3', ['gansei', 'katakori', 'youtsuu', 'fukai'], '← システム開発部', '休憩室と屋上')
town('tE3', 'town12', 'E3', '休憩室と屋上', 'yume11', 'yume12', bgm='town_chem', back_label='渡りろうかの下の庭をぬけて、システム開発部へ', fwd_label='中庭の噴水広場をぬけて、食堂の厨房と救護室へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['なんだか、毎日気持ちが重くてね……。', 'だれに相談したらいいのか、わからないんだ。'], aiko='E3'),
    dict(x=12, y=10, look='villager2', talk=['喫煙所の煙が、休憩室までもれてくるんだ。', '吸わない人も、せきが止まらないよ。']),
    dict(x=6, y=13, look='child', talk=['新人です。黒いずきんの人が、大きな袋をかついで、屋上の物置に入っていきました！']),
])
field('yume12', 'field2', '中庭の噴水広場', 'tE3', (16, 8), 'tE4', ['utsuutsu', 'gorone', 'kemuri', 'gomakashi'], '← 休憩室と屋上', '食堂の厨房と救護室')
# town3 には東の出口がないので、11行目に東への道と出口・看板を足す
_t3 = BASE['town3']
_r = _t3['tiles'][11]
_t3['tiles'][11] = (_r[:8] + '=' * 10) if isinstance(_r, str) else (_r[:8] + ['='] * 10)
_t3['events'] = [e for e in _t3['events'] if not (e['type'] == 'building' and e['id'] == 'koshujo')] + [dict(x=17, y=11, type='exit', to='x'), dict(x=16, y=10, type='sign', label='→東', text='')]
town('tE4', 'town3', 'E4', '食堂の厨房と救護室', 'yume12', 'yume13', bgm='town_chem', back_label='中庭の噴水広場をぬけて、休憩室と屋上へ', fwd_label='新工場の正門へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['食堂で食べたら、みんなおなかをこわしたんだ。', '卵料理と、作り置きの煮物があやしい……。'], aiko='E4'),
    dict(x=12, y=10, look='villager2', talk=['食堂で人がたおれたのに、だれも何をしたらいいかわからなかった。', 'AEDって、どう使うんだい？']),
    dict(x=6, y=13, look='child', talk=['調理の新人です。厨房の裏口で、とんがり帽子のおばあさんが、大きなお鍋をかきまぜてたんです！']),
])
# ---- 第2部 新工場編（第一種の範囲）：工場で働く人は1,000人をこえる ----
field('yume13', 'field4', '新工場の正門前', 'tE4', (16, 11), 'tY1', ['dokutamago', 'noronoro', 'battari', 'houtai'], '← 本社 食堂の厨房と救護室', '新工場 塗装・化学ライン')
town('tY1', 'town2', 'Y1', '新工場 塗装・化学ライン', 'yume13', 'yume14', office='総務部工場窓口', bgm='town_chem', back_label='正門をぬけて、本社の食堂の厨房と救護室へ', fwd_label='資材置き場の通りをぬけて、研磨・粉体ラインへ', npcs=[
    dict(x=5, y=5, look='villager', talk=['塗装ブースに入ると、頭がくらくらするんだ。', '手足もしびれてきた……。'], aiko='Y1'),
    dict(x=12, y=10, look='villager2', talk=['溶接場の仲間が、おなかが痛いと言ってたおれた。', '顔色も、ずっと悪いんだ。']),
    dict(x=6, y=13, look='child', talk=['見習いです。タンク室のおくに、首がいっぱいある大きなヘビがいるって、うわさです！']),
])
field('yume14', 'field3', '資材置き場の通り', 'tY1', (16, 8), 'tY2', ['yuuki', 'namari', 'gasumore', 'joutai'], '← 塗装・化学ライン', '研磨・粉体ライン')
town('tY2', 'town4', 'Y2', '新工場 研磨・粉体ライン', 'yume14', 'yume15', office='総務部工場窓口', bgm='town_chem', back_label='資材置き場の通りをぬけて、塗装・化学ラインへ', fwd_label='構内道路をぬけて、プレス・検査棟へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['前の職場で何十年も石をけずってきたら、息が苦しくなってな……。', '今はもう、少し歩くだけで息切れだ。'], aiko='Y2'),
    dict(x=12, y=10, look='villager2', talk=['ピットに落ちた仲間を助けに入ったやつまで、たおれちまった。', '中には、何もないように見えたのに……。']),
    dict(x=6, y=13, look='child', talk=['見習いです。集じん室に、砂でできた大きな人がいるんです！']),
])
field('yume15', 'field2', '工場の構内道路', 'tY2', (16, 8), 'tY3', ['jinpai', 'keisand', 'sanketsu', 'chissoboss'], '← 研磨・粉体ライン', 'プレス・検査棟')
town('tY3', 'town5', 'Y3', '新工場 プレス・検査棟', 'yume15', 'yume16', office='総務部工場窓口', bgm='town_chem', back_label='構内道路をぬけて、研磨・粉体ラインへ', fwd_label='工場の緑地をぬけて、設備保全課と測定室へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['え？ なんだって？ ……最近、高い音が聞こえにくくてな。', '機械の音には、もうなれたと思ってたんだが。'], aiko='Y3'),
    dict(x=12, y=10, look='villager2', talk=['寒い朝になると、指が真っ白になるんだ。', '振動工具を毎日にぎってるせいかな……。']),
    dict(x=6, y=13, look='child', talk=['見習いです。地下の機械室に、角のはえた大きなけものがいるんです！ 機械をバリバリ食べてました！']),
])
field('yume16', 'field3', '工場の緑地', 'tY3', (16, 7), 'tY4', ['souon', 'shindou', 'housha', 'genatsu'], '← プレス・検査棟', '設備保全課と測定室')
town('tY4', 'town6', 'Y4', '新工場 設備保全課と測定室', 'yume16', 'yume17', office='総務部工場窓口', bgm='town_chem', back_label='工場の緑地をぬけて、プレス・検査棟へ', fwd_label='中央広場をぬけて、安全衛生管理室へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['局所排気装置が止まってから、工場の中がけむたくてな。', 'マスクも、どれを使えばいいのかわからないんだ。'], aiko='Y4'),
    dict(x=12, y=10, look='villager2', talk=['特殊健康診断？ 一度も受けてないよ。', '記録も、どこにあるのやら。']),
    dict(x=6, y=13, look='child', talk=['見習いです。大煙突のてっぺんに、黒いドラゴンがいるんです！']),
])
field('yume17', 'field2', '工場の中央広場', 'tY4', (16, 8), 'tZ1', ['hakarazu', 'gyakufuu', 'nomask', 'mimic'], '← 設備保全課と測定室', '安全衛生管理室')
town('tZ1', 'town7', 'Z1', '工場 安全衛生管理室', 'yume17', 'yume18', office='総務部工場窓口', back_label='中央広場をぬけて、設備保全課と測定室へ', fwd_label='倉庫への通りをぬけて、化学物質倉庫へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['作業主任者？ そんな人、見たことないな。', '危ない作業も、みんな勝手にやってるよ。'], aiko='Z1'),
    dict(x=12, y=10, look='villager2', talk=['このびん、ラベルがはがれてて、中身がわからないんだ。', 'SDS？ なんだい、それは。']),
    dict(x=6, y=13, look='child', talk=['見習いです。夜になると、よろいの将軍が最上階の監視室に上っていくんです！']),
])
field('yume18', 'field3', '化学物質倉庫への通り', 'tZ1', (16, 7), 'tZ2', ['fuzai', 'mukyouiku', 'yamiseizou', 'nolabel'], '← 安全衛生管理室', '化学物質倉庫')
town('tZ2', 'town8', 'Z2', '工場 化学物質倉庫', 'yume18', 'yume19', office='総務部工場窓口', back_label='倉庫への通りをぬけて、安全衛生管理室へ', fwd_label='並木道をぬけて、健康管理センターへ', npcs=[
    dict(x=5, y=5, look='villager', talk=['塗料倉庫の換気扇が止まってて、頭がくらくらするんだ。', '有機溶剤の掲示も、だれかにはがされてた。'], aiko='Z2'),
    dict(x=12, y=10, look='villager2', talk=['マンホールの中の作業、測定もしないで入らされるんだ。', '見張りもいないし、こわくてしかたない。']),
    dict(x=6, y=13, look='child', talk=['見習いです。荷置き場に、首が4つあるおっきな獣がいるんです！ 規則集をむしゃむしゃ食べてました！']),
])
field('yume19', 'field2', '健康管理センターへの並木道', 'tZ2', (16, 8), 'tZ3', ['penkiya', 'tokkasasori', 'anagura', 'hibaku'], '← 化学物質倉庫', '健康管理センター')
town('tZ3', 'town9', 'Z3', '工場 健康管理センター', 'yume19', None, office='総務部工場窓口', back_label='並木道をぬけて、化学物質倉庫へ', npcs=[
    dict(x=5, y=5, look='villager', talk=['特殊健康診断の報告書が、どこかに消えちまったんだ。', '測定器も、ずっと動いてない。'], aiko='Z3'),
    dict(x=12, y=10, look='villager2', talk=['炉の前の仕事で、毎日4時間も5時間も残業だ。', '体じゅうが粉まみれで、息が苦しい……。']),
    dict(x=6, y=13, look='child', talk=['見習いです。最上階に、黒いスーツの人がいるんです！ 真夜中もずっと明かりがついてます！']),
])
for k, v in MAPS_EXTRA.items():
    if k in MAPS: MAPS[k].update(v)
# まだ作っていない町への出口は、看板に置きかえる（試作品）
for mid, M in MAPS.items():
    keep = []
    for e in M['events']:
        if e['type'] == 'exit' and e['to'] not in MAPS: e = dict(x=e['x'], y=e['y'] + (1 if e['y'] <= 1 else 0), type='sign', label='準備中', text='この先は、まだ準備中です。――試作品は、ここまでです。')
        keep.append(e)
    M['events'] = keep

W = dict(
    maps=MAPS,
    start=dict(map='company', x=7, y=12, night=False, inn=dict(map='company', x=3, y=11)),
    base=dict(
        hero=dict(id='hero', name='ユウ', lv=1, hp=30, mhp=30, mp=8, mmp=8, atk=9, def_=4),
        seiri=dict(id='seiri', name='セイリ', lv=1, hp=26, mhp=26, mp=10, mmp=10, atk=7, def_=5, bonusPrefix='S'),
        kanki=dict(id='kanki', name='カンキ', lv=20, hp=110, mhp=110, mp=40, mmp=40, atk=26, def_=20, bonusPrefix='EY'),
        sokutei=dict(id='sokutei', name='ソクテイ', lv=24, hp=120, mhp=120, mp=50, mmp=50, atk=27, def_=21, bonusPrefix='YE'),
        houki=dict(id='houki', name='ホウキ', lv=12, hp=70, mhp=70, mp=30, mmp=30, atk=18, def_=13, bonusPrefix='KZ'),
    ),
    memberNames=dict(hero='主人公', seiri='セイリ', houki='ホウキ', kanki='カンキ', sokutei='ソクテイ'),
    subjectByPrefix=dict(S='労働生理', K='関係法令', E='労働衛生', Y='労働衛生（有害）', Z='関係法令（有害）', V='導入', T='導入'),
    chapterOf=dict(S=1, K=2, E=3, Y=4, Z=5),
    stages=STAGES, enemies=ENEMIES, skills=SKILLS, mysteries=MYSTERIES, story=STORY,
    items={
        'yakusou': dict(name='やくそう', price=8, desc='味方1人のHPを最大HPの3割（15以上）回復'),
        'mizu': dict(name='まほうのみず', price=15, desc='味方1人のMPを5回復'),
        'jouyaku': dict(name='上やくそう', price=60, desc='味方1人のHPを最大HPの7割（40以上）回復（知恵の釜でも作れる）'),
        'keshi': dict(name='けしけし草', price=0, desc='問題に答える時に使うと、まちがいの選択肢を消す（5択は2つ、3択は1つ）。ヒントを使ったあつかいになる（知恵の釜で作る）'),
    },
    recipes={'keshi': dict(need=[['yakusou', 2]]), 'jouyaku': dict(need=[['yakusou', 2], ['mizu', 1]])},
)
# 地図を「本社ビルの階」と「工場の敷地」に作りかえる
import eisei_layout
W = eisei_layout.build(W)
# def は Python の予約語なので def_ と書いて、ここで直す
for m in W['base'].values(): m['def'] = m.pop('def_')
# 現場の「絵で見る」（stages[*].pics）は、今の world.json に付けてあるものを引きつぐ（ここでは作らない）
try:
    _old = json.load(open(os.path.join(H, '..', 'data', 'world.json')))['stages']
    for _sid, _st in W['stages'].items():
        if _old.get(_sid, {}).get('pics'): _st['pics'] = _old[_sid]['pics']
except FileNotFoundError: pass
json.dump(W, open(os.path.join(H, '..', 'data', 'world.json'), 'w'), ensure_ascii=False, indent=1)
print('maps', len(MAPS), 'stages', len(STAGES), 'enemies', len(ENEMIES))
