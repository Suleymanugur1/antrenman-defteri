"""Öneri tablosu testi: tests/oneriler.json'daki kitap değerlerini uygulamanın fonksiyonlarıyla karşılaştırır.
Kullanım: python3 tests/oneriler.py  (smoke.py de sonunda çağırır)"""
import asyncio, json, os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'www')
BASE = 'http://app.local/'
E = json.load(open(os.path.join(HERE, 'oneriler.json'), encoding='utf-8'))


async def check():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.route('**/*fonts.g*', lambda r: r.abort())

        async def serve(r):
            name = r.request.url.split(BASE)[1].split('#')[0].split('?')[0] or 'index.html'
            path = os.path.join(ROOT, name)
            if not os.path.isfile(path):
                return await r.fulfill(status=404, body='')
            await r.fulfill(path=path, content_type='text/html' if name.endswith('.html') else None)
        await pg.route(BASE + '**', serve)
        await pg.goto(BASE + 'index.html')
        await pg.wait_for_function('window.__ad && window.__ad.dose')
        fail = []
        for c in E['dose']:
            d = await pg.evaluate('a=>window.__ad.dose(...a)', c['args'])
            if d['range'] != c['range']: fail.append(f"doz {c['args'][:2]}: aralık {d['range']} ≠ {c['range']} ({c['kaynak']})")
            if 'sets' in c and d['sets'] != c['sets']: fail.append(f"doz {c['args'][:2]}: set {d['sets']} ≠ {c['sets']}")
            if 'txt_has' in c and c['txt_has'] not in d['txt']: fail.append(f"doz {c['args'][:2]}: metinde '{c['txt_has']}' yok")
        for c in E['agri']:
            t = await pg.evaluate('k=>window.__ad.TIS[k]', c['bolge'])
            if not t or t.get('lim') != c['lim']: fail.append(f"ağrı {c['bolge']}: sınır {t} ≠ {c['lim']}")
            for k in ('ge', 'mor'):
                if c.get(k) and not t.get(k): fail.append(f"ağrı {c['bolge']}: {k} yok")
        bs = E['beslenme']
        n = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();S.profile.goals={...S.profile.goals,w0:90,w1:80};S.weights={list:Array.from({length:7},(_,i)=>({d:a.addDays(a.ymd(new Date()),-i),kg:90}))};S.profile.tests=[{date:a.ymd(new Date()),fat:20}];const r=a.nutri();return r}""")
        if abs(n['meal'] - 90 * bs['ogun_g_kg_vucut']) > 0.5: fail.append(f"öğün proteini {n['meal']} ≠ {90*bs['ogun_g_kg_vucut']}")
        if abs(n['lo'] - 72 * bs['acik_yagsiz_kutle_g_kg'][0]) > 0.5 or abs(n['hi'] - 72 * bs['acik_yagsiz_kutle_g_kg'][1]) > 0.5: fail.append(f"açıkta protein {n['lo']}–{n['hi']}")
        al = await pg.evaluate("""()=>{const a=window.__ad,S=a.S(),t=a.ymd(new Date());const run=(sira,sabah)=>{S.daily={list:[{d:t,agri:[{bolge:'Kaval kemiği iç yüzü',sira,sabah}]}]};return a.alerts().filter(x=>x.k==='pain'||x.k==='painok').map(x=>x.k)[0]};return [run(4,0),run(3,4),run(3,1)]}""")
        if al != ['pain', 'pain', 'painok']: fail.append(f'MTSS ağrı kuralı (≥4 sırasında ya da ertesi gün): {al}')
        fe = await pg.evaluate("""()=>{const a=window.__ad,S=a.S();const run=(feel,r,extra,grp='Göğüs')=>{S.sessions={s_1:{type:'salon',date:a.addDays(a.ymd(new Date()),-2),t:'10:00',feel,...extra,ex:[{name:'X',grp,sets:[{kg:'50',r,rir:''},{kg:'50',r,rir:''}]}]}};const g=a.suggestSets({name:'X',grp,range:'6–10',sets:2});return g.why+':'+g.sets[0].kg};return [run('k','8'),run('z','10'),run('k','8',{oneTap:1}),run('t','8'),run('k','5'),run('t','10',{agri:{b:'Omuz',v:7}}),run('t','10',{agri:{b:'Omuz',v:7}},'Hamstring')]}""")
        if fe != ['kolay:52.5', 'zor:50', ':50', ':50', ':50', 'agri:50', 'top:52.5']: fail.append(f'Kolay/Zor kuralı: {fe}')
        pr = E['program']
        k = await pg.evaluate("""()=>{const P=window.__ad.makeProgram('kuvvet',[0,2,4],[],3,'a',[],{});const hv=P.week.filter(d=>d.items.some(i=>(i.ex||[]).some(e=>/^Squat \\(/.test(e.name)&&e.range==='3–5')));return hv.every(d=>d.items.some(i=>i.heavy))?hv.length:-1}""")
        if k < pr['kuvvet_ana_hareket_haftada_en_az']: fail.append(f'kuvvet: ağır squat haftada {k} gün')
        bz = await pg.evaluate("""()=>{const a=window.__ad;const P=a.makeProgram('kas',[0,1,3,4],[],0,'a',[],{});const d=P.week.find(x=>x.items.some(i=>i.ex));const b=a.busyDay(d).items.find(i=>i.ex);return [b.ex.length,Math.max(...b.ex.map(e=>e.sets)),b.ex.map(e=>e.grp).join(',')]}""")
        if bz != [pr['yogun_hafta_hareket'], pr['yogun_hafta_set'], 'Uyluk ön,Hamstring,Göğüs,Sırt']: fail.append(f'yoğun hafta: {bz}')
        await b.close()
        if errs: fail.append('sayfa hataları: ' + ' | '.join(errs))
        return fail


def main():
    f = asyncio.run(check())
    if f:
        print('ÖNERİ TESTİ BAŞARISIZ:\n- ' + '\n- '.join(f))
        raise SystemExit(1)
    print('ÖNERİ TESTİ GEÇTİ')


if __name__ == '__main__':
    main()
