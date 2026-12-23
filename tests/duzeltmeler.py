"""1.75 düzeltmelerinin testleri (13 madde). Kullanım: python3 tests/duzeltmeler.py ; smoke.py sonunda da çalışır.
AD_CHROME verilirse o tarayıcı kullanılır."""
import asyncio, datetime, json, os
from playwright.async_api import async_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'www')
BASE = 'http://app.local/'
BP = 'Bench press (barbell, Smith, dumbbell)'
HC = {'on': 1, 'hr': 1, 'last': '2026-12-22T05:00:00.000Z'}
G, STR = 'com.garmin.android.apps.connectmobile', 'com.strava'
NAT = """window.__rec=%s;window.Capacitor={isNativePlatform:()=>true,Plugins:{App:{getInfo:async()=>({version:'1.0'}),addListener(){},minimizeApp(){}},
HealthConnect:{checkAvailability:async()=>({availability:'Available'}),checkHealthPermissions:async()=>({grantedPermissions:[]}),readRecords:async o=>({records:window.__rec[o.type]||[]})}}};"""


def st(profile=None, **k):
    s = {'program': None, 'daily': {'list': []}, 'weights': {'list': []}, 'sessions': {},
         'profile': {'me': {'ad': 'T', 'cins': 'E', 'dogum': 1995, 'boy': 180, 'tenis': True}, 'tests': [], 'goals': {'w0': 90, 'w1': 80, 'wd': '2027-06-01'}}}
    s['profile'].update(profile or {}); s.update(k); return s


def sal(d, sets, **k): return {'type': 'salon', 'date': d, 't': '18:00', 'title': 'S', 'ex': [{'name': BP, 'grp': 'Göğüs', 'range': '6–10', 'sets': [{'kg': str(a), 'r': str(b), 'rir': ''} for a, b in sets]}], **k}
def run(i, o, a='06:00:00', b='06:40:00'): return {'metadata': {'id': i, 'dataOrigin': o}, 'startTime': f'2026-12-22T{a}Z', 'endTime': f'2026-12-22T{b}Z', 'exerciseType': 56}
def wt(t, v): return {'metadata': {'dataOrigin': G}, 'time': t, 'weight': {'unit': 'kilogram', 'value': v}}
def step(n): return {'metadata': {'dataOrigin': G}, 'startTime': '2026-12-22T05:00:00Z', 'endTime': '2026-12-22T15:00:00Z', 'count': n}


async def page(b, s, rec=None):
    c = await b.new_context(viewport={'width': 390, 'height': 860}, locale='tr-TR', timezone_id='Europe/Istanbul'); pg = await c.new_page()
    pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.clock.install(time=datetime.datetime.fromisoformat('2026-12-23T10:00:00+03:00'))

    async def serve(r):
        n = r.request.url.split(BASE)[1].split('#')[0].split('?')[0] or 'index.html'; p = os.path.join(ROOT, n)
        if not os.path.isfile(p): return await r.fulfill(status=404, body='')
        await r.fulfill(path=p, content_type='text/html' if n.endswith('.html') else 'application/json' if n.endswith('.json') else None)
    await pg.route('**/*', lambda r: r.abort()); await pg.route(BASE + '**', serve)
    if rec is not None: await pg.add_init_script(NAT % json.dumps(rec))
    await pg.add_init_script("localStorage.setItem('antrenman-defteri-v1',%s)" % json.dumps(json.dumps(s)))
    await pg.goto(BASE + 'index.html'); await pg.wait_for_function("window.__ad&&document.querySelector('#a-out').textContent.length>50")
    return pg

S = lambda pg, e: pg.evaluate('()=>{const S=window.__ad.S();return ' + e + '}')
async def go(pg, h): await pg.evaluate('h=>location.hash=h', h); await pg.wait_for_timeout(100)
async def sync(pg): await pg.evaluate("()=>{window.__ad.S().profile.hc.last=null;return window.__ad.hcSync(false)}"); await pg.wait_for_timeout(40)


