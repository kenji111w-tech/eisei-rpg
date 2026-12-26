# 試作の通しテスト：はじめから→オープニング→医務室（チュートリアル戦）→草原→ミャクの町→仲間→現場1つ
# 使い方：引数なし＝はじめから S3 のボスまで。町を並べる（例 S2 S3 … Z3）と、その前の町を済ませた形にして、並べた町を順にボスまで通す
import asyncio, sys
from playwright.async_api import async_playwright
ACC = float(__import__('os').environ.get('ACC', '1'))   # 正解を選ぶ割合（0〜1）。付けなければ 1＝いつも正解。0.5 ならまちがいの多い遊び方
PORT = int(__import__('os').environ.get('PORT', 8766))
STEP = """(acc) => { const g=window.__game, ui=document.getElementById('ui');
  const res = ui.querySelector('.quiz.result'); if (res) { res.querySelector('.item').click(); return 'next'; }
  const qz = ui.querySelector('.quiz'); if (qz) { const txt = qz.querySelector('.qtext').textContent; const cts = [...qz.querySelectorAll('.choice .ct')].map(b => b.textContent);
    const q = g.questions.find(x => x.question === txt && cts.every(c => x.choices.includes(c))); const btns=[...qz.querySelectorAll('.choice')];
    let t = btns[0]; if (q) t = btns.find(b => b.querySelector('.ct').textContent === q.choices[q.answer]) || t; if (q && Math.random() >= acc) { const w = btns.filter(b => b !== t); if (w.length) t = w[Math.floor(Math.random() * w.length)]; } if (!q) window.__noq=(window.__noq||[]).concat([txt.slice(0,30)]);
    t.click(); qz.querySelector('.ok').click(); return 'answer'; }
  const m=ui.querySelector('.msg'); if (m) { m.click(); return 'msg'; }
  const mm=ui.querySelector('.menu'); if (mm) { const inp=mm.querySelector('.inp'); const it=[...mm.querySelectorAll('.item')]; if (inp) { it.find(b=>b.textContent.startsWith('決定')).click(); return 'prompt'; }
    const t=(mm.querySelector('.title')||{}).textContent||''; const by=s=>it.find(b=>b.textContent.startsWith(s))||(s==='もどる'?mm.querySelector('.cancel'):undefined);
    if (t.startsWith('役場')||t.startsWith('役所')||t.startsWith('総務部')||t.startsWith('保健センター')) { (mm.querySelector('.cancel')||by('もどる')).click(); return 'office-x'; }
    if (t.includes('のこうどう') && by('とくぎ') && Math.random() < .35) { by('とくぎ').click(); return 'skill'; }
    if (t === 'とくぎ') { const k = [by('見立て'), ...it].find(b => b && !b.disabled && !b.classList.contains('off')) || mm.querySelector('.cancel'); k.click(); return 'skill2'; }
    const c = by('はじめから')||by('説明を聞く')||by('たたかう')||by('事件の現場に入る')||by('現場へ向かう')||by('作戦会議をする')||it.find(b=>!b.classList.contains('off')&&!b.classList.contains('cancel'));
    if (c) { c.click(); return 'menu:'+t.slice(0,10); } }
  return 'idle'; }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
        cx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True, service_workers='block')
        await cx.add_init_script("window.setTimeout = ((st) => (f, ms, ...a) => st(f, Math.min(ms||0, 5), ...a))(window.setTimeout);")
        pg = await cx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append('PAGEERR ' + str(e)))
        pg.on('console', lambda m: errs.append(m.type + ': ' + m.text) if m.type == 'error' and '404' not in m.text else None)
        await pg.goto(f'http://localhost:{PORT}/index.html'); await pg.wait_for_function('window.__game && window.__game.questions && window.__game.questions.length > 0', timeout=30000); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/tmp/e_title.png')
        cnt = {}
        async def run(n, until=None):
            for i in range(n):
                r = await pg.evaluate(STEP, ACC); cnt[r] = cnt.get(r, 0) + 1
                if until and await pg.evaluate(until): return True
                await pg.wait_for_timeout(15)
            return False
        await run(30, "!!(window.__game.state) && !document.querySelector('#ui .msg') && !document.querySelector('#ui .menu')")
        print('opening done', await pg.evaluate("[window.__game.field.mapId, window.__game.state.flags]"))
        # 医務室へ
        await pg.evaluate("() => { const g=window.__game; g.field.busy=true; g.onEvent(g.world.maps.company.events[0]).then(()=>{g.field.busy=false; window.__d1=true;}); }")
        await run(300, "window.__d1===true")
        print('tutorial', await pg.evaluate("JSON.stringify([window.__game.state.flags, window.__game.state.items])"))
        await pg.screenshot(path='/tmp/e_after_tut.png')
        ONLY = sys.argv[1:]
        if ONLY:
            ORDER = ['S1', 'S2', 'S3', 'S4', 'K1', 'K2', 'K3', 'K4', 'E1', 'E2', 'E3', 'E4', 'Y1', 'Y2', 'Y3', 'Y4', 'Z1', 'Z2', 'Z3']
            pre = ORDER.index(ONLY[0]); towns = ORDER[:pre]
            await pg.evaluate("(ts) => { const g=window.__game, s=g.state; ts.forEach(t=>['1','2','3','4','boss'].forEach(k=>s.cleared[t+'-'+k]=true)); s.flags.join_seiri=true; s.flags.hoan=true; s.members.seiri=JSON.parse(JSON.stringify(g.world.base.seiri)); s.party= ts.length>=17 ? ['hero','houki'] : ts.length>=13 ? ['hero','sokutei'] : ts.length>=9 ? ['hero','kanki'] : ts.length>=8 ? ['hero'] : ts.length>=5 ? ['hero','houki'] : ts.length>=4 ? ['hero'] : ['hero','seiri']; if (ts.length>=13) { s.flags.join_sokutei=true; s.members.sokutei=JSON.parse(JSON.stringify(g.world.base.sokutei)); } if (ts.length>=17) { s.flags.join_houki2=true; } if (ts.length>=9) { s.flags.join_kanki=true; s.members.kanki=JSON.parse(JSON.stringify(g.world.base.kanki)); } if (ts.length>=5) { s.flags.join_houki=true; s.members.houki=JSON.parse(JSON.stringify(g.world.base.houki)); } s.skills=['mitate','kakuho']; Object.assign(s.members.hero,{lv:12,mhp:80,hp:80,mmp:30,mp:30,atk:20,def:12}); Object.assign(s.members.seiri,{lv:12,mhp:70,hp:70,mmp:30,mp:30,atk:18,def:12}); }", towns)
            FLD = {'S2': 'yume2', 'S3': 'yume3', 'S4': 'yume4', 'K1': 'yume5', 'K2': 'yume6', 'K3': 'yume7', 'K4': 'yume8', 'E1': 'yume9', 'E2': 'yume10', 'E3': 'yume11', 'E4': 'yume12', 'Y1': 'yume13', 'Y2': 'yume14', 'Y3': 'yume15', 'Y4': 'yume16', 'Z1': 'yume17', 'Z2': 'yume18', 'Z3': 'yume19'}
            for T, fld in [(t, FLD[t]) for t in ONLY]:
                for to in ['t' + T]:
                    await pg.evaluate("""(to) => { const g=window.__game; window.__dd=false; g.field.busy=true; const f=(g.world.floors||[]).find(f=>f.map===to), e=(g.world.maps.site.events||[]).find(e=>e.to===to), p=f||{x:e.tx,y:e.ty}; g.onEvent({type:'exit',to,tx:p.x,ty:p.y}).then(()=>{window.__dd=true; g.field.busy=false;}); }""", to)
                    await run(80, "window.__dd===true")
                await pg.screenshot(path=f'/tmp/e_town_{T}.png')
                await pg.evaluate("() => { const g=window.__game; window.__dd=false; g.field.busy=true; g.onEvent({type:'building',id:'office',x:8,y:3,label:'役所'}).then(()=>{window.__dd=true; g.field.busy=false;}); }")
                await run(80, "window.__dd===true"); print('party', await pg.evaluate("JSON.stringify(window.__game.state.party)"))
                for k in ['1', '2', '3', '4']:
                    sid = T + '-' + k
                    await pg.evaluate("(sid) => { const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.stage(sid).then(()=>{window.__dd=true; g.field.busy=false;}); }", sid)
                    ok = await run(1500, "window.__dd===true"); print(sid, ok)
                    if not ok: await pg.screenshot(path=f'/tmp/e_stuck_{sid}.png'); print('  stuck:', (await pg.evaluate("document.getElementById('ui').innerText.slice(0,200)")).replace('\n',' / '), dict(list(cnt.items())[-6:]))
                for i in range(14):
                    if await pg.evaluate(f"window.__game.meter('{T}').pct") >= 80: break
                    await pg.evaluate(f"() => {{ const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.train('{T}').then(()=>{{window.__dd=true; g.field.busy=false;}}); }}")
                    await run(1500, "window.__dd===true")
                await pg.evaluate(f"() => {{ const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.stage('{T}-boss').then(()=>{{window.__dd=true; g.field.busy=false;}}); }}")
                await run(40); await pg.screenshot(path=f'/tmp/e_boss_{T}.png')
                ok = await run(2500, "window.__dd===true"); print(T, 'boss', ok, await pg.evaluate("JSON.stringify([window.__game.state.map, !!window.__game.state.flags.cleared, !!window.__game.state.flags.endingSeen])"), await pg.evaluate("JSON.stringify(Object.keys(window.__game.state.cleared).length)"), await pg.evaluate("JSON.stringify(window.__game.state.party)"))
                if ACC < 1: await pg.evaluate(f"(() => {{ const s = window.__game.state; if (!s.cleared['{T}-boss']) {{ s.cleared['{T}-boss'] = true; (window.__lost = window.__lost || []).push('{T}'); }} }})()")   # 負けても次の町へ進めるように（負けた町は lost に記録）
            noq = await pg.evaluate('window.__noq||[]'); print('noq', noq); print('\n'.join(errs) or 'no errors')
            notboss = [T for T in ONLY if not await pg.evaluate(f"!!window.__game.state.cleared['{T}-boss']")]
            print('lost', await pg.evaluate('window.__lost||[]'))
            fail = [e for e in errs if e.startswith('PAGEERR')] + (['noq ' + str(noq)] if noq else []) + (['boss not cleared ' + ','.join(notboss)] if notboss and ACC >= 1 else [])   # ACC<1 では負けることがあるので、倒せなかったボスは失敗に数えない
            await b.close()
            if fail: print('errors', fail[:5]); raise SystemExit(1)   # 町を指定したときも、ページのエラー・答えの無い問題・倒せなかったボスで失敗
            return
        # 草原→町
        await pg.evaluate("() => { const g=window.__game; g.field.busy=true; const f=g.world.floors.find(f=>f.map==='tS1'); g.onEvent({type:'exit',to:'tS1',tx:f.x,ty:f.y}).then(()=>{window.__d3=true; g.field.busy=false;}); }")
        await run(50, "window.__d3===true")
        await pg.screenshot(path='/tmp/e_town.png')
        # 保健センター（仲間）
        await pg.evaluate("() => { const g=window.__game; g.field.busy=true; g.onEvent({type:'building',id:'office',x:8,y:3}).then(()=>{window.__d4=true; g.field.busy=false;}); }")
        await run(80, "window.__d4===true")
        print('party', await pg.evaluate("window.__game.state.party"))
        # 現場1
        await pg.evaluate("() => { const g=window.__game; g.field.busy=true; g.stage('S1-1').then(r=>{window.__d5=true; g.field.busy=false;}); }")
        await run(25); await pg.screenshot(path='/tmp/e_battle.png')
        ok = await run(900, "window.__d5===true")
        await pg.screenshot(path='/tmp/e_stage.png')
        print('stage1', ok, await pg.evaluate("JSON.stringify(window.__game.state.cleared)"), await pg.evaluate("window.__game.state.skills"))
        for sid in ['S1-2', 'S1-3', 'S1-4']:
            await pg.evaluate("(sid) => { const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.stage(sid).then(()=>{window.__dd=true; g.field.busy=false;}); }", sid)
            ok = await run(1500, "window.__dd===true"); print(sid, ok, await pg.evaluate("JSON.stringify(window.__game.state.cleared)"))
        for i in range(12):
            m = await pg.evaluate("window.__game.meter('S1').pct")
            if m >= 80: break
            await pg.evaluate("() => { const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.train('S1').then(()=>{window.__dd=true; g.field.busy=false;}); }")
            await run(1500, "window.__dd===true")
        print('meter', await pg.evaluate("JSON.stringify(window.__game.meter('S1'))"))
        await pg.evaluate("() => { const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.stage('S1-boss').then(()=>{window.__dd=true; g.field.busy=false;}); }")
        await run(40); await pg.screenshot(path='/tmp/e_boss.png')
        ok = await run(2500, "window.__dd===true"); print('boss', ok, await pg.evaluate("JSON.stringify([window.__game.state.cleared, window.__game.state.flags])"))
        for T, fld in [('S2', 'yume2'), ('S3', 'yume3')]:
            for to in ['t' + T]:
                await pg.evaluate("""(to) => { const g=window.__game; window.__dd=false; g.field.busy=true; const f=(g.world.floors||[]).find(f=>f.map===to), e=(g.world.maps.site.events||[]).find(e=>e.to===to), p=f||{x:e.tx,y:e.ty}; g.onEvent({type:'exit',to,tx:p.x,ty:p.y}).then(()=>{window.__dd=true; g.field.busy=false;}); }""", to)
                await run(80, "window.__dd===true")
            for k in ['1', '2', '3', '4']:
                sid = T + '-' + k
                await pg.evaluate("(sid) => { const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.stage(sid).then(()=>{window.__dd=true; g.field.busy=false;}); }", sid)
                ok = await run(1500, "window.__dd===true"); print(sid, ok)
            for i in range(14):
                if await pg.evaluate(f"window.__game.meter('{T}').pct") >= 80: break
                await pg.evaluate(f"() => {{ const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.train('{T}').then(()=>{{window.__dd=true; g.field.busy=false;}}); }}")
                await run(1500, "window.__dd===true")
            await pg.evaluate(f"() => {{ const g=window.__game; g.healAll(); window.__dd=false; g.field.busy=true; g.stage('{T}-boss').then(()=>{{window.__dd=true; g.field.busy=false;}}); }}")
            await run(40); await pg.screenshot(path=f'/tmp/e_boss_{T}.png')
            ok = await run(2500, "window.__dd===true"); print(T, 'boss', ok, await pg.evaluate("JSON.stringify([window.__game.state.map, !!window.__game.state.flags.cleared, !!window.__game.state.flags.endingSeen])"), await pg.evaluate("JSON.stringify(window.__game.state.cleared)"))
        print('steps', cnt, await pg.evaluate("document.getElementById('ui').innerText.slice(0,200)"))
        noq = await pg.evaluate('window.__noq||[]'); print('noq', noq)
        print('\n'.join(errs[:10]) or 'no errors')
        fail = [e for e in errs if e.startswith('PAGEERR')] + (['noq ' + str(noq)] if noq else [])
        await b.close()
        if fail: print('errors', fail[:5]); raise SystemExit(1)   # ページのエラー・答えの見つからない問題・倒せなかったボスがあれば失敗
asyncio.run(main())
