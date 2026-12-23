"""Duman testi: uygulamanın ana akışlarını tarayıcıda çalıştırır; sayfa hatası ya da beklenen öğe yoksa başarısız olur.
Kullanım: [AD_TARIH=2026-12-22] python3 tests/smoke.py [ekran_görüntüsü_klasörü]
AD_TARIH verilirse uygulama o günde çalışır (sonuç haftanın gününe bağlı olmamalı)"""
import asyncio, datetime, os, sys
from playwright.async_api import async_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'www')
OUT = sys.argv[1] if len(sys.argv) > 1 else None
BASE = 'http://app.local/'


async def run(width):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': width, 'height': 860})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.route('**/*fonts.g*', lambda r: r.abort())
        if os.environ.get('AD_TARIH'):
            await pg.clock.install(time=datetime.datetime.fromisoformat(os.environ['AD_TARIH'] + 'T10:00:00'))

        async def serve(r):
            name = r.request.url.split(BASE)[1].split('#')[0].split('?')[0] or 'index.html'
            path = os.path.join(ROOT, name)
            if not os.path.isfile(path):
                return await r.fulfill(status=404, body='')
            ct = 'text/html' if name.endswith('.html') else 'application/json' if name.endswith('.json') else None
            await r.fulfill(path=path, content_type=ct)
        await pg.route(BASE + '**', serve)

        async def shot(n):
            if OUT:
                os.makedirs(OUT, exist_ok=True)
                await pg.screenshot(path=os.path.join(OUT, f'{width}-{n}.png'), full_page=True)

        async def go(tab):
            await pg.goto(BASE + 'index.html#' + tab)
            await pg.wait_for_timeout(350)

        await pg.goto(BASE + 'index.html')
        await pg.wait_for_selector('#o-s', timeout=5000)  # ilk açılış formu
        await shot('01-ilk-acilis')
        await pg.fill('#o-ad', 'Test')
        await pg.select_option('#o-c', 'K')
        await pg.fill('#o-y', '1998')
        await pg.fill('#o-b', '165')
        await pg.fill('#o-w0', '62')
        await pg.fill('#o-w1', '58')
        await pg.select_option('#o-t', '1')
        await pg.click('#o-s')
        await pg.wait_for_timeout(300)
        assert await pg.locator('#modal.hidden').count() == 1, 'ilk açılış formu kapanmadı'

        await go('program')
        for dd in ('0', '2', '4'):
            if await pg.locator(f'#p-salon button.on[data-d="{dd}"]').count() == 0: await pg.click(f'#p-salon button[data-d="{dd}"]')
        # tenis oynuyor ama gün seçilmedi: hazır gün gelmez, sorulur
        await pg.click('#p-make'); assert 'Tenis günü seçmedin' in await pg.inner_text('#modal-c'); await pg.click('#m-n')
        for dd in ('1', '5'): await pg.click(f'#p-tenis button[data-d="{dd}"]')
        await pg.click('#p-make')
        await pg.wait_for_timeout(300)
        assert await pg.locator('#p-out .day').count() == 7, 'haftalık program 7 gün değil'
        await shot('02-program')
        await pg.evaluate("document.querySelector('#p-form').open=true")
        for g in ['yag','tenis','kondisyon','guc','kemik','denge']:
            await pg.evaluate("document.querySelector('#p-form').open=true")
            await pg.select_option('#p-goal', g); await pg.select_option('#p-run', '4')
            assert len(await pg.inner_text('#p-gdesc')) > 20, 'hedef açıklaması yok'
            await pg.click('#p-make'); await pg.wait_for_timeout(300)
            if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y'); await pg.wait_for_timeout(300)
            txt = await pg.inner_text('#p-out')
            print(g, 'sert koşu:', txt.count('eşik ya da aralıklı'))
            assert await pg.locator('#p-out .day').count() == 7, g
        await pg.evaluate("document.querySelector('#p-form').open=true")
        await pg.select_option('#p-goal', 'kemik'); await pg.select_option('#p-run', '3'); await pg.select_option('#p-mod', 'Yüzme'); await pg.select_option('#p-pil', '1')
        await pg.click('#p-make'); await pg.wait_for_timeout(300)
        if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y'); await pg.wait_for_timeout(300)
        po = await pg.inner_text('#p-out'); assert 'Yüzme' in po and 'Pilates' in po and 'yetmez' in po, po[:400]
        await pg.select_option('#p-mod', 'Koşu') if await pg.locator('#p-form[open]').count() else None
        await pg.evaluate("document.querySelector('#p-form').open=true"); await pg.select_option('#p-mod', 'Koşu'); await pg.select_option('#p-pil', '0')
        await pg.evaluate("document.querySelector('#p-form').open=true")
        await pg.select_option('#p-goal', 'yag'); await pg.click('#p-extra [data-g="kas"]'); await pg.click('#p-extra [data-g="tenis"]')
        print('dbg', await pg.eval_on_selector('#p-goal','e=>e.value'), await pg.eval_on_selector_all('#p-extra .pri','l=>l.map(x=>x.dataset.g)'))
        await pg.click('#p-make'); await pg.wait_for_timeout(300)
        if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y'); await pg.wait_for_timeout(300)
        hd = await pg.inner_text('#p-top'); print('çoklu:', hd, errs); assert '+' in hd
        await shot('02b-coklu')
        await pg.check('#p-busy'); await pg.wait_for_timeout(200)
        assert await pg.is_checked('#p-busy'); await pg.uncheck('#p-busy'); await pg.wait_for_timeout(150)
        await pg.evaluate("document.querySelector('#p-form').open=true")
        await pg.click('#p-extra [data-g="kas"]'); await pg.click('#p-extra [data-g="tenis"]')
        await pg.select_option('#p-goal', 'saglik'); await pg.select_option('#p-run', '0'); await pg.click('#p-make'); await pg.wait_for_timeout(300)
        if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y'); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelectorAll('#p-out details.day').forEach(d=>d.open=true)")
        await pg.locator('#p-out .exn').first.click()
        await pg.wait_for_timeout(200)
        assert 'Hedef' in await pg.locator('#modal-c').inner_text(), 'hareket bilgisi açılmadı'
        await pg.click('#xi-c')
        await pg.evaluate("document.querySelectorAll('#p-out details.day').forEach(d=>d.open=true)"); await pg.locator('#p-out .ped').first.click()
        await pg.wait_for_timeout(150)
        await pg.click('#pe-p')
        await pg.wait_for_timeout(150)
        alt = pg.locator('#modal-c [data-alt]').first
        if await alt.count():
            await alt.click()
            await pg.wait_for_timeout(200)
        else:
            await pg.click('#pe-c')
        assert await pg.locator('#modal.hidden').count() == 1, 'düzenleme penceresi kapanmadı'

        await go('bugun')
        # planlı salon gününde başlatma plan kartından; ayrı düğme gizli
        await pg.evaluate("localStorage.setItem('ad-gympref','0')")  # ilk seans varsayılanı salon modu; burada liste denenir
        if await pg.locator('#t-plan [data-q="start"]').count():
            await pg.click('#t-plan [data-q="start"]')
        else:
            await pg.click('#b-add'); await pg.click('#b-start')
        await pg.wait_for_timeout(200)
        if await pg.locator('#modal:not(.hidden) [data-ps]').count(): await pg.click('#modal-c [data-ps="0"]'); await pg.wait_for_timeout(200)
        await pg.select_option('#d-add', index=1)
        await pg.wait_for_timeout(150)
        inp = pg.locator('#t-active .ex').last.locator('input')
        await inp.nth(0).fill('40')
        await inp.nth(1).fill('8')
        await pg.locator('#t-active [data-note]').last.click(); await pg.fill('#nt-v', 'koltuk 4'); await pg.click('#nt-s'); await pg.wait_for_timeout(150)
        assert 'koltuk 4' in await pg.inner_text('#t-active'), 'hareket notu görünmüyor'
        await pg.click('#d-gym'); await pg.wait_for_selector('#g-ok')
        if OUT: await pg.screenshot(path=os.path.join(OUT, f'{width}-03c-salon.png'))
        await pg.click('#g-kp'); await pg.click('#g-rp'); await pg.click('[data-rir="1"]'); await pg.click('#g-ok'); await pg.wait_for_timeout(100)
        # dinlenme düğmesine ilk basışta otomatik sayaç bir kez sorulur
        await pg.click('#g-rest'); await pg.wait_for_selector('#ar-n'); await pg.click('#ar-n'); await pg.wait_for_timeout(100)
        assert await pg.evaluate("window.__ad.S().profile.autoRest") == 0
        if await pg.locator('#tm-x').is_visible(): await pg.click('#tm-x')
        # kalan setler tek dokunuşla
        if await pg.locator('#g-all').count():
            await pg.click('#g-all'); await pg.wait_for_timeout(150)
            ex0 = await pg.evaluate("JSON.parse(localStorage.getItem('ad-draft')).ex[0].sets.map(s=>s.kg+'x'+s.r)")
            print('kalan setler:', ex0); assert all(x != 'x' for x in ex0) and len(set(ex0)) == 1, ex0
        await pg.click('#g-x'); await pg.wait_for_timeout(150)
        filled = await pg.evaluate("JSON.parse(localStorage.getItem('ad-draft')).ex.reduce((a,e)=>a+e.sets.filter(s=>s.r).length,0)")
        print('salon modu dolu set:', filled); assert filled >= 2
        await pg.click('#d-save'); await pg.wait_for_timeout(150)
        assert 'hareket boş' in await pg.inner_text('#modal-c'), 'boş hareket onayı sorulmadı'
        await pg.click('#modal-c #m-y')
        await pg.wait_for_timeout(300)
        # rekor ve ağrı takibi yokken seans sonu kartı açılmaz; "Nasıldı?" seansa dokununca
        card = await pg.locator('#modal:not(.hidden) #se-c').count()
        ctx = await pg.evaluate("[!!(window.__ad.S().profile.life||{}).agri, !!window.__ad.S().profile.rehab, (Object.values(window.__ad.S().sessions).find(x=>x.type==='salon')||{}).pr]")
        print('seans sonu kartı:', card, ctx)
        assert await pg.evaluate("localStorage.getItem('ad-gympref')") == '1', 'salon modu tercihi kaydedilmedi'
        if not (ctx[0] or ctx[1] or ctx[2]): assert card == 0, 'rekor/ağrı yokken seans sonu kartı açıldı'
        if card: await pg.click('#se-c'); await pg.wait_for_timeout(100)
        await pg.click('#t-hist [data-sv] >> nth=0'); await pg.wait_for_timeout(150)
        await pg.click('#modal-c [data-fe="k"]'); await pg.wait_for_timeout(150)
        fe = await pg.evaluate("Object.values(window.__ad.S().sessions).filter(x=>x.type==='salon').map(x=>x.feel)")
        assert 'k' in fe, 'seans hissi kaydedilmedi'
        await pg.click('#sv-x'); await pg.wait_for_timeout(100)
        assert await pg.locator('#t-hist .hist').count() >= 1, 'seans kaydedilmedi'
        await pg.evaluate("(()=>{const a=window.__ad,S=a.S();const d=S.program.week.map(w=>w.items.find(i=>i.ex)).find(Boolean);S.program.week.forEach(w=>{if(!w.items.some(i=>i.ex))w.items.push(d)});const e=d.ex[0];S.sessions.s_hist={type:'salon',date:'2026-01-05',t:'10:00',ex:[{name:e.name,grp:e.grp,sets:[{kg:'40',r:'8',rir:''},{kg:'40',r:'8',rir:''}]}]}})()")
        await pg.click('#b-add'); await pg.click('#b-start'); await pg.wait_for_timeout(200)
        if await pg.locator('#modal:not(.hidden) [data-ps]').count(): await pg.click('#modal-c [data-ps="0"]'); await pg.wait_for_timeout(200)
        rows = await pg.evaluate("window.__ad.draft().ex.filter(e=>e.sets.length===0).length")
        assert rows == 0, 'önceki kaydı olan harekette set satırı yok'
        await pg.click('#d-cancel'); await pg.wait_for_timeout(100)
        if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y'); await pg.wait_for_timeout(100)
        await pg.click('#b-add'); await pg.click('#b-akt'); await pg.select_option('#a-k','Yüzme'); await pg.fill('#a-dk','40'); await pg.fill('#a-m','1500'); await pg.click('#a-s'); await pg.wait_for_timeout(200)
        ht = await pg.inner_text('#t-hist'); assert 'Yüzme' in ht, (ht, errs, await pg.inner_text('#banner'))
        st = await pg.inner_text('#t-stats'); assert 'Diğer' in st, st
        await pg.click('#b-add'); await pg.click('#b-tenis'); await pg.fill('#q-dk', ''); await pg.click('#q-s'); await pg.wait_for_timeout(150)  # planlı günde süre dolu gelir
        assert await pg.locator('#modal-c .merr').count() == 1, 'boş tenis formu kaydedildi'
        await pg.select_option('#q-k', 'Maç'); await pg.fill('#q-dk', '60'); await pg.click('#q-s'); await pg.wait_for_timeout(200)
        assert await pg.locator('#modal.hidden').count() == 1
        await go('profil'); tn = await pg.inner_text('#tn-card'); assert '0–0' in tn, 'skorsuz maç sonuç sayıldı: ' + tn
        await go('bugun')
        await shot('03-bugun')

        assert await pg.evaluate("(()=>{const a=window.__ad;return !!a.weekReview(a.addDays(a.ymd(a.weekStart()),-7)).ch.t})()"), 'haftalık değerlendirme hesaplanmadı'
        nm = await pg.evaluate("(()=>{for(const k of Object.keys(localStorage)){try{const S=JSON.parse(localStorage[k]);for(const v of Object.values(S.sessions||{}))if(v.type==='salon'&&v.ex&&v.ex[0])return v.ex[0].name}catch(e){}}return ''})()")
        pr = await pg.evaluate("(n=>{const a=window.__ad;return a.findPRs({date:'2099-01-01',ex:[{name:n,sets:[{kg:'300',r:'5',rir:'1'}]}]}).length})", nm)
        pb = await pg.evaluate("(n=>window.__ad.progressBox(n).length)", nm)
        print('hareket:',nm)
        print('rekor:',pr,'gelişim kutusu:',pb)
        await pg.evaluate("(()=>window.__ad.warmup({name:'Back Squat',sets:[{kg:'100',r:'',rir:''}]}))()")
        await pg.wait_for_selector('#wu-c'); wt = await pg.inner_text('.sets >> nth=-1'); print('ısınma:', wt.replace(chr(10),' ')); await pg.click('#wu-c')
        await go('takvim')
        btn = pg.locator('#h-today .slot').first
        if await btn.count():
            await btn.click()
            await pg.wait_for_timeout(200)
        assert await pg.locator('#h-cal .c').count() >= 28, 'takvim çizilmedi'
        before = await pg.inner_text('#h-today')
        await pg.reload(); await pg.wait_for_timeout(500)
        assert await pg.inner_text('#h-today') == before, 'takvim yenilemede eski görünüyor'
        past = pg.locator('#h-cal .c:not(.out)').first
        pd = await past.get_attribute('data-day')
        if pd < await pg.evaluate("window.__ad.ymd(new Date())"):
            await past.click(); await pg.wait_for_timeout(150)
            ek = pg.locator('#modal-c [data-auto="tarti"]')
            if await ek.count():
                await ek.click(); await pg.fill('#pw-k', '61,5'); await pg.click('#pw-s'); await pg.wait_for_timeout(200)
                assert await pg.evaluate("(d=>(window.__ad.S().weights.list||[]).some(x=>x.d===d))", pd), 'geçmiş gün kilosu kaydedilmedi'
            await pg.click('#hd-s'); await pg.wait_for_timeout(100)
        await shot('04-takvim')

        await go('ayarlar')
        await shot('05b-ayarlar')
        await pg.check('#st-lf'); await pg.wait_for_timeout(150); await pg.check('#st-wk'); await pg.wait_for_timeout(150); await pg.fill('#st-wpt','1, 2, 3'); await pg.press('#st-wpt','Tab'); await pg.wait_for_timeout(100); await pg.fill('#st-wg','140'); await pg.press('#st-wg','Tab'); await pg.wait_for_timeout(150)
        await go('bugun')
        await pg.fill('#lf-t', 'Üç rapor bitir'); await pg.click('#lf-s'); await pg.wait_for_timeout(150)
        await pg.check('#lf-ok'); await pg.click('[data-wp="2"]'); await pg.click('[data-wp="3"]'); await pg.wait_for_timeout(150)
        lt = await pg.inner_text('#t-life'); assert '5/140' in lt and 'Üç rapor' in lt, lt
        # puansız iş sayacında +1/+2/+3 ve "Geri al" son eklemeyi bütün geri alır
        await pg.evaluate("(()=>{const a=window.__ad,S=a.S();S.profile.life={...S.profile.life,work:{...S.profile.life.work,pts:[]}};a.renderAll()})()"); await pg.wait_for_timeout(100)
        await pg.click('#t-life [data-wn="3"]'); await pg.wait_for_timeout(150)
        if OUT: await pg.locator('#t-life').screenshot(path=os.path.join(OUT, f'{width}-03d-is.png'))
        assert await pg.evaluate("(window.__ad.S().hlog[window.__ad.ymd(new Date())]._w||[]).length") == 5
        await pg.click('#lf-un'); await pg.wait_for_timeout(150)
        assert await pg.evaluate("(window.__ad.S().hlog[window.__ad.ymd(new Date())]._w||[]).length") == 2
        await go('ayarlar'); await pg.check('#st-ag'); await pg.wait_for_timeout(150)
        await pg.uncheck('#st-ev'); await pg.wait_for_timeout(150); assert await pg.evaluate("document.body.classList.contains('noev')"); await pg.check('#st-ev'); await pg.wait_for_timeout(150)
        await pg.click('#st-rp'); await pg.fill('#rp-t', '{"x":1}'); await pg.click('#rp-s'); await pg.wait_for_timeout(150); assert 'yedeği değil' in await pg.inner_text('#modal-c'); await pg.click('#rp-x')
        await pg.fill('#st-kd', '2026-01-01'); await pg.press('#st-kd', 'Tab'); await pg.wait_for_timeout(150)
        await go('bugun')
        assert 'Kordaj' in await pg.inner_text('#t-life'), 'kordaj hatırlatması yok'
        await pg.click('#kd-later'); await pg.wait_for_timeout(100)
        assert 'Kordaj' not in await pg.inner_text('#t-life')
        await pg.click('#b-add'); await pg.click('#b-tenis'); await pg.fill('#q-dk', '90'); await pg.click('#q-s'); await pg.wait_for_selector('#se-b')
        await pg.click('[data-ag="5"]'); await pg.wait_for_timeout(150)
        ag = await pg.evaluate("(window.__ad.S().daily.list||[]).flatMap(x=>x.agri||[]).filter(a=>a.tur==='tenis').length")
        assert ag == 1, 'seans sonu ağrısı sabah kaydına eklenmedi'
        await pg.click('#se-c'); await pg.wait_for_timeout(100)
        await shot('03b-hayat')
        await go('profil')
        await pg.click('text=Test sonucu ekle')
        await pg.fill('#x-grip', '30')
        await pg.fill('#x-jump', '33')
        await pg.fill('#x-push', '20')
        await pg.fill('#x-vo2', '40')
        await pg.fill('#x-fat', '24')
        await pg.click('#x-save')
        await pg.wait_for_timeout(400)
        txt = await pg.locator('#r-axes').inner_text()
        assert 'veri yok' not in txt, 'beşgen puanları hesaplanmadı'
        await shot('05-profil')

        # rehab: "dizim ağrıyor" akışı
        await go('program'); await pg.click('#rh-start'); await pg.wait_for_timeout(100)
        await pg.click('#modal-c button:has-text("Patellar")'); await pg.click('#rf-no'); await pg.click('[data-re="0"]'); await pg.wait_for_timeout(250)
        rt = await pg.inner_text('#p-rehab'); assert 'Ağrı kuralı' in rt and 'evre 1/' in rt, rt
        if OUT: await pg.screenshot(path=os.path.join(OUT, f'{width}-07-rehab.png'), full_page=False)
        n = await pg.evaluate("(()=>{const a=window.__ad,S=a.S();const d=S.program.week.find(x=>x.items.some(i=>i.ex));return a.withRehab(d).items.find(i=>i.ex).ex.filter(e=>e.rehab).length})()")
        assert n >= 2, f'rehab hareketleri salon gününe eklenmedi: {n}'
        await pg.click('#rh-next'); await pg.wait_for_timeout(150); assert 'evre 2/' in await pg.inner_text('#p-rehab')
        await pg.click('#rh-rep2'); await pg.wait_for_timeout(100); rp = await pg.input_value('#pr-t'); assert 'Patellar' in rp and 'evre 2/' in rp and 'tanı değildir' in rp, rp; await pg.click('#pr-x')
        # her rehab hareketinin teknik kartı var; izometrik doz 1 set, tekrar alanı kaynaktan
        miss = await pg.evaluate("""async()=>{const d=await (await fetch('data.json')).json();const n=new Set(d.ekE.map(c=>c.ad));const m=[];d.rehab.forEach(r=>r.evreler.forEach(e=>e.egz.forEach(x=>{if(!n.has(x.kart))m.push(x.kart)})));return m}""")
        assert not miss, f'kartı olmayan rehab hareketi: {miss}'
        om = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const keep=S.profile.rehab;S.profile.rehab={b:'Omuz',e:0,d:'2026-01-01'};const d=S.program.week.find(x=>x.items.some(i=>i.ex));const r=a.withRehab(d).items.find(i=>i.ex).ex.filter(e=>e.rehab).map(e=>[e.name,e.sets,e.range]);S.profile.rehab=keep;return r}""")
        print('omuz evre 1:', om)
        assert ['Isometric external rotation', 1, '10'] in om and ['Scapular retraction (squeeze)', 1, '10–15'] in om, om
        await pg.click('#rh-end'); await pg.click('#m-y'); await pg.wait_for_timeout(150); assert await pg.locator('#rh-start').count() == 1
        # ara / hastalık: ara açıkken spor alışkanlığı beklenmez; 20 gün aradan sonra yük artmaz, 1 set az
        await go('bugun'); await pg.click('#b-pz'); await pg.click('#pz-h'); await pg.wait_for_timeout(150)
        assert 'boyun altı' in await pg.inner_text('#modal-c'); await pg.click('#m-ok')
        tp = await pg.inner_text('#t-plan'); assert 'Ara · 1. gün' in tp, tp
        due = await pg.evaluate("()=>{const a=window.__ad;const h=a.habits().find(x=>x.auto==='spor'||x.auto==='salon');return h?a.due(h,a.ymd(new Date())):false}")
        assert not due, 'ara açıkken spor alışkanlığı beklendi'
        await pg.click('#pz-end'); await pg.wait_for_timeout(150); assert 'Ara ·' not in await pg.inner_text('#t-plan')
        rm = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const keep=S.sessions;const d=a.addDays(a.ymd(new Date()),-20);S.sessions={s_old:{type:'salon',date:d,t:'10:00',ex:[{name:'Squat (back, front, goblet, Smith)',grp:'Uyluk ön',sets:[{kg:'100',r:'10',rir:''},{kg:'100',r:'10',rir:''},{kg:'100',r:'10',rir:''}]}]}};const r=a.retMode();const g=a.suggestSets({name:'Squat (back, front, goblet, Smith)',grp:'Uyluk ön',range:'6–10',sets:3});S.sessions=keep;return [r,g.up,g.why,g.sets.length,g.sets[0].kg]}""")
        print('dönüş:', rm); assert rm[0]['gap'] == 20 and rm[0]['len'] == 7 and rm[1] is False and rm[2] == 'ara' and rm[3] == 2 and rm[4] == '100', rm
        # ekipmansız seans ve blok sonu hedef değiştirme
        hm = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const old=S.program;S.program=a.makeProgram('kas',[0,2,4],[],0,'a',['guc'],{});const fa=S.program.week[0].items;S.program.week.forEach(d=>d.items=fa);a.homeSession();const d=a.draft();const r=d?d.ex.map(e=>e.name):[];S.program=old;return r}""")
        print('evde:', hm); assert len(hm) >= 3 and not any(n.startswith(('Squat (', 'Leg press', 'Bench', 'Lat pulldown', 'Seated', 'Lying', 'Romanian')) for n in hm), hm
        await pg.evaluate("(()=>{const a=window.__ad,S=a.S();S.program={...S.program,goal:'kas',extra:['guc'],blockStart:'2026-01-01',blockLen:6};a.renderAll()})()")
        await go('bugun'); await pg.click('[data-swap="guc"]'); await pg.click('#m-y'); await pg.wait_for_timeout(200)
        g = await pg.evaluate("[window.__ad.S().program.goal, window.__ad.S().program.extra]")
        assert g[0] == 'guc' and 'kas' in g[1], g
        # Hayat: bakım ekle, 5 gün kala Bugün'de çıkar, Yapıldı sıradaki tarihi ileri alır
        await go('hayat'); await pg.click('#bk-add'); await pg.click('[data-bp="0"]')
        await pg.evaluate("document.querySelector('#bk-son').value=window.__ad.addMon(window.__ad.addDays(window.__ad.ymd(new Date()),5),-24)")
        await pg.click('#bk-s'); await pg.wait_for_timeout(200)
        ht = await pg.inner_text('#hy-out'); assert 'Araç muayenesi' in ht and '5 gün kaldı' in ht, ht
        await shot('08-hayat')
        await go('bugun'); assert 'Araç muayenesi' in await pg.inner_text('#t-life'), 'bakım Bugün\'de yok'
        await go('hayat'); await pg.click('[data-bd]'); await pg.click('#m-y'); await pg.wait_for_timeout(200)
        assert 'gün kaldı' not in await pg.inner_text('#hy-out')
        # hedefler: sayıyla +1, kayıtlardan otomatik, ay başı değerlendirmesi
        await go('hayat'); await pg.click('#hd-add'); await pg.fill('#hd-ad', '24 kitap oku'); await pg.fill('#hd-n', '24'); await pg.fill('#hd-b', 'kitap'); await pg.click('#hd-s'); await pg.wait_for_timeout(200)
        await pg.click('[data-hp]'); await pg.wait_for_timeout(150); await pg.click('[data-hp]'); await pg.wait_for_timeout(150)
        ht = await pg.inner_text('#hy-out'); assert '2/24 kitap' in ht, ht
        await pg.click('#hd-add'); await pg.fill('#hd-ad', 'Yılda 100 salon'); await pg.select_option('#hd-t', 'oto'); await pg.select_option('#hd-src', 'salon'); await pg.fill('#hd-n2', '100'); await pg.click('#hd-s'); await pg.wait_for_timeout(200)
        ht = await pg.inner_text('#hy-out'); assert '/100' in ht and 'kayıtlardan: Salon seansı' in ht, ht
        await shot('08b-hedef')
        hm = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const L=S.profile.life;const keep=L.hedef;const t=a.ymd(new Date());const pm=a.addDays(t.slice(0,7)+'-01',-1);L.hedef=[{id:'x',ad:'X',alan:'İş',tur:'sayi',hedef:12,bas:a.addDays(pm,-60),bitis:a.addDays(pm,300),kayit:[{d:pm,v:1},{d:a.addDays(pm,-40),v:1}]}];const r=+t.slice(8)<=7?a.hdMonth():'skip';L.hedef=keep;return r==='skip'?'skip':[r.rows[0].d,r.rows[0].b]}""")
        assert hm == 'skip' or hm == [1, 2], hm
        # .ics, bildirimden işaretleme, makine dolu
        ics = await pg.evaluate("window.__ad.icsText()")
        assert ics.startswith('BEGIN:VCALENDAR') and 'RRULE:FREQ=WEEKLY' in ics and all(len(l.encode()) <= 75 for l in ics.split('\r\n')), ics[:300]
        left = await pg.evaluate("""async()=>{const a=window.__ad;await a.notifAct('all');const d=a.ymd(new Date());const y=(a.S().hlog[d]||{}).uyku;/* yatma saati gelmeden yapıldı sayılmaz */return !(y&&y.length)&&a.habits().filter(h=>h.id!=='uyku'&&!h.auto&&!h.weekly&&a.due(h,d)).every(h=>(a.S().hlog[d]||{})[h.id]&&a.S().hlog[d][h.id].length===h.slots.length)}""")
        assert left, 'bildirimden Hepsini yaptım işaretlemedi'
        await go('bugun')
        if not await pg.evaluate("!!window.__ad.draft()"):
            if await pg.locator('#t-plan [data-q="start"]').count():
                await pg.click('#t-plan [data-q="start"]')
            else:
                await pg.click('#b-add'); await pg.click('#b-start')
        await pg.wait_for_timeout(200)
        n0 = await pg.evaluate("window.__ad.draft().ex[0].name")
        await pg.click('#t-active [data-swp="0"]'); await pg.click('#modal-c [data-sw="0"]'); await pg.wait_for_timeout(150)
        n1 = await pg.evaluate("[window.__ad.draft().ex[0].name, window.__ad.draft().ex[0].swapFrom]")
        assert n1[0] != n0 and n1[1] == n0, (n0, n1)
        assert 'yerine' in await pg.inner_text('#t-active')
        await pg.click('#d-cancel'); await pg.wait_for_timeout(100)
        if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y')
        # otel salonu: makine/kablo hareketi kalmaz
        tv = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const old=S.program;const dr=a.draft();S.program=a.makeProgram('kas',[0,1,2,3,4,5,6],[],0,'a',[],{});const keep=localStorage.getItem('ad-draft');a.travelSession();const d=a.draft();const r=d?d.ex.map(e=>e.name):[];S.program=old;return r}""")
        print('otel:', tv); assert len(tv) >= 4 and not any(n.startswith(('Machine', 'Lat pulldown', 'Seated', 'Lying', 'Leg press', 'Leg extension', 'Triceps pushdown', 'Hip adduction')) for n in tv), tv
        # hayat modülleri: Ayarlar'dan aç, her birini bir kez kullan
        await go('ayarlar')
        for k in ['ogr', 'kisi', 'gunluk', 'saglik', 'odak', 'yemek']:
            await pg.check(f'#set-out [data-mod="{k}"]'); await pg.wait_for_timeout(80)
        await go('hayat')
        await pg.click('#og-add'); await pg.select_option('#og-t', 'kitap'); await pg.fill('#og-a', 'Okuma'); await pg.fill('#og-b', 'Suç ve Ceza'); await pg.click('#og-s'); await pg.wait_for_timeout(150)
        await pg.click('[data-og]'); await pg.fill('#og-n', '30'); await pg.click('#og-s'); await pg.wait_for_timeout(150)
        assert 'bu hafta 30 sayfa' in await pg.inner_text('#hy-out')
        tm = await pg.evaluate("(()=>{const a=window.__ad;const d=a.addDays(a.ymd(new Date()),1);return d})()")
        await pg.click('#ks-add'); await pg.fill('#ks-a', 'Annem'); await pg.fill('#ks-d', '1960' + tm[4:]); await pg.fill('#ks-r', '7'); await pg.click('#ks-s'); await pg.wait_for_timeout(150)
        ht = await pg.inner_text('#hy-out'); assert 'doğum günü yarın' in ht and 'Annem' in ht, ht
        await pg.fill('#gn-t', 'Uzun bir gündü'); await pg.press('#gn-t', 'Tab'); await pg.wait_for_timeout(150)
        await pg.click('[data-sga="randevu"]'); await pg.fill('#sg-d', tm); await pg.fill('#sg-a', 'Diş hekimi'); await pg.click('#sg-s'); await pg.wait_for_timeout(150)
        await pg.click('[data-sga="tahlil"]'); await pg.fill('#sg-a', 'D vitamini'); await pg.fill('#sg-v', '18'); await pg.fill('#sg-b', 'ng/mL'); await pg.fill('#sg-d', '2026-06-01'); await pg.click('#sg-s'); await pg.wait_for_timeout(150)
        await pg.click('[data-sgt="D vitamini"]'); await pg.fill('#sg-v', '32'); await pg.click('#sg-s'); await pg.wait_for_timeout(150)
        ht = await pg.inner_text('#hy-out'); assert 'D vitamini 32 ng/mL' in ht and 'önceki 18' in ht, ht
        await pg.click('#sg-rep'); rp = await pg.input_value('#pr-t'); assert 'D vitamini' in rp; await pg.click('#pr-x')
        await pg.click('#ym-add'); await pg.fill('#ym-a', 'Tavuk pilav'); await pg.fill('#ym-m', 'tavuk göğsü, pirinç'); await pg.click('#ym-s'); await pg.wait_for_timeout(150)
        await pg.click('[data-yd="2"]'); await pg.check('[data-yo]'); await pg.click('#m-y'); await pg.wait_for_timeout(150)
        await pg.click('#ya-w'); await pg.wait_for_timeout(200)
        ht = await pg.inner_text('#hy-out'); assert 'pirinç' in ht and 'Tavuk pilav' in ht, ht
        await pg.click('[data-od="25"]'); await pg.wait_for_timeout(100)
        await shot('08c-moduller')
        await pg.evaluate("localStorage.setItem('ad-focus',JSON.stringify({end:Date.now()-1000,len:25}))"); await pg.wait_for_timeout(1300)
        assert 'Odak bitti' in await pg.inner_text('#modal-c'); await pg.click('#modal-c [data-fw]'); await pg.wait_for_timeout(150)
        await go('bugun'); lt = await pg.inner_text('#t-life'); assert 'Randevu yarın' in lt and 'Annem' in lt, lt
        # kaydedilmiş seansı aç, düzenle; geçmiş güne salon
        await pg.locator('#t-hist [data-sv]', has_text='egzersiz').first.click();  # salon seansı; ilk satır deneme dakika değiştirirse başka seans olur
        await pg.wait_for_timeout(100)
        if await pg.locator('#sv-e').count():
            await pg.click('#sv-e'); await pg.wait_for_timeout(200)
            if await pg.locator('#modal:not(.hidden) #m-k').count(): await pg.click('#m-y'); await pg.wait_for_timeout(200)
            assert 'düzenliyorsun' in await pg.inner_text('#t-active')
            await pg.click('#d-cancel'); await pg.wait_for_timeout(100)
            if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y')
        else:
            await pg.click('#sv-x')
        await pg.evaluate("window.__ad.pastSalon(window.__ad.addDays(window.__ad.ymd(new Date()),-3))"); await pg.wait_for_timeout(200)
        if await pg.locator('#modal:not(.hidden) #m-k').count(): await pg.click('#m-y'); await pg.wait_for_timeout(200)
        assert 'tarihine kaydedilecek' in await pg.inner_text('#t-active')
        await pg.click('#d-cancel'); await pg.wait_for_timeout(100)
        if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y')
        # aynı gün tenis + salon: ağır bacak tenis günü değil, iki iş de planda
        tg = await pg.evaluate("""()=>{const a=window.__ad;const P=a.makeProgram('kas',[0,2,4],[0,2,5],0,'a',[],{});const hv=P.week.map((d,i)=>d.items.some(x=>x.heavy)?i:-1).filter(i=>i>=0);return [hv,P.week[0].items.map(x=>x.kind),P.warn.filter(w=>w.includes('24 saat')).length]}""")
        print('tenis+salon:', tg); assert all(d not in (0, 2, 5) for d in tg[0]) and 'salon' in tg[1] and 'tenis' in tg[1], tg
        # başka günün seansını seç: hareketler programdaki gibi gelir
        await go('bugun')
        if await pg.evaluate("!!window.__ad.draft()"):
            await pg.click('#d-cancel'); await pg.wait_for_timeout(100)
            if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y')
        await pg.evaluate("window.__ad.pickSession()"); await pg.wait_for_timeout(100)
        lbl = await pg.inner_text('#modal-c [data-ps="0"] b'); await pg.click('#modal-c [data-ps="0"]'); await pg.wait_for_timeout(200)
        dr = await pg.evaluate("[window.__ad.draft().title, window.__ad.draft().ex.length]")
        assert dr[0] == lbl and dr[1] >= 4, (lbl, dr)
        await pg.click('#d-cancel'); await pg.wait_for_timeout(100)
        if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y')
        # boş açık seans planı engellemez: Salon modu bugünkü planla açılır
        has_plan = await pg.evaluate("(()=>{const a=window.__ad,S=a.S();const d=S.program.week[(new Date().getDay()+6)%7];return d.items.some(i=>i.ex)})()")
        if has_plan:
            await pg.evaluate("localStorage.setItem('ad-draft',JSON.stringify({type:'salon',date:window.__ad.ymd(new Date()),title:'Salon',ex:[]}))"); await pg.goto(BASE + 'index.html#bugun'); await pg.reload(); await pg.wait_for_timeout(600)
            assert not await pg.locator('#t-plan [data-q="cont"]').count(), 'boş taslak Açık seansa devam et gösteriyor'
            await pg.click('#t-active #d-gym'); await pg.wait_for_timeout(200)
            assert await pg.evaluate("window.__ad.draft().ex.length") >= 4, 'salon modu boş taslağı plandan doldurmadı'
            await pg.click('#g-x'); await pg.wait_for_timeout(150)
            await pg.click('#d-cancel'); await pg.wait_for_timeout(100)
            if await pg.locator('#modal:not(.hidden) #m-y').count(): await pg.click('#m-y')
        # çift ilerleme: üst uca ulaşmayan sette +1 tekrar, ulaşınca +yük; 7 günlük ortalama yalnız son 7 gün
        dp = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const keep=S.sessions,kd=S.daily;S.daily={list:[]};const d=a.addDays(a.ymd(new Date()),-2);const run=r=>{S.sessions={s_x:{type:'salon',date:d,t:'10:00',ex:[{name:'X',grp:'Göğüs',sets:[{kg:'60',r,rir:'2'},{kg:'60',r,rir:'2'}]}]}};const g=a.suggestSets({name:'X',grp:'Göğüs',range:'6–10',sets:2});return g.sets[0].kg+'x'+g.sets[0].r};const r=[run('8'),run('10')];S.sessions=keep;S.daily=kd;return r}""")
        assert dp == ['60x9', '62.5x6'], dp
        # geçmiş plan: program değişince eski günler eski plana göre sayılır
        hp = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const P=S.program,keep=[P.hist,P.since,P.first];const t=a.ymd(new Date());const past=a.addDays(t,-10);const w=(new Date(past).getDay()+6)%7;P.first=a.addDays(t,-40);P.since=t;P.hist=[{from:a.addDays(t,-40),to:t,k:[0,1,2,3,4,5,6].map(i=>i===w?['salon']:[]),salon:1,tenis:0,runs:0}];const h={auto:'salon',slots:['']};const r=a.due({...h,auto:'salon'},past);const wr=a.weekReview(a.ymd(a.weekStart(new Date(past)))).plan;[P.hist,P.since,P.first]=keep;return [r,wr&&wr.salon]}""")
        assert hp == [True, 1], hp
        # Aşil: ertesi sabah 6/10 kural dışı
        ak = await pg.evaluate("""()=>{const a=window.__ad,S=a.S(),t=a.ymd(new Date());const keep=S.daily;S.daily={list:[{d:t,agri:[{bolge:'Aşil tendonu',sira:5,sabah:6}]}]};const r=a.alerts().filter(x=>x.k==='pain'||x.k==='painok').map(x=>x.k)[0];S.daily=keep;return r}""")
        assert ak == 'pain', ak
        # 2026-12-10 sabah: öğrenme → alışkanlık, blok karşılaştırma, adım ortalaması, yoğun hafta uzatma, koşu nabız grafiği
        sb = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const keep=[S.sessions,S.program,S.daily,S.weights,S.profile.busy,S.profile.busy2];const t=a.ymd(new Date()),r={};
          const day={};r.hab=a.ogHabit({tur:'kitap',ad:'Okuma'},day);r.habSet=(day.kitap||[]).length;r.hab2=a.ogHabit({tur:'kitap',ad:'Okuma'},day).length;
          const L=6,bs=a.addDays(t,-44);S.program={...S.program,blockStart:bs,made:bs,blockLen:L};const ex=(kg)=>[{name:'Squat (back, front, goblet, Smith)',grp:'Uyluk ön',sets:[{kg:String(kg),r:'5',rir:'2'}]}];
          S.sessions={p1:{type:'salon',date:a.addDays(bs,-10),t:'10:00',ex:ex(80)},c1:{type:'salon',date:a.addDays(bs,10),t:'10:00',ex:ex(90)}};
          S.weights={list:[...Array.from({length:14},(_,i)=>({d:a.addDays(bs,-14+i),kg:80})),...Array.from({length:14},(_,i)=>({d:a.addDays(bs,30+i),kg:78}))]};r.cmp=a.blockCompare();
          const ws=a.ymd(a.weekStart());const lw=a.addDays(ws,-7);S.daily={list:[0,1,2].map(i=>({d:a.addDays(lw,i),adim:8000+i*1000}))};r.steps=a.weekReview(lw).steps;
          S.profile.busy=lw;S.profile.busy2=ws;r.busy=[a.busyWk(ws),a.busyWk(a.addDays(ws,7))];
          [S.sessions,S.program,S.daily,S.weights,S.profile.busy,S.profile.busy2]=keep;return r}""")
        print('sabah:', {k: (v[:80] if isinstance(v, str) else v) for k, v in sb.items()})
        assert sb['hab'] == ['Kitap okuma'] and sb['habSet'] == 1 and sb['hab2'] == 0, sb
        assert 'Squat' in sb['cmp'] and '78' in sb['cmp'] and 'Salon seansı: 1 → 1' in sb['cmp'], sb['cmp']
        assert sb['steps'] == 9000 and sb['busy'] == [True, False], sb
        await go('profil')
        await pg.evaluate("""()=>{const a=window.__ad,S=a.S(),t=a.ymd(new Date());S.sessions={...S.sessions,k1:{type:'kosu',date:a.addDays(t,-9),t:'08:00',dk:30,hiz:10,egim:1,nabiz:160},k2:{type:'kosu',date:a.addDays(t,-2),t:'08:00',dk:30,hiz:10,egim:1,nabiz:154}};a.renderAll()}""")
        await pg.wait_for_timeout(200)
        if OUT: await pg.locator('#k-tab').locator('..').screenshot(path=os.path.join(OUT, f'{width}-05c-kosu.png'))
        assert not await pg.locator('#k-fig.hidden').count() and '6:00' in await pg.inner_text('#k-tab') and '10 km/sa' in await pg.inner_text('#k-cap')
        await pg.evaluate("(()=>{const S=window.__ad.S();delete S.sessions.k1;delete S.sessions.k2;window.__ad.renderAll()})()")
        # kullanıcı testi u1b: eski boş taslak düşer, öğrenme toast'ında "null" yok
        st = await pg.evaluate("""()=>{const a=window.__ad;localStorage.setItem('ad-draft',JSON.stringify({type:'salon',date:'2026-01-01',title:'X',ex:[{name:'Squat (back, front, goblet, Smith)',grp:'Uyluk ön',sets:[{kg:'',r:'',rir:''}]}]}));return 1}""")
        await pg.reload(); await pg.wait_for_timeout(400)
        assert await pg.evaluate("localStorage.getItem('ad-draft')") is None, 'eski boş taslak kaldı'
        # u7: salon modunda değiştirilen değer ve RIR sonraki sete geçer; koşu/tenis formu son kayıttan dolu
        gp = await pg.evaluate("""()=>{const a=window.__ad;const e={sets:[{kg:'125',r:'9',rir:'2',sk:'120',sr:'10'},{kg:'',r:'',rir:'',sk:'120',sr:'10'}]};const e2={sets:[{kg:'120',r:'10',rir:'1',sk:'120',sr:'10'},{kg:'',r:'',rir:'',sk:'122,5',sr:'10'}]};const e3={sets:[{kg:'102,5',r:'6',rir:'',sk:'100',sr:'6'},{kg:'',r:'',rir:'',sk:'80',sr:'10'}]};return[a.gymPre(e,1),a.gymPre(e2,1),a.gymPre(e3,1)]}""")
        assert gp[0]['kg'] == 125 and gp[0]['r'] == 9 and gp[0]['rir'] == '2' and gp[1]['kg'] == 122.5 and gp[1]['rir'] == '1' and gp[2]['kg'] == 80, gp
        qf = await pg.evaluate("""()=>{const a=window.__ad,S=a.S(),t=a.ymd(new Date());S.sessions={...S.sessions,qk1:{type:'kosu',date:a.addDays(t,-3),t:'08:00',kind:'Kolay',dk:35,hiz:9.5,egim:1}};a.quick('kosu','2026-01-01');const r=[document.querySelector('#q-dk').value,document.querySelector('#q-h').placeholder,document.querySelector('#q-k').value];document.querySelector('#q-c').click();delete S.sessions.qk1;return r}""")
        assert qf[0] == '35' and qf[1] == 'son 9,5' and qf[2] == 'Kolay', qf
        await pg.evaluate("document.querySelector('#modal').classList.add('hidden')")
        # Health Connect: Garmin koşusunun ortalama nabzı seans süresindeki örneklerden gelir (eklenti taklidi)
        hc = await pg.evaluate("""async()=>{const a=window.__ad,S=a.S();const keep=[S.sessions,S.profile.hc,window.Capacitor];const st=new Date(Date.now()-3*864e5),en=new Date(st.getTime()+30*6e4);
          const samples=Array.from({length:30},(_,i)=>({time:new Date(st.getTime()+i*6e4).toISOString(),beatsPerMinute:150+(i%3)}));
          window.Capacitor={isNativePlatform:()=>true,Plugins:{HealthConnect:{readRecords:async q=>q.type==='ExerciseSession'?{records:[{exerciseType:56,startTime:st.toISOString(),endTime:en.toISOString(),metadata:{id:'x1'}}]}:q.type==='HeartRateSeries'?{records:[{samples:[...samples,{time:new Date(en.getTime()+36e5).toISOString(),beatsPerMinute:60}]}]}:{records:[]}}}};
          S.sessions={};S.profile.hc={on:1,last:null,hr:1};await a.hcSync(true);const r=Object.values(S.sessions).map(x=>[x.type,x.nabiz,x.dk]);
          [S.sessions,S.profile.hc]=keep;if(keep[2])window.Capacitor=keep[2];else delete window.Capacitor;a.renderAll();return r}""")
        print('hc:', hc); assert hc == [['kosu', 151, 30]], hc
        # saat: 2 gün önceki tenis geç yazılsa da gelir; aynı gün iki tenis; tanınmayan tür; silinen geri gelmez; hata gizlenmez
        await pg.evaluate("document.querySelector('#modal').classList.add('hidden')")
        h2 = await pg.evaluate("""async()=>{const a=window.__ad,S=a.S();const keep=[S.sessions,S.profile.hc,S.profile.me,window.Capacitor];const r={};const at=(n,h)=>{const d=new Date();d.setDate(d.getDate()-n);d.setHours(h,0,0,0);return d};
          const ex=(id,x,n,h)=>({exerciseType:x,startTime:at(n,h).toISOString(),endTime:new Date(at(n,h).getTime()+60*6e4).toISOString(),metadata:{id}});
          let L=[ex('t1',76,5,7),ex('t2',76,5,9),ex('o1',0,2,8),ex('g1',70,3,8)],bad=false,perm=['android.permission.health.READ_EXERCISE'];
          window.Capacitor={isNativePlatform:()=>true,Plugins:{HealthConnect:{checkHealthPermissions:async()=>({grantedPermissions:perm}),readRecords:async q=>{if(bad)throw new Error('SecurityException');return{records:q.type==='ExerciseSession'?L:[]}}}}};
          const d5=a.ymd(at(5,9));S.profile.me={...S.profile.me,tenis:1};S.sessions={s_m:{type:'tenis',date:d5,t:'09:00',dk:50,dkFromUser:1}};S.profile.hc={on:1,last:new Date(Date.now()-2*36e5).toISOString(),hr:1};
          const cnt=()=>Object.values(S.sessions).filter(x=>x.type==='tenis').length;
          await a.hcSync(false);r.oto=cnt();await a.hcSync(true);r.elle=cnt();const m=document.querySelector('#modal-c');r.metin=['türü tanınmadı','salon: saatten alınmaz','izin yok','İzinleri aç'].map(x=>m.textContent.includes(x));
          m.querySelector('[data-hm="tenis"]').click();await new Promise(z=>setTimeout(z,300));r.tur=cnt();
          S.profile.hc.skip={s_hc_o1:1};delete S.sessions.s_hc_o1;await a.hcSync(true);r.sil=[cnt(),!!m.querySelector('[data-hu]')];
          const l0=S.profile.hc.last;bad=true;await new Promise(z=>setTimeout(z,20));await a.hcSync(true);perm=null;r.hata=[S.profile.hc.last===l0,m.textContent.includes('0 yeni seans')];
          [S.sessions,S.profile.hc,S.profile.me]=keep;if(keep[3])window.Capacitor=keep[3];else delete window.Capacitor;return r}""")
        await shot('98-saat'); await pg.evaluate("document.querySelector('#modal').classList.add('hidden')")
        await pg.evaluate("window.__ad.renderAll()")
        print('saat:', h2); assert h2 == {'oto': 2, 'elle': 2, 'metin': [True] * 4, 'tur': 3, 'sil': [2, True], 'hata': [True, True]}, h2
        # kitap denetimi 2026-12-10: kas hacmi, kemik 5x5, yeni başlayan sert koşmaz, koşu hedefinde uzun koşu, Nordic, kardiyo günleri
        pk = await pg.evaluate("""()=>{const a=window.__ad,r={};const v=P=>{a.S();const o={};P.week.forEach(d=>d.items.filter(i=>i.ex).forEach(it=>it.ex.filter(e=>!e.prot).forEach(e=>o[e.grp]=(o[e.grp]||0)+e.sets)));return o};
          const K=a.makeProgram('kas',[0,2,4],[],0,'a',[],{});r.kasWarn=K.warn.some(w=>w.includes('Hipertrofi'));
          const B=a.makeProgram('kemik',[0,3],[],0,'a',[],{});r.kem=B.week[0].items[0].ex.slice(0,3).map(e=>e.name.split(' ')[0]+':'+e.sets+'x'+e.range);
          const Y=a.makeProgram('kosu',[1,4],[],3,'b',[],{});r.bHard=Y.week.some(d=>d.items.some(i=>i.hard));
          const L=a.makeProgram('kosu',[0,3],[],4,'a',[],{});r.long=L.week.flatMap(d=>d.items).filter(i=>i.long).length;r.hardK=L.week.flatMap(d=>d.items).filter(i=>i.hard).length;
          const N=a.makeProgram('tenis',[0,3],[2,5],0,'a',[],{});r.nord=N.week.flatMap(d=>d.items).flatMap(i=>i.ex||[]).filter(e=>/^Nordic/.test(e.name)).length;
          const R=a.makeProgram('kas',[0,2,4],[],0,'a',[],{runDays:[0,2,6]});r.rd=[R.runs,R.runDays,[0,2,6].map(d=>R.week[d].items.some(i=>i.kind==='kosu')),R.week[0].items.find(i=>i.kind==='kosu').note.startsWith('Aynı gün salon')];
          const C=a.makeProgram('kondisyon',[0,3],[],4,'a',[],{});r.kon=C.week.flatMap(d=>d.items).find(i=>i.hard).note.startsWith('VO2max için temel seans: 4 × 4');
          return r}""")
        print('kitap:', pk)
        assert pk['kon'], pk
        assert not pk['kasWarn'] and pk['kem'] == ['Squat:5x5', 'Romanian:5x5', 'Overhead:5x5'] and not pk['bHard'] and pk['long'] == 1 and pk['hardK'] == 1 and pk['nord'] >= 1, pk
        assert pk['rd'] == [3, [0, 2, 6], [True, True, True], True], pk['rd']
        # Program formunda kardiyo günleri
        await go('program')
        if not await pg.locator('#p-form[open]').count(): await pg.click('#p-fsum')
        await pg.click('#p-kosu [data-d="1"]'); await pg.click('#p-kosu [data-d="3"]')
        assert await pg.evaluate("[document.querySelector('#p-run').value, document.querySelector('#p-run').disabled]") == ['2', True]
        await pg.click('#p-kosu [data-d="1"]'); await pg.click('#p-kosu [data-d="3"]')
        assert not await pg.evaluate("document.querySelector('#p-run').disabled")
        # gece 2026-12-10: hafif hafta, küçük yük adımı, vücut ağırlığı, rehab rekoru, koşu sıçraması, 4 gün alt/üst, ağrı eşiği
        g10 = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const keep=[S.sessions,S.program,S.daily,S.profile.rehab];const t=a.ymd(new Date()),d=a.addDays(t,-2);const r={};
          S.daily={list:[]};
          S.sessions={s1:{type:'salon',date:d,t:'10:00',ex:[{name:'Full can (scaption)',grp:'Omuz',sets:[{kg:'4',r:'15',rir:'2'},{kg:'4',r:'15',rir:'2'}]},{name:'Copenhagen adduction',grp:'Adduktorlar',sets:[{kg:'',r:'15',rir:''}]},{name:'Squat (back, front, goblet, Smith)',grp:'Uyluk ön',sets:[{kg:'80',r:'10',rir:'2'},{kg:'80',r:'10',rir:'2'}]}]}};
          r.fc=a.suggestSets({name:'Full can (scaption)',grp:'Omuz',range:'10–15',sets:2}).sets[0].kg;
          const cp=a.suggestSets({name:'Copenhagen adduction',grp:'Adduktorlar',range:'12–15',sets:1});r.cp=[cp.up,cp.sets[0].r,cp.bw];
          const b0=a.addDays(a.ymd(a.weekStart(new Date())),-35);S.program={...S.program,blockStart:b0,made:b0,blockLen:6};r.light=a.lightNow();
          const sq=a.suggestSets({name:'Squat (back, front, goblet, Smith)',grp:'Uyluk ön',range:'6–10',sets:4});r.sq=[sq.why,sq.sets.length,sq.sets[0].kg];
          r.pr=a.findPRs({date:t,ex:[{name:'Full can (scaption)',rehab:1,sets:[{kg:'9',r:'10',rir:''}]}]}).length;
          S.sessions={k1:{type:'kosu',date:a.addDays(t,-5),t:'08:00',dk:45,hiz:12},k2:{type:'kosu',date:a.addDays(t,-3),t:'08:00',dk:40,hiz:10},k3:{type:'kosu',date:a.addDays(t,-1),t:'08:00',dk:40}};r.jump=a.alerts().some(x=>x.k==='runjump');
          const P=a.makeProgram('kas',[0,2,4,5],[],0,'a',[],{});r.split=[0,2,4,5].map(i=>P.week[i].items.find(x=>x.ex).label.split(' ')[0]);
          S.daily={list:[{d:t,agri:[{bolge:'Dirsek dışı (tenisçi dirseği)',sira:5,sabah:null}]}]};r.dir=a.alerts().filter(x=>x.k==='pain').length;
          S.daily={list:[{d:t,agri:[{bolge:'Omuz',sira:0,sabah:0}]}]};r.zero=a.alerts().filter(x=>x.k==='pain'||x.k==='painok').length;
          [S.sessions,S.program,S.daily,S.profile.rehab]=keep;return r}""")
        print('gece:', g10)
        assert g10['fc'] == '5' and g10['cp'] == [False, '15', True] and g10['light'] and g10['sq'] == ['hafif', 2, '80'] and g10['pr'] == 0 and not g10['jump'] and g10['dir'] == 1 and g10['zero'] == 0, g10
        assert all(g10['split'][i] != g10['split'][i + 1] for i in range(3)), g10['split']
        # bozuk / yarım yedek metni veriyi bozmaz, doğru mesaj
        await pg.evaluate("window.__ad.restoreText('{\"app\":\"antrenman-defteri\",\"S\":{\"we')"); await pg.wait_for_timeout(200)
        assert 'eksik' in await pg.inner_text('#banner')
        # geçmiş günün kilosu düzeltilir
        await go('takvim')
        pdd = await pg.evaluate("(()=>{const a=window.__ad,S=a.S();const d=a.addDays(a.ymd(new Date()),-1);S.weights={list:[...(S.weights.list||[]).filter(x=>x.d!==d),{d,kg:-5}]};return d})()")
        await pg.evaluate("(d=>{window.__ad.renderAll();document.querySelector('#h-cal .c[data-day=\"'+d+'\"]')?.click()})", pdd); await pg.wait_for_timeout(200)
        if await pg.locator('#modal-c [data-auto="tarti"]').count():
            await pg.click('#modal-c [data-auto="tarti"]'); await pg.fill('#pw-k', '70'); await pg.click('#pw-s'); await pg.wait_for_timeout(150)
            assert await pg.evaluate("(d=>window.__ad.S().weights.list.find(x=>x.d===d).kg)", pdd) == 70
            # günlük not pencere dışına dokununca da kaydedilir
            await pg.fill('#hd-n', 'dışarı dokundum'); await pg.mouse.click(5, 5); await pg.wait_for_timeout(150)
            assert await pg.evaluate("(d=>(window.__ad.S().hlog[d]||{})._n)", pdd) == 'dışarı dokundum'
        await pg.evaluate("(()=>{const a=window.__ad,S=a.S();S.weights={list:(S.weights.list||[]).filter(x=>x.kg>0)}})()")
        # Bugün kilosunda saçma değer kaydedilmez
        await go('bugun')
        if await pg.locator('#qw').count():
            n0 = await pg.evaluate("(window.__ad.S().weights.list||[]).length")
            await pg.fill('#qw', '-5'); await pg.click('#qw-s'); await pg.wait_for_timeout(150)
            assert await pg.evaluate("(window.__ad.S().weights.list||[]).length") == n0 and not await pg.evaluate("(window.__ad.S().weights.list||[]).some(x=>x.kg<25)")
        # Program'da karar ağaçları yok, Rehber'de var
        await go('program'); assert 'karar ağacı' not in (await pg.inner_text('#v-program')).lower()
        await go('atlas')
        assert 'A · İlerleme durdu' in await pg.inner_text('#v-atlas'), 'karar ağaçları Rehber\'de yok'
        assert await pg.locator('#a-out .exa').count() >= 3, 'atlas boş'
        assert 'Son 72 saat' in await pg.inner_text('#a-rec'), 'toparlanma kartı yok'
        await shot('06-atlas')

        # yalnız takvim kullanan: kilo ve doğum yılı istenmez, Bugün alışkanlık özeti gösterir
        p2 = await b.new_page(viewport={'width': width, 'height': 860})
        p2.on('pageerror', lambda e: errs.append(str(e)))
        await p2.route('**/*fonts.g*', lambda r: r.abort()); await p2.route(BASE + '**', serve)
        await p2.goto(BASE + 'index.html'); await p2.wait_for_selector('#o-s')
        await p2.select_option('#o-m', 't'); await p2.fill('#o-ad', 'Ayşe'); await p2.click('#o-s'); await p2.wait_for_timeout(300)
        assert await p2.locator('#modal.hidden').count() == 1, 'yalnız takvim kurulumu kapanmadı'
        assert 'Bugünün alışkanlıkları' in await p2.inner_text('#t-plan')
        assert not await p2.locator('#b-add').is_visible(), 'yalnız takvimde Kayıt ekle görünüyor'
        assert not await p2.locator('nav a[data-v="program"]').is_visible() and 'Erkek' not in await p2.inner_text('#st-card')
        if OUT: await p2.screenshot(path=os.path.join(OUT, f'{width}-09-yalniz-takvim.png'))
        await p2.close()

        # yatay taşma denetimi
        over = await pg.evaluate('document.documentElement.scrollWidth > window.innerWidth + 1')
        # 2026-12-22: tek dokunuş yükü kendi başına artırmaz, RIR ve aralık altı öneriyi değiştirir, yazma hatası görünür
        on = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const keep=[S.sessions,S.program],kd=S.daily;S.daily={list:[]};const d=a.addDays(a.ymd(new Date()),-2);S.program=null;
          const x={name:'Leg extension',grp:'Uyluk ön',range:'6–10',sets:3};const run=(kg,r,rir,o={},y={})=>{S.sessions={s1:{type:'salon',date:d,t:'10:00',ex:[{name:x.name,grp:x.grp,sets:[1,2,3].map(()=>({kg,r,rir}))}],...o}};const g=a.suggestSets({...x,...y});return g.why+' '+g.sets[0].kg+'x'+g.sets[0].r};
          const R={kolay:run('80','8','5'),orta:run('80','8','2'),tuk:run('80','8','0'),dus:run('80','3','0'),birAlt:run('80','5','1'),ust:run('80','10','1'),zor:run('80','10','0',{feel:'z'}),tek:run('80','10','',{oneTap:1}),tekAra:run('80','8','5',{oneTap:1}),kucuk:run('4','3','0'),vucut:run('','3','0')};
          let c=[1,2,3].map(()=>({kg:'60',r:'8',rir:''}));for(let i=0;i<30;i++){S.sessions={s1:{type:'salon',date:d,t:'10:00',oneTap:1,ex:[{name:x.name,grp:x.grp,sets:c}]}};c=a.suggestSets(x).sets}R.otuz=c[0].kg+'x'+c[0].r;S.daily=kd;
          [S.sessions,S.program]=keep;return R}""")
        print('öneri:', on)
        assert on == {'kolay': 'rirk 85x8', 'orta': ' 80x9', 'tuk': 'rir0 80x8', 'dus': 'dus 67.5x6', 'birAlt': ' 80x6', 'ust': 'top 85x6', 'zor': 'zor 80x10', 'tek': 'dogrula 80x10', 'tekAra': ' 80x9', 'kucuk': 'dus 3x6', 'vucut': ' x4', 'otuz': '60x10'}, on
        # 2026-12-22 uzman paneli: her bulgu bir test
        u = await pg.evaluate("""async()=>{const a=window.__ad,S=a.S(),o={},T=a.ymd(new Date()),D=n=>a.addDays(T,n),W=ms=>new Promise(z=>setTimeout(z,ms));
          const keep=JSON.stringify(S);const why=g=>g.why+' '+g.sets.length+'x '+g.sets[0].kg+'x'+g.sets[0].r;
          const ses=(d,name,grp,sets,x={})=>({type:'salon',date:d,t:'10:00',ex:[{name,grp,sets:sets.map(([kg,r,rir])=>({kg:String(kg),r:String(r),rir:rir==null?'':String(rir)}))}],...x});
          const OH={name:'Overhead press',grp:'Omuz',range:'8–12',sets:3},SQ={name:'Squat (back, front, goblet, Smith)',grp:'Uyluk ön',range:'3–5',sets:4};S.program=null;S.profile.pauses=[];
          S.sessions={s1:ses(D(-3),OH.name,'Omuz',[[20,12],[20,12],[20,12]])};S.daily={list:[]};o.ust=why(a.suggestSets(OH));
          S.daily={list:[{d:D(-1),agri:[{bolge:'Omuz',sira:8}]}]};o.agri=why(a.suggestSets(OH));o.bacak=why(a.suggestSets({...OH,grp:'Uyluk ön'}));
          const al=()=>a.alerts().map(x=>x.k).filter(k=>/pain/.test(k)).join();
          S.daily={list:[{d:D(-2),agri:[{bolge:'Omuz',sabah:1}]},{d:D(-1),agri:[{bolge:'Omuz',sira:3}]},{d:T,agri:[{bolge:'Omuz',sabah:5}]}]};o.sabah=al();
          S.daily={list:[{d:D(-30),agri:[{bolge:'Omuz',sabah:0}]},{d:T,agri:[{bolge:'Omuz',sabah:1}]}]};o.eski=al();
          S.daily={list:[{d:D(-3),agri:[],flags:[0]}]};o.bayrak=a.alerts().some(x=>x.k==='flagp');S.profile.flagOk=D(-3);o.bayrakOk=a.alerts().some(x=>x.k==='flagp');S.daily={list:[]};
          S.sessions={s1:ses(D(-3),SQ.name,'Uyluk ön',[[82.5,9,2],[82.5,9,1],[82.5,8,1]])};o.hedef=why(a.suggestSets(SQ));
          const B='Bench press (barbell, Smith, dumbbell)';const pl=R=>{S.sessions={};R.forEach((r,k)=>{S.sessions['w'+k]=ses(D(-28+7*k),B,'Göğüs',r.map(q=>[70,q]))});return a.alerts().filter(x=>x.k==='plateau').length};
          o.plato=[pl([[9,8,7],[9,8,7],[9,8,8],[9,9,8]]),pl([[9,8,7],[9,8,7],[9,8,7],[9,8,7]])];
          const P=a.makeProgram('tenis',[0,2,4],[1,3,5],0,'a',[],{});const cop=Q=>Q.week.flatMap(d=>d.items.flatMap(x=>x.ex||[]).filter(e=>/^Copenh/.test(e.name))).map(e=>e.sets+'x'+e.range);o.cop=cop(P);
          o.plank=a.makeProgram('kas',[0,1,3,4],[],0,'a',[],{}).week.flatMap(d=>d.items).flatMap(i=>i.ex||[]).filter(e=>/^Plank/.test(e.name)).map(e=>e.range)[0];
          S.program=P;P.blockStart=P.made=D(-35);P.blockLen=6;const bw=()=>a.blockWeek().k;const k0=bw();S.profile.pauses=[{a:D(-20),b:null,k:'ara'}];const k1=bw();S.profile.pauses=[{a:D(-20),b:D(-18),k:'ara'}];o.blok=[k0-k1,k0-bw()];S.profile.pauses=[];
          const K=a.makeProgram('kas',[0,1,2,3,4,5,6].slice(0,3),[],0,'a',[],{});K.blockLen=6;K.blockStart=K.made=a.addDays(a.ymd(a.weekStart(new Date())),-35);const f=K.week.find(d=>d.items.some(i=>i.ex)).items;K.week.forEach(d=>d.items=f);S.program=K;S.sessions={};a.travelSession();await W(100);const dr=a.draft();o.otel=[!!dr.light,dr.ex[0].sets.length,f[0].ex[0].sets];document.querySelector('#d-cancel').click();await W(50);
          const h0=JSON.parse(JSON.stringify(S.habits));S.hlog={...S.hlog,[D(-2)]:Object.fromEntries(S.habits.list.filter(h=>!h.auto).map(h=>[h.id,h.slots.map((_,i)=>i)]))};const d0=a.dayScore(D(-2));S.habits.list.push({id:'yeni',name:'Yeni',color:'#112233',slots:[''],added:T});o.puan=d0===a.dayScore(D(-2));S.habits=h0;
          return[o,keep]}""")
        print('panel:', u[0])
        assert u[0] == {'ust': 'top 3x 22.5x8', 'agri': 'agri 3x 20x12', 'bacak': 'top 3x 22.5x8', 'sabah': 'pain', 'eski': 'painok', 'bayrak': True, 'bayrakOk': False, 'hedef': 'yeni 4x 95x3', 'plato': [0, 1], 'cop': ['2x4–8'], 'plank': '20–40', 'blok': [3, 0], 'otel': [True, 2, 4], 'puan': True}, u[0]
        # eşitleme sürerken elle girilen silinmez; saatten gelen maç tek kayıt kalır ve düzenlenir
        v = await pg.evaluate("""async()=>{const a=window.__ad,S=a.S(),o={},W=ms=>new Promise(z=>setTimeout(z,ms));const T=a.ymd(new Date()),C0=window.Capacitor;const st=new Date();st.setHours(0,30,0,0);const en=new Date(st.getTime()+110*6e4);let go;const g=new Promise(z=>go=z);
          S.program=null;S.sessions={};S.daily={list:[]};S.weights={list:[]};S.profile.me={...S.profile.me,tenis:1};S.profile.hc={on:1,last:null,hr:1};
          window.Capacitor={isNativePlatform:()=>true,Plugins:{HealthConnect:{checkHealthPermissions:async()=>({grantedPermissions:[]}),readRecords:async q=>{if(q.type==='HeartRateSeries'){await g;return{records:[]}}return{records:q.type==='ExerciseSession'?[{exerciseType:76,startTime:st.toISOString(),endTime:en.toISOString(),metadata:{id:'g'}}]:[]}}}}};
          const p=a.hcSync(false);await W(60);S.daily={list:[{d:T,agri:[],iyi:4}]};S.weights={list:[{d:T,kg:99.4}]};go();await p;o.yaris=[S.daily.list[0].iyi,S.weights.list[0].kg];if(C0)window.Capacitor=C0;else delete window.Capacitor;a.renderAll();
          const m=document.querySelector('#modal-c'),q=s=>m.querySelector(s);a.quick('tenis');q('#q-k').value='Maç';q('#q-k').onchange();q('#q-dk').value='90';q('#q-sk').value='6-4 6-3';q('#q-so').value='G';q('#q-s').click();await W(60);o.sor=m.textContent.includes('saatten gelmiş');q('#m-y').click();await W(60);
          document.querySelector('#modal').classList.add('hidden');const L=()=>Object.values(S.sessions).map(x=>[x.kind,x.dk,x.skor,x.hc]);o.birles=L();
          const id=Object.keys(S.sessions)[0];a.sessionView(id);q('#sv-e').click();o.dolu=q('#q-sk').value;q('#q-sk').value='6-4 7-5';q('#q-s').click();await W(60);o.duz=L();document.querySelector('#modal').classList.add('hidden');
          S.profile.life={...S.profile.life,agri:1};S.sessions={s9:{type:'tenis',kind:'Ders',date:T,t:'09:00',dk:60}};a.sessionEnd('s9',[]);const sel=b=>{q('#se-b').value=b;q('#se-b').onchange()};sel('Omuz');q('[data-ag="6"]').click();await W(40);sel('Bel');q('[data-ag="5"]').click();await W(40);o.iki=S.daily.list.find(x=>x.d===T).agri.map(x=>x.bolge+x.sira);document.querySelector('#modal').classList.add('hidden');return o}""")
        print('panel2:', v)
        assert v == {'yaris': [4, 99.4], 'sor': True, 'birles': [['Maç', 110, '6-4 6-3', 1]], 'dolu': '6-4 6-3', 'duz': [['Maç', 110, '6-4 7-5', 1]], 'iki': ['Omuz6', 'Bel5']}, v
        # yedek: gidiş-dönüş aynı; bozuk yedek hiçbir şeyi değiştirmez; eksik bölüm eskisiyle karışmaz; etiket çalışmaz; geri alınır
        y = await pg.evaluate("""async K=>{const a=window.__ad,o={},W=ms=>new Promise(z=>setTimeout(z,ms)),LK='antrenman-defteri-v1',disk=()=>JSON.parse(localStorage.getItem(LK));const m=document.querySelector('#modal-c');const yuk=async S=>{a.restoreText(JSON.stringify({app:'antrenman-defteri',v:1,date:'x',S}));await W(60);m.querySelector('#m-y').click();await W(120)};
          const say=x=>JSON.stringify(x,(k,v)=>v&&typeof v==='object'&&!Array.isArray(v)?Object.fromEntries(Object.entries(v).filter(([,q])=>q!=null).sort()):v);const A=JSON.parse(K);A.profile.flagOk=undefined;
          await yuk(JSON.parse(JSON.stringify(A)));const B=disk();if(B.profile.hc)B.profile.hc.last=A.profile.hc&&A.profile.hc.last;o.ayni=say(B)===say(JSON.parse(JSON.stringify(A)));
          const once=say(disk());await yuk({...JSON.parse(K),program:{goal:'kas'}});const bz=document.querySelector('#banner').textContent;o.bozuk=say(disk())===once&&bz.includes('bozuk')?true:[bz,say(disk())===once,m.textContent.slice(0,80)];
          window.__xss=0;const X=JSON.parse(K);X.program.warn=['<img src=x onerror="window.__xss=1"><b>kalin</b>'];X.habits.list[0].color='red" onmouseover="window.__xss=1';X.sessions={z:{type:'akt',kind:'Yüzme',date:a.ymd(new Date()),t:'10:00',dk:30,mesafe:5,birim:'<img src=x onerror=window.__xss=1>'}};delete X.hlog;await yuk(X);await W(150);o.xss=window.__xss;o.kalin=a.S().program.warn[0].includes('<b>kalin</b>');o.karisma=!disk().hlog;
          location.hash='#ayarlar';a.renderAll();await W(80);document.querySelector('#st-un').click();await W(40);m.querySelector('#m-y').click();await W(120);o.geri=!!disk().hlog;return o}""", u[1])
        print('yedek:', y); assert y == {'ayni': True, 'bozuk': True, 'xss': 0, 'kalin': True, 'karisma': True, 'geri': True}, y
        # adım: pencerenin ilk günü yarım toplamla ezilmez; bugünkü ve dünkü sayı ayrı yazılır
        ad = await pg.evaluate("""async()=>{const a=window.__ad,S=a.S(),C0=window.Capacitor,T=a.ymd(new Date()),R=[];for(let g=-35;g<=0;g++)for(let h=0;h<24;h++){const st=new Date();st.setDate(st.getDate()+g);st.setHours(h,0,0,0);const en=new Date(st.getTime()+59*6e4);if(st<new Date())R.push({startTime:st.toISOString(),endTime:en.toISOString(),count:100,metadata:{id:'g'+g+'_'+h,dataOrigin:'garmin'}})}
          window.Capacitor={isNativePlatform:()=>true,Plugins:{HealthConnect:{checkHealthPermissions:async()=>({grantedPermissions:[]}),readRecords:async q=>({records:q.type==='Steps'?R.filter(r=>new Date(r.endTime)>new Date(q.timeRangeFilter.startTime)&&new Date(r.startTime)<new Date(q.timeRangeFilter.endTime)):[]})}}};
          S.daily={list:[]};S.sessions={};S.profile.hc={on:1,last:null,hr:1};await a.hcSync(false);S.profile.hc.last=new Date(Date.now()-2*36e5).toISOString();await a.hcSync(false);if(C0)window.Capacitor=C0;else delete window.Capacitor;const L=S.daily.list.filter(x=>x.adim!=null&&x.d<=T);const b=S.daily.list.find(x=>x.d===a.addDays(T,1));const s=a.stepLine();S.profile.hc=null;return[L.length>=30,L.every(x=>x.adim===2400),b.adim===100*(new Date().getHours()+1),s.includes('Bugün ')&&s.includes('dün 2.400')]}""")
        print('adım:', ad); assert ad == [True] * 4, ad
        # hesap denetimi: doğru cevabı bilinen veriler (saat kaynağı, çift kayıt, uyanık evre, sınıra taşan parça, kilo eğimi, set sayımı)
        hs = await pg.evaluate("""async()=>{const a=window.__ad,S=a.S(),o={},T=a.ymd(new Date()),D=n=>a.addDays(T,n),C0=window.Capacitor,G='com.garmin.x',P='telefon';const at=(n,h,m=0)=>{const d=new Date();d.setDate(d.getDate()+n);d.setHours(h,m,0,0);return d.toISOString()};
          const sync=async R=>{window.Capacitor={isNativePlatform:()=>true,Plugins:{HealthConnect:{checkHealthPermissions:async()=>({grantedPermissions:[]}),readRecords:async q=>({records:R[q.type]||[]})}}};S.daily={list:[]};S.weights={list:[]};S.profile.hc={on:1,last:null};await a.hcSync(false)};const M=g=>({dataOrigin:g});
          const run={exerciseType:57,startTime:at(-1,9),endTime:at(-1,9,30),metadata:{id:'r',dataOrigin:G}};const ds=g=>Array.from({length:11},(_,k)=>({startTime:at(-1,8,59+k*3),endTime:at(-1,8,62+k*3),distance:{unit:'meter',value:500},metadata:M(g)}));
          S.sessions={s_hc_r:{type:'kosu',hc:1,date:D(-1),t:'09:00',dk:30,hiz:19.6}};await sync({ExerciseSession:[run],Distance:[...ds(G),...ds(P)]});o.hiz=S.sessions.s_hc_r.hiz;
          const uy={startTime:at(-1,23,30),endTime:at(0,7,30),stages:[{startTime:at(0,3),endTime:at(0,3,45),stage:1}],metadata:M(G)};await sync({SleepSession:[uy,{...uy}]});o.uyku=S.daily.list[0].uyku;
          const st=(c,g)=>({startTime:at(-1,9),endTime:at(-1,20),count:c,metadata:M(g)});await sync({Steps:[st(5475,G),st(6900,P)]});o.adim=S.daily.list[0].adim;await sync({Steps:[st(1000,G),st(6900,P)]});o.eksik=S.daily.list[0].adim;if(C0)window.Capacitor=C0;else delete window.Capacitor;S.profile.hc=null;
          S.weights={list:[-27,-25,-22,-20,-18,-15,-13,-11,-8,-6,-4,-2,-1,0].map(n=>({d:D(n),kg:103-n/7*.5-13.5*.5/7}))};o.egim=Math.round(a.weightTrend().k*100)/100;S.weights={list:[]};
          S.program=a.makeProgram('kas',[0,2,4],[1,5],0,'a',[],{});S.sessions={};S.program.week.forEach((d,i)=>d.items.filter(x=>x.ex).forEach(it=>{S.sessions['s'+i]={type:'salon',date:T,t:'10:0'+i,ex:it.ex.map(e=>({name:e.name,grp:e.grp,...(e.prot?{prot:1}:{}),sets:Array.from({length:e.sets},()=>({kg:'20',r:'8',rir:''}))}))}}));a.renderAll();const y=[...document.querySelectorAll('#t-vol .v')].map(b=>parseFloat(b.textContent.replace(',','.')));o.set=Object.values(S.program.vol).every((v,i)=>Math.abs(v-y[i])<.06);return o}""")
        print('hesap:', hs); assert hs == {'hiz': 10, 'uyku': 7.3, 'adim': 5475, 'eksik': 6900, 'egim': -0.5, 'set': True}, hs
        # v1.73: Bugün'den işaretleme, dönüş kartı, uzun arada yük, turnuva, salon modu, süre
        z = await pg.evaluate("""async()=>{const a=window.__ad,S=a.S(),o={},W=ms=>new Promise(z=>setTimeout(z,ms)),T=a.ymd(new Date()),D=n=>a.addDays(T,n),$=s=>document.querySelector(s);location.hash='#bugun';
          const ses=(d,name,grp,sets)=>({type:'salon',date:d,t:'10:00',ex:[{name,grp,sets:sets.map(([kg,r])=>({kg:String(kg),r:String(r),rir:''}))}]});
          S.program=null;S.profile.pauses=[];S.profile.backSeen=null;S.daily={list:[]};S.weights={list:[]};S.sessions={};S.profile.rehab=null;S.profile.life={};
          S.habits={start:D(-40),list:[{id:'su',name:'Su',color:'#3a9bd1',slots:['']},{id:'dis',name:'Diş',color:'#2f6db0',slots:['Sabah','Akşam']},{id:'uyku',name:"23:30'dan önce yat",color:'#5b3a8c',slots:['']}]};S.hlog={[D(-12)]:{su:[0]}};a.renderAll();
          o.kart=[a.backGap().n,$('#t-back').textContent.includes('Tekrar hoş geldin'),document.querySelectorAll('#t-hab [data-hc]').length];
          $('#hu-y').click();await W(40);$('#t-hab [data-hc="su"]').click();await W(40);o.isaret=[S.hlog[D(-1)].uyku,S.hlog[T].su,!!$('#hu-y')];
          delete S.hlog[D(-1)];S.hlog[T]={};a.renderAll();$('#t-back [data-bk="ara"]').click();await W(40);const h=S.habits.list[0];o.ara=[!!a.backGap(),a.due(h,D(-5)),a.due(h,D(-12)),a.due(h,T)];
          S.profile.pauses=[];S.profile.life={bakim:[{id:'b1',ad:'Bitki',t:'per',br:'gun',ay:3,son:D(-9)}]};a.renderAll();o.is=$('#t-life').textContent.includes('sırası geldi');$('#t-life [data-bq]').click();await W(40);o.is2=S.profile.life.bakim[0].son===T;$('#bq-u').click();await W(40);o.is3=S.profile.life.bakim[0].son===D(-9);
          const SQ={name:'Squat (back, front, goblet, Smith)',grp:'Uyluk ön',range:'6–10',sets:3};const ar=n=>{S.sessions={s1:ses(D(-n),SQ.name,'Uyluk ön',[[80,8],[80,8],[80,8]])};const g=a.suggestSets(SQ);return g.why+g.sets.length+'x'+g.sets[0].kg};o.uzun=[ar(17),ar(30),ar(66)];
          S.sessions={s0:ses(D(-66),SQ.name,'Uyluk ön',[[80,8],[80,8]]),s1:ses(D(-2),SQ.name,'Uyluk ön',[[62.5,8],[62.5,8]])};o.donus=a.suggestSets(SQ).sets[0].kg;
          const P=a.makeProgram('tenis',[0,1,2,3,4,5,6].slice(0,3),[],0,'a',[],{});const f=P.week.find(d=>d.items.some(i=>i.ex)).items;P.week.forEach(d=>d.items=f);S.program=P;S.sessions={};const bac=()=>a.todayPlan().items.flatMap(i=>i.ex||[]).filter(e=>/^(Uyluk|Hamstring|Kalça|Adduktor|Bacak)/.test(e.grp)).length;o.tur=[bac()>0];
          S.profile.turn={a:D(1),n:2};o.tur.push(a.tourOn(T),bac(),Math.max(...a.todayPlan().items.flatMap(i=>i.ex||[]).map(e=>e.sets)));S.profile.turn={a:D(-1),n:2};o.tur.push(a.tourOn(T),a.todayPlan().items[0].label);S.profile.turn={a:D(-5),n:2};o.tur.push(a.tourOn(T));S.profile.turn=null;
          a.renderAll();o.sure=/yaklaşık \\d+ dk/.test($('#t-plan').textContent);o.ilk=[!!$('#t-plan [data-q="same"]'),!!$('#t-plan [data-q="start"]')];
          try{localStorage.removeItem('ad-gympref')}catch(e){}$('#t-plan [data-q="start"]').click();await W(80);const G=()=>$('#gym');o.gym=!G().classList.contains('hidden');const n0=a.draft().ex[0].name;$('#g-lt').click();await W(40);o.sonra=a.draft().ex[a.draft().ex.length-1].name===n0&&a.draft().ex[0].name!==n0;
          const L=a.draft().ex.length*4+5;for(let i=0;i<L&&!$('#g-now');i++){$('#g-skip').click()}o.bitti=G().textContent.includes('Yapılmayan');$('#g-now').click();o.simdi=!!$('#g-ok');$('#g-x').click();await W(30);
          const s=a.draft().ex[0].sets[0];s.kg='60';s.r='8';const k=a.draft().ex[0].sets.length;document.querySelector('#t-active [data-rms="0"]').click();await W(20);const k1=a.draft().ex[0].sets.length;$('#d-un').click();await W(20);o.geri=[k-k1,a.draft().ex[0].sets.length===k,a.draft().ex[0].sets[0].r];
          $('#d-cancel').click();await W(20);const y=$('#m-y');if(y&&!$('#modal').classList.contains('hidden'))y.click();return o}""")
        print('v173:', z)
        assert z == {'kart': [11, True, 3], 'isaret': [[0], [0], False], 'ara': [False, False, True, True], 'is': True, 'is2': True, 'is3': True, 'uzun': ['ara2x80', 'ara2x70', 'ara2x62.5'], 'donus': '62.5', 'tur': [True, 'pre', 0, 2, 'in', 'Turnuva günü', None], 'sure': True, 'ilk': [False, True], 'gym': True, 'sonra': True, 'bitti': True, 'simdi': True, 'geri': [1, True, '8']}, z
        await go('bugun')
        await pg.evaluate("void(window.__si=Storage.prototype.setItem,Storage.prototype.setItem=()=>{throw new DOMException('dolu','QuotaExceededError')})")
        await pg.evaluate("window.__ad.quick('kosu')"); await pg.fill('#q-dk', '30'); await pg.click('#q-s'); await pg.wait_for_timeout(200)
        assert await pg.locator('#saveerr:not(.hidden)').count() == 1, 'yazma hatası gösterilmedi'
        await shot('99-yazma-hatasi')
        await pg.evaluate("void(Storage.prototype.setItem=window.__si)"); await pg.evaluate("document.querySelector('#sv-r').click()")
        assert await pg.locator('#saveerr.hidden').count() == 1, 'yeniden deneme uyarıyı kapatmadı'
        n = await pg.evaluate("[Object.keys(JSON.parse(localStorage.getItem('antrenman-defteri-v1')).sessions).length,Object.keys(window.__ad.S().sessions).length]")
        assert n[0] == n[1], n
        assert not over, f'{width}px genişlikte yatay taşma var'

        await b.close()
        assert not errs, 'sayfa hataları: ' + ' | '.join(errs)


async def main():
    for w in (390, 360):
        await run(w)
    print('DUMAN TESTİ GEÇTİ')
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import oneriler
    f = await oneriler.check()
    assert not f, 'öneri tablosu: ' + ' | '.join(f)
    print('ÖNERİ TESTİ GEÇTİ')
    import duzeltmeler
    bad, n = await duzeltmeler.check()
    assert not bad, 'düzeltmeler: ' + ' | '.join(bad)
    print(f'DÜZELTME TESTİ GEÇTİ ({n})')

asyncio.run(main())
