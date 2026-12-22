"""python3 shots.py en/index@1440 ar/index@390 ...  -> ../shots/<lang>-<page>-<w>.png (full page)"""
import sys, os, asyncio
from playwright.async_api import async_playwright
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shots'); os.makedirs(OUT, exist_ok=True)
async def main(args):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for a in args:
            path, w = a.split('@'); w = int(w)
            pg = await b.new_page(viewport={'width': w, 'height': 900}, device_scale_factor=1)
            await pg.goto(f'http://localhost:8765/{path}.html', wait_until='networkidle')
            # reveal everything for a static review shot
            await pg.add_style_tag(content='.js .rv{opacity:1!important;transform:none!important}.statement .w{opacity:1!important}.fp path{stroke-dashoffset:0!important}.fp-star{transform:none!important}.hdr{position:absolute!important}')
            await pg.evaluate("document.documentElement.classList.add('ready');document.querySelectorAll('.sig').forEach(s=>s.classList.add('in'))")
            for y in range(0, 30000, 700):
                await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(40)
            await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(5200)
            f = os.path.join(OUT, f"{path.replace('/', '-')}-{w}.png")
            await pg.screenshot(path=f, full_page=True); print(f)
            await pg.close()
        await b.close()
asyncio.run(main(sys.argv[1:]))
