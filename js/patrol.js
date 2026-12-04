// 職場巡視（間違い探し）：職場の絵から、法令や指針に合わない所をタップで見つける
// 座標は 300×260 の論理座標。bad:true が問題点、bad:false は「正しくできている所」（ひっかけ）
const W = 300, H = 260;
function rr(g, x, y, w, h, r, fill, stroke) { g.beginPath(); g.roundRect ? g.roundRect(x, y, w, h, r) : g.rect(x, y, w, h); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = 1.5; g.stroke(); } }
function tag(g, text, x, y, bg = '#fff', fg = '#222', fs = 13) { g.font = `900 ${fs}px sans-serif`; const w = g.measureText(text).width + 8; rr(g, x - w / 2, y - fs / 2 - 3, w, fs + 6, 4, bg, '#333'); g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, x, y + 1); }
function person(g, x, y, { body = '#3d5a80', skin = '#f3d3b0', hair = '#3a2a1a', cap = null, mask = false, plug = false, bend = false } = {}) {
  g.save(); g.translate(x, y); if (bend) g.rotate(.5);
  rr(g, -8, -6, 16, 22, 5, body); rr(g, -7, 14, 6, 12, 2, '#333'); rr(g, 1, 14, 6, 12, 2, '#333');
  g.beginPath(); g.arc(0, -14, 9, 0, 7); g.fillStyle = skin; g.fill();
  g.beginPath(); g.arc(0, -17, 9, Math.PI, 0); g.fillStyle = hair; g.fill();
  if (cap) { rr(g, -10, -27, 20, 8, 3, cap); }
  g.fillStyle = '#222'; g.fillRect(-4, -15, 2, 2); g.fillRect(2, -15, 2, 2);
  if (mask) rr(g, -6, -12, 12, 7, 3, '#e8eef2', '#8a9aa6');
  if (plug) { g.beginPath(); g.arc(-9, -14, 3, 0, 7); g.arc(9, -14, 3, 0, 7); g.fillStyle = '#f39c12'; g.fill(); }
  g.restore();
}
function room(g, floor, wall) { g.fillStyle = wall; g.fillRect(0, 0, W, 90); g.fillStyle = floor; g.fillRect(0, 90, W, H - 90); g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(0, 88, W, 3); }
function desk(g, x, y, w = 56) { rr(g, x, y, w, 22, 3, '#c9a77a', '#8a6a44'); rr(g, x + 4, y + 22, 4, 12, 1, '#8a6a44'); rr(g, x + w - 8, y + 22, 4, 12, 1, '#8a6a44'); }
function monitor(g, x, y, s = 1) { rr(g, x, y, 30 * s, 20 * s, 2, '#222'); rr(g, x + 2 * s, y + 2 * s, 26 * s, 16 * s, 1, '#5fa8d3'); g.fillStyle = '#444'; g.fillRect(x + 13 * s, y + 20 * s, 4 * s, 6 * s); }
function windowW(g, x, y, w, h, blocked) { rr(g, x, y, w, h, 2, '#bfe3f5', '#7a8a96'); g.strokeStyle = '#7a8a96'; g.beginPath(); g.moveTo(x + w / 2, y); g.lineTo(x + w / 2, y + h); g.stroke(); if (blocked) { for (let i = 0; i < 3; i++) rr(g, x + 2 + i * (w - 4) / 3, y + h * .25, (w - 4) / 3 - 2, h * .75, 2, '#b8895a', '#7a5a3a'); } }
function box(g, x, y, w = 22, h = 18, c = '#c8a064') { rr(g, x, y, w, h, 2, c, '#7a5a30'); g.strokeStyle = '#7a5a30'; g.beginPath(); g.moveTo(x, y + h / 2); g.lineTo(x + w, y + h / 2); g.stroke(); }
function can(g, x, y, open, c = '#c0392b') { rr(g, x, y, 22, 28, 3, c, '#555'); rr(g, x + 3, y - 4, 16, 5, 2, open ? '#222' : '#888'); if (open) { g.fillStyle = 'rgba(160,220,120,.7)'; for (let i = 0; i < 3; i++) { g.beginPath(); g.arc(x + 8 + i * 5, y - 10 - i * 5, 4 + i, 0, 7); g.fill(); } } }

