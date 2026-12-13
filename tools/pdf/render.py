"""Fotografa cada slide de dia-0N/index.html no estado final (todos os passos e animações).
Uso: python3 tools/pdf/render.py dia-01 /tmp/pdf/d1   (requer playwright e Chrome)"""
import sys, asyncio, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
day, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
CSS = """#bar,#help,#rot,.v-play{display:none!important} #view{padding:0!important;inset:0!important;position:fixed!important}
#stage{transform:none!important;left:0!important;top:0!important} *{cursor:none!important}"""
FIN = """() => { document.getAnimations().forEach(a => { try { a.finish(); } catch(e) { try { a.pause(); } catch(_){} } });
 document.querySelectorAll('section.active svg').forEach(s => { try { s.pauseAnimations(); s.setCurrentTime(999); } catch(e){} });
 document.querySelectorAll('section.active .fragment').forEach(()=>0); }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':1920,'height':1080}, device_scale_factor=1)
        url = 'file://' + os.path.join(ROOT, day, 'index.html')
        await pg.goto(url + '#1'); await pg.add_style_tag(content=CSS)
        await pg.wait_for_load_state('networkidle')
        await pg.evaluate('document.fonts.ready')
        n = await pg.evaluate("document.querySelectorAll('#stage > section').length")
        for i in range(n):
            if i == n-1:
                await pg.keyboard.press('End')
            else:
                await pg.evaluate(f"location.hash = '#{i+2}'"); await pg.wait_for_timeout(80)
                await pg.keyboard.press('ArrowLeft')
            await pg.wait_for_timeout(250)
            await pg.evaluate("Promise.all([...document.querySelectorAll('section.active img')].map(i=>i.decode().catch(()=>0)))")
            await pg.evaluate(FIN); await pg.wait_for_timeout(60); await pg.evaluate(FIN)
            cnt = await pg.evaluate("document.getElementById('count').textContent")
            assert cnt.startswith(f"{i+1} /"), (i, cnt)
            await pg.screenshot(path=f"{out}/{i+1:03d}.png", clip={'x':0,'y':0,'width':1920,'height':1080})
        print(day, n)
        await b.close()
asyncio.run(main())