async def m01_sabah_kontrolu(b):
    pg = await page(b, st({'hc': HC}), {'Steps': [step(6000)]}); await sync(pg); await pg.click('#dl-open')
    await pg.evaluate('window.__rec.Steps[0].count=11000'); await sync(pg); await pg.select_option('#dl-i', '4'); await pg.click('#dl-s')
    x = await S(pg, 'S.daily.list[0]'); assert (x['adim'], x['adimSrc'], x['iyi']) == (11000, 'hc', 4), x
    await pg.click('#dl-open'); await pg.fill('#dl-ad', '9000'); await pg.click('#dl-s'); await sync(pg)  # elle yazılan korunur
    x = await S(pg, 'S.daily.list[0]'); assert x['adim'] == 9000 and 'adimSrc' not in x, x

async def m02_hedef_kilo(b):
    def W(f): return {'list': [{'d': (datetime.date(2026, 11, 20) + datetime.timedelta(days=i)).isoformat(), 'kg': round(f(i), 2)} for i in range(34)]}
    for goals, f, ph, metin in (((90, 80), lambda i: 79.6, 'koru', 'sabit sayılır'), ((90, 80), lambda i: 86, 'kayip', 'altında'), ((90, 80), lambda i: 83 - i * .12, 'koru', 'enerji açığını kapat'),
                                ((70, 76), lambda i: 72, 'artis', 'Haftalık değişim'), ((80, 80), lambda i: 80, 'koru', 'sabit sayılır')):
        pg = await page(b, st({'goals': {'w0': goals[0], 'w1': goals[1], 'wd': '2027-06-01'}}, weights=W(f))); await go(pg, 'profil')
        assert await pg.evaluate('window.__ad.nutri().ph') == ph, (goals, ph); t = await pg.inner_text('#n-card'); assert metin in t, t
        r = await pg.evaluate("window.__ad.weekReview('2026-12-14').ch.t"); assert ('hedefin altında' in r) == (ph == 'kayip'), r

async def m03_kirmizi_bayrak(b):
    for f, metin in ((4, "112'yi ara"), (5, 'acile git'), (2, 'aynı gün'), (3, 'aynı gün')):
        pg = await page(b, st()); await pg.click('#dl-open'); await pg.check(f'[data-f="{f}"]'); await pg.click('#dl-s')
        t = await pg.inner_text('#t-alerts'); assert metin in t, t
    pg = await page(b, st(daily={'list': [{'d': '2026-12-22', 'agri': [], 'flags': [4]}]})); assert "112'yi ara" in await pg.inner_text('#t-alerts')

async def m04_eksik_set(b):
    q = "n=>{const g=window.__ad.suggestSets({name:n,grp:'Göğüs',range:'6–10',sets:3});return[g.why,g.sets[0].kg]}"
    for n, w in ((1, ['eksik', '60']), (2, ['eksik', '60']), (3, ['top', '62.5'])):
        pg = await page(b, st(sessions={'s_1': sal('2026-12-20', [(60, 10)] * n)})); r = await pg.evaluate(q, BP); assert r == w, r

async def m05_cift_kaynak(b):
    # aynı koşu iki uygulamadan; Strava önce gelse de Garmin alınır; ayrı saatteki koşu ayrı kalır
    pg = await page(b, st({'hc': HC}), {'ExerciseSession': [run('s1', STR, '06:00:05', '06:41:00'), run('g1', G), run('g2', G, '15:00:00', '15:30:00')]}); await sync(pg)
    k = await S(pg, 'Object.keys(S.sessions).sort()'); assert k == ['s_hc_g1', 's_hc_g2'], k
    await sync(pg); assert len(await S(pg, 'Object.keys(S.sessions)')) == 2
    await pg.click('[data-del="s_hc_g1"]'); await pg.click('#m-y'); await sync(pg); k = await S(pg, 'Object.keys(S.sessions)'); assert k == ['s_hc_g2'], k  # silinen koşu öbür uygulamadan geri gelmez
    # elle girilmiş kayıtla birleşen koşunun ikizi de yeni kayıt açmaz
    pg = await page(b, st({'hc': HC}, sessions={'s_m': {'type': 'kosu', 'date': '2026-12-22', 't': '21:00', 'dk': 40, 'kind': 'Kolay', 'title': 'Koşu'}}), {'ExerciseSession': [run('g1', G), run('s1', STR)]}); await sync(pg)
    k = await S(pg, 'Object.keys(S.sessions)'); assert k == ['s_m'], k