export const PATROL = [
  { id: 'p1', name: '事務所', need: null, wall: '#e9e4d8', floor: '#c7ccd3',
    intro: '営業部の事務所を巡視する。事務所衛生基準規則に合わない所を探そう。',
    deco(g) { desk(g, 30, 120); desk(g, 120, 120); desk(g, 210, 120); monitor(g, 45, 100); monitor(g, 135, 100); monitor(g, 225, 100); person(g, 150, 175); person(g, 60, 178, { body: '#7a4a6a', hair: '#5a3a20' }); },
    items: [
      { x: 70, y: 45, bad: true, name: '窓が棚でふさがれている', why: '窓など、直接外気に向かって開けられる部分は、床面積の《20分の1以上》必要。ふさぐと換気できない。', draw: g => windowW(g, 40, 20, 60, 50, true) },
      { x: 175, y: 40, bad: true, name: '温度計が30℃', why: '空気調和設備があるなら、室温は《18℃以上28℃以下》になるよう努める。', draw: g => { rr(g, 161, 22, 28, 40, 4, '#fff', '#555'); tag(g, '30℃', 175, 42, '#fff', '#222', 13); } },
      { x: 240, y: 38, bad: true, name: '照明が消えて暗い（150ルクス）', why: '一般的な事務作業は《300ルクス以上》（付随的な作業は150ルクス以上）。', draw: g => { rr(g, 215, 22, 50, 10, 3, '#666'); tag(g, '150lx', 240, 48, '#fff', '#222', 12); } },
      { x: 255, y: 220, bad: true, name: '通路に段ボールが山積み', why: '通路は、通るのに支障がないよう、物を置かずに保つ。', draw: g => { box(g, 235, 210); box(g, 255, 212); box(g, 244, 194); } },
      { x: 40, y: 215, bad: false, name: '救急箱がある', why: '負傷者の手当てに必要な救急用具を備えるのは、正しい。', draw: g => { rr(g, 25, 205, 30, 22, 3, '#fff', '#c00'); g.fillStyle = '#c00'; g.fillRect(37, 209, 6, 14); g.fillRect(33, 213, 14, 6); } },
      { x: 128, y: 40, bad: false, name: '湿度計が55％', why: '相対湿度は《40％以上70％以下》に努める。55％なら大丈夫。', draw: g => { rr(g, 115, 26, 26, 28, 4, '#fff', '#555'); tag(g, '55%', 128, 40, '#fff', '#222', 11); } },
    ] },
  { id: 'p2', name: '社員食堂', need: 'S2-boss', wall: '#f3e6cf', floor: '#d9c9a8',
    intro: '社員食堂と炊事場を巡視する。食堂と炊事場の決まりを思い出そう。',
    deco(g) { desk(g, 20, 150, 70); desk(g, 110, 150, 70); person(g, 50, 140, { body: '#4a7a5a' }); person(g, 140, 140, { body: '#8a5a3a' }); rr(g, 200, 95, 95, 70, 4, '#e8e8e8', '#999'); tag(g, '炊事場', 248, 105, '#fff', '#333', 12); },
    items: [
      { x: 235, y: 140, bad: true, name: '調理する人が作業衣も帽子もなし', why: '炊事に従事する人には、専用の清潔な作業衣を着せる。', draw: g => person(g, 235, 140, { body: '#9a6ad0', hair: '#222' }) },
      { x: 275, y: 128, bad: true, name: 'ハエがとんでいる', why: 'ねずみ・昆虫の発生場所などの調査は《6か月以内ごとに1回》。見つけたら駆除する。', draw: g => { g.fillStyle = '#222'; [[270, 120], [282, 130], [276, 140]].forEach(([a, b]) => { g.beginPath(); g.arc(a, b, 3, 0, 7); g.fill(); g.strokeStyle = '#999'; g.beginPath(); g.moveTo(a - 5, b - 3); g.lineTo(a + 5, b - 3); g.stroke(); }); } },
      { x: 60, y: 45, bad: true, name: '「100人 ／ 60㎡」の食堂', why: '食堂の床面積は、1回に食事をする人《1人あたり1㎡以上》。100人なら100㎡以上必要。', draw: g => { rr(g, 20, 25, 80, 40, 5, '#fff8e0', '#a08040'); tag(g, '100人', 60, 37, '#fff', '#222', 12); tag(g, '60㎡', 60, 55, '#fff', '#222', 12); } },
      { x: 150, y: 220, bad: true, name: '食卓の下に生ごみのバケツ（ふたなし）', why: '汚物は決めた場所に捨て、ふたのある容器を使うなど、衛生的に処理する。', draw: g => { rr(g, 135, 205, 30, 26, 3, '#7a8a96', '#444'); g.fillStyle = '#6a8a3a'; g.beginPath(); g.arc(150, 206, 12, Math.PI, 0); g.fill(); } },
      { x: 150, y: 45, bad: false, name: '手洗い場に石けんがある', why: '食事の前の手洗いは、食中毒予防の基本。正しい。', draw: g => { rr(g, 128, 28, 44, 30, 4, '#dff', '#579'); rr(g, 160, 32, 8, 10, 2, '#f7c'); } },
      { x: 30, y: 220, bad: false, name: '冷水機（飲用水）', why: '労働者のために、清浄な飲用水を供給するのは正しい。', draw: g => { rr(g, 18, 200, 26, 40, 4, '#e6f2ff', '#4a6a8a'); rr(g, 22, 206, 18, 8, 2, '#5fa8d3'); } },
    ] },
  { id: 'p3', name: 'パソコン作業の島', need: 'S3-boss', wall: '#dfe7ee', floor: '#b9c2cc',
    intro: '設計部のパソコン作業を巡視する。情報機器作業のガイドラインを思い出そう。',
    deco(g) { desk(g, 20, 140, 120); desk(g, 160, 140, 120); },
    items: [
      { x: 70, y: 120, bad: true, name: '画面が目より高い', why: 'ディスプレイの画面の上の端は、目の高さとほぼ同じか、やや下にする。', draw: g => { monitor(g, 48, 82, 1.4); g.fillStyle = '#555'; g.fillRect(64, 112, 10, 28); person(g, 100, 155, { body: '#5a6a8a' }); } },
      { x: 250, y: 50, bad: true, name: '窓の光が画面に反射', why: '画面へのまぶしさ（グレア）を防ぐ。ブラインドや画面の向きで調整する。', draw: g => { windowW(g, 225, 20, 55, 50, false); g.fillStyle = 'rgba(255,255,200,.6)'; g.beginPath(); g.moveTo(230, 70); g.lineTo(260, 70); g.lineTo(230, 125); g.lineTo(205, 125); g.fill(); monitor(g, 200, 112); } },
      { x: 150, y: 40, bad: true, name: '「連続 2時間」の作業', why: '一連続の作業は《1時間を超えない》ようにし、次までに《10〜15分》の作業休止を入れる。', draw: g => { g.beginPath(); g.arc(150, 38, 18, 0, 7); g.fillStyle = '#fff'; g.fill(); g.strokeStyle = '#333'; g.stroke(); tag(g, '連続2h', 150, 38, '#fff', '#222', 11); } },
      { x: 230, y: 200, bad: true, name: '足が床に届かない', why: 'いすの高さを調整するか、足台を使い、足の裏全体が床につくようにする。', draw: g => { rr(g, 218, 170, 24, 8, 2, '#444'); g.fillStyle = '#444'; g.fillRect(228, 178, 4, 40); person(g, 230, 160, { body: '#3a7a6a' }); } },
      { x: 50, y: 40, bad: false, name: '画面まで50cm', why: '目から画面までは、おおむね《40cm以上》はなす。50cmなら大丈夫。', draw: g => tag(g, '画面まで50cm', 55, 40, '#fff', '#222', 11) },
      { x: 110, y: 215, bad: false, name: '書類台（ホルダー）を使っている', why: '書類と画面の視線の移動を少なくする工夫。正しい。', draw: g => { rr(g, 95, 200, 30, 26, 2, '#fff', '#777'); g.strokeStyle = '#999'; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(99, 206 + i * 5); g.lineTo(121, 206 + i * 5); g.stroke(); } } },
    ] },
  { id: 'p4', name: '物流倉庫', need: 'E1-boss', wall: '#d8d2c4', floor: '#a9a294',
    intro: '物流倉庫を巡視する。腰痛予防と暑さ対策を思い出そう。',
    deco(g) { for (let i = 0; i < 4; i++) { box(g, 10 + i * 24, 60, 22, 26); box(g, 10 + i * 24, 34, 22, 26); } },
    items: [
      { x: 150, y: 165, bad: true, name: '腰を曲げたまま重い箱を持ち上げる', why: '重い物は、ひざを曲げて腰を落とし、体に近づけて持つ。', draw: g => { person(g, 145, 160, { body: '#6a5a3a', bend: true }); box(g, 158, 178, 26, 20); } },
      { x: 250, y: 160, bad: true, name: '男性1人で「体重の60％」の箱', why: '人力で扱う重量は、男性は体重の《おおむね40％以下》が目安（女性はその60％くらい）。', draw: g => { person(g, 240, 160, { body: '#2a5a8a' }); box(g, 250, 150, 30, 24); tag(g, '体重の60%', 265, 135, '#fff', '#222', 11); } },
      { x: 200, y: 40, bad: true, name: 'WBGT 31℃なのに水も休憩所もない', why: 'WBGTが基準値をこえるときは、休憩・水分と塩分の補給・作業時間の短縮などの対策をとる。', draw: g => { rr(g, 172, 22, 56, 36, 5, '#fff', '#555'); tag(g, 'WBGT31', 200, 40, '#fff', '#222', 12); } },
      { x: 60, y: 210, bad: false, name: '台車で運んでいる', why: '重い物は、なるべく台車などの道具を使う。正しい。', draw: g => { rr(g, 40, 205, 44, 8, 2, '#3a6aa8'); g.fillStyle = '#222'; g.beginPath(); g.arc(46, 218, 5, 0, 7); g.arc(78, 218, 5, 0, 7); g.fill(); box(g, 48, 187, 28, 18); } },
      { x: 270, y: 45, bad: false, name: '腰痛の健康診断の掲示', why: '重量物を扱う業務では、配置前と《6か月以内ごとに1回》、腰痛の健康診断を行う。', draw: g => { rr(g, 250, 22, 40, 44, 3, '#fffbe0', '#a08040'); tag(g, '腰痛健診', 270, 44, '#fff', '#333', 10); } },
    ] },
  { id: 'p5', name: '塗装ライン', need: 'Y1-boss', wall: '#cfd6d2', floor: '#8f9a96',
    intro: '有機溶剤を使う塗装ラインを巡視する。有機溶剤中毒予防規則を思い出そう。',
    deco(g) { rr(g, 20, 120, 260, 30, 4, '#6a7a86', '#333'); person(g, 120, 105, { body: '#2a4a6a', mask: true, cap: '#fff' }); },
    items: [
      { x: 60, y: 195, bad: true, name: '溶剤の缶のふたが開いたまま', why: '有機溶剤の容器は、使わないときはふたをする。空の容器は密閉するか、屋外の決めた場所に置く。', draw: g => can(g, 50, 185, true) },
      { x: 220, y: 40, bad: true, name: '局所排気装置の点検が「2年前」', why: '局所排気装置の定期自主検査は《1年以内ごとに1回》。記録は《3年間》保存。', draw: g => { rr(g, 195, 10, 50, 30, 3, '#9aa', '#555'); g.fillStyle = '#9aa'; g.fillRect(212, 40, 16, 70); tag(g, '点検2年前', 220, 60, '#fff', '#222', 11); } },
      { x: 90, y: 40, bad: true, name: '有機溶剤の区分の表示がない', why: '有機溶剤の区分は、色で掲示する（第1種＝赤、第2種＝黄、第3種＝青）。', draw: g => { rr(g, 65, 22, 50, 36, 3, '#fff', '#555'); tag(g, '掲示', 90, 33, '#fff', '#222', 10); tag(g, '（なし）', 90, 49, '#fff', '#222', 10); } },
      { x: 250, y: 190, bad: true, name: '作業場でお弁当を食べている', why: '有害な物を扱う作業場では飲食しない。休憩は作業場の外で。', draw: g => { person(g, 250, 190, { body: '#6a4a8a' }); rr(g, 260, 188, 16, 10, 2, '#f5d36a', '#a80'); } },
      { x: 120, y: 105, bad: false, name: '保護具（マスク）をつけて作業', why: '有害物から身を守る呼吸用保護具を使うのは正しい。', draw: () => { } },
    ] },
  { id: 'p6', name: '研磨とタンクの現場', need: 'Y3-boss', wall: '#c9c4bc', floor: '#8a8580',
    intro: '研磨・粉体ラインと、タンクの点検現場を巡視する。粉じん・騒音・酸欠を思い出そう。',
    deco(g) { rr(g, 20, 110, 90, 40, 4, '#7a6a5a', '#333'); g.fillStyle = 'rgba(200,190,170,.5)'; for (let i = 0; i < 8; i++) { g.beginPath(); g.arc(30 + i * 10, 100 - (i % 3) * 6, 6, 0, 7); g.fill(); } },
    items: [
      { x: 60, y: 175, bad: true, name: '「95dB」の場所で耳栓なし', why: '強い騒音の職場では、耳栓などの聴覚保護具を使い、騒音のレベルを測って管理する。', draw: g => { person(g, 60, 175, { body: '#4a5a3a' }); tag(g, '95dB', 95, 165, '#fff', '#222', 12); } },
      { x: 150, y: 120, bad: true, name: '粉じんの中で休憩している', why: '休憩の設備は、粉じん作業の場所の《外》に設ける。', draw: g => { rr(g, 132, 130, 36, 8, 2, '#8a6a44'); person(g, 150, 120, { body: '#7a7a7a' }); } },
      { x: 245, y: 175, bad: true, name: '酸素を測らずにタンクへ入る', why: '酸素欠乏は酸素《18％未満》。タンクに入る前に、酸素濃度を測る。', draw: g => { g.beginPath(); g.ellipse(245, 160, 35, 45, 0, 0, 7); g.fillStyle = '#5a6a7a'; g.fill(); g.strokeStyle = '#333'; g.stroke(); g.beginPath(); g.ellipse(245, 122, 14, 5, 0, 0, 7); g.fillStyle = '#111'; g.fill(); person(g, 245, 112, { body: '#c06030' }); } },
      { x: 60, y: 40, bad: false, name: '防じんマスクの掲示', why: '粉じん作業で防じんマスクを使うよう示すのは正しい。', draw: g => { rr(g, 30, 20, 60, 40, 4, '#e8f5e8', '#4a8'); tag(g, 'マスク着用', 60, 40, '#fff', '#222', 10); } },
      { x: 170, y: 40, bad: false, name: '「騒音職場」の標識', why: '強い騒音の屋内作業場では、そのことを標識で示す。正しい。', draw: g => { rr(g, 140, 22, 60, 36, 4, '#fff3c0', '#a80'); tag(g, '騒音注意', 170, 40, '#fff', '#222', 11); } },
    ] },
];

export function drawPatrol(g, sc, s) {
  g.save(); g.scale(s, s); room(g, sc.floor, sc.wall); sc.deco(g); sc.items.forEach(it => it.draw(g)); g.restore();
}
export const PW = W, PH = H;