async def m06_m11_tarti(b):
    pg = await page(b, st({'hc': HC}), {'Weight': [wt('2026-12-22T19:30:00Z', 81.9), wt('2026-12-22T04:30:00Z', 80), wt('2026-12-20T05:00:00Z', 64.2)]}); await sync(pg)
    w = {x['d']: x['kg'] for x in await S(pg, 'S.weights.list')}; assert w == {'2026-12-22': 80, '2026-12-20': 64.2}, w
    await go(pg, 'takvim'); await pg.click('[data-day="2026-12-20"]'); await pg.click('#modal-c [data-auto="tarti"]'); await pg.click('#pw-d'); await pg.click('#hd-s'); await sync(pg)
    w = [x['d'] for x in await S(pg, 'S.weights.list')]; assert w == ['2026-12-22'], w

async def m07_testler(b):
    pg = await page(b, st({'tests': [{'date': '2027-12-23', 'grip': 500, 'vo2': 450, 'vsrc': 'saat'}, {'date': '2026-12-01', 'grip': 48}]})); await go(pg, 'profil'); await pg.evaluate("document.querySelector('#x-det').open=true")
    assert '48 kg' in await pg.inner_text('#r-axes')  # ileri tarihli eski kayıt puana girmez
    await pg.fill('#x-grip', '500'); await pg.click('#x-save'); assert len(await S(pg, 'S.profile.tests')) == 2
    await pg.click('[data-xd="0"]'); await pg.click('#m-y'); assert len(await S(pg, 'S.profile.tests')) == 1
    await pg.click('[data-xe="0"]'); await pg.fill('#x-grip', '52,5'); await pg.click('#x-save'); t = await S(pg, 'S.profile.tests'); assert len(t) == 1 and t[0]['grip'] == 52.5 and t[0]['date'] == '2026-12-01', t
    await pg.evaluate("document.querySelector('#x-date').value='2027-01-05'"); await pg.fill('#x-grip', '50'); await pg.click('#x-save'); assert len(await S(pg, 'S.profile.tests')) == 1

async def m08_yuruyus(b):
    for kind, w in (('Yürüyüş', 0), ('Yüzme', 1)):
        pg = await page(b, st(sessions={'s_1': {'type': 'akt', 'kind': kind, 'date': '2026-12-23', 't': '09:00', 'dk': 8, 'title': kind}})); await go(pg, 'takvim')
        assert await pg.locator('#h-today .hab', has_text='Spor (salon').locator('.tag', has_text='Yapıldı').count() == w, kind

async def m09_arama(b):
    pg = await page(b, st()); await go(pg, 'atlas')
    for q in ('incline', 'INCLINE', 'ıncline', 'isometric', 'göğüs'):
        await pg.fill('#a-q', q); assert 'Sonuç yok' not in await pg.inner_text('#a-out'), q

async def m10_yazi(b):
    pg = await page(b, st()); await go(pg, 'takvim'); await pg.click('[data-day="2026-12-23"]'); await pg.fill('#hd-n', 'deneme'); await pg.click('#modal-c [data-h]'); await pg.wait_for_timeout(60); await pg.click('#hd-s'); await pg.wait_for_timeout(60)
    assert (await S(pg, "S.hlog['2026-12-23']"))['_n'] == 'deneme'
    pg = await page(b, st({'hc': HC}), {'Steps': [step(6000)]}); await pg.fill('#qw', '82,4'); await pg.evaluate("document.querySelector('[data-iyi=\"4\"]').click()"); assert await pg.input_value('#qw') == '82,4'
    await pg.focus('#qw'); await pg.evaluate("document.querySelector('#t-date').textContent='ESKİ'"); await sync(pg)
    assert await pg.evaluate('document.activeElement.id') == 'qw' and await pg.inner_text('#t-date') == 'ESKİ'  # yazarken yenilenmez
    await pg.evaluate('document.activeElement.blur()'); await pg.clock.run_for(400)
    assert await pg.inner_text('#t-date') != 'ESKİ' and await pg.input_value('#qw') == '82,4'  # bitince yenilenir, yazı durur
    await pg.click('#qw-s'); assert (await S(pg, 'S.weights.list'))[0]['kg'] == 82.4

async def m12_gecmis(b):
    L = {f's_{i}': sal((datetime.date(2026, 12, 22) - datetime.timedelta(days=i)).isoformat(), [(60, 8)]) for i in range(90)}
    pg = await page(b, st(sessions=L)); 
    while await pg.locator('#h-all').count(): await pg.click('#h-all')
    assert await pg.locator('#t-hist [data-sv]').count() == 90; await pg.click('#h-az'); assert await pg.locator('#t-hist [data-sv]').count() == 5
    await go(pg, 'takvim'); await pg.click('#h-prev'); await pg.click('#h-prev'); await pg.click('[data-day="2026-10-10"]'); await pg.click('[data-sv2]'); assert '60 kg' in await pg.inner_text('#modal-c')
    await pg.click('#sv-d'); await pg.click('#m-y'); assert len(await S(pg, 'Object.keys(S.sessions)')) == 89

async def m13_uzun_kosu(b):
    for once, bek in ((None, 45), (40, 44), (20, 22), (58, 60), (90, 60)):
        L = {'s_1': {'type': 'kosu', 'date': '2026-12-20', 't': '10:00', 'dk': once, 'kind': 'Kolay', 'title': 'Koşu'}} if once else {}
        pg = await page(b, st(sessions=L)); await pg.evaluate("()=>{const S=window.__ad.S();const w=[0,1,2,3,4,5,6].map(()=>({items:[]}));w[2].items=[{kind:'kosu',long:1,label:'Koşu · uzun',note:'n'}];S.program={goal:'kosu',week:w,salon:[],tenis:[],runs:1,warn:[],ok:[],made:'2026-12-21',blockStart:'2026-12-21',model:'',vol:{}};window.__ad.renderAll()}")
        assert f'({bek} dk sayılır)' in await pg.inner_text('#t-plan'), once; await pg.click('[data-q="kosu"]')
        assert await S(pg, "Object.values(S.sessions).find(s=>s.date==='2026-12-23').dk") == bek; assert 'Son koşu' not in await pg.inner_text('#t-alerts'), once


async def check():
    T = [f for n, f in sorted(globals().items()) if n[0] == 'm' and n[1:3].isdigit()]; bad = []
    async with async_playwright() as p:
        kw = {'executable_path': os.environ['AD_CHROME'], 'args': ['--no-sandbox', '--disable-gpu']} if os.environ.get('AD_CHROME') else {}
        b = await p.chromium.launch(**kw)
        for f in T:
            n0 = len(b.contexts)
            try:
                await asyncio.wait_for(f(b), 40)
                e = [x for c in b.contexts[n0:] for q in c.pages for x in getattr(q, 'errs', [])]; assert not e, e
            except Exception as x: bad.append(f'{f.__name__}: {type(x).__name__} {str(x)[:300]}')
            for c in b.contexts[n0:]: await c.close()
        await b.close()
    return bad, len(T)

if __name__ == '__main__':
    bad, n = asyncio.run(check()); print('\n'.join(bad) or f'DÜZELTME TESTİ GEÇTİ ({n})'); raise SystemExit(bool(bad))
