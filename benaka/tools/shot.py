"""Full-page screenshots of the built designs for checking, pages in parallel.
Usage: python tools/shot.py OUTDIR design[:page] ... [--mobile]   (needs the preview server on port 5181)"""
import asyncio
import sys
from pathlib import Path
from playwright.async_api import async_playwright

FOLDERS = {"home": "", "about": "about-us/", "service": "our-service/", "work": "our-work/", "clients": "clientele/", "contact": "contact-us/"}
args = [a for a in sys.argv[2:] if not a.startswith("--")]
mob = "--mobile" in sys.argv
out = Path(sys.argv[1])
out.mkdir(exist_ok=True, parents=True)
WIDE = """()=>{const w=innerWidth;return {sw:document.documentElement.scrollWidth,o:[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>w+2&&!e.closest('svg,.drawer,[data-bleed]')&&getComputedStyle(e).position!=='fixed'}).slice(0,4).map(e=>e.tagName+'.'+e.className)}}"""


async def shot(ctx, gate, d, k):
    async with gate:
        pg = await ctx.new_page()
        errs = []
        pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("response", lambda r: r.status >= 400 and errs.append(f"{r.status} {r.url}"))
        await pg.goto(f"http://localhost:5181/sites/{d}/{FOLDERS[k]}index.html", wait_until="load")
        await pg.add_style_tag(content=".review{display:none!important}")
        await pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')")
        await pg.evaluate("Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0))])")
        await pg.wait_for_timeout(1600)
        info = await pg.evaluate(WIDE)
        n = out / f"{d}-{k}{'-m' if mob else ''}.png"
        await pg.screenshot(path=str(n), full_page=True)
        print(n.name, info["sw"], info["o"], errs, flush=True)
        await pg.close()


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(channel="chrome")
        ctx = await b.new_context(viewport={"width": 390, "height": 844} if mob else {"width": 1440, "height": 900}, reduced_motion="reduce")
        gate = asyncio.Semaphore(4)
        jobs = [(d, k) for a in args for d, _, only in [a.partition(":")] for k in FOLDERS if not only or k in only.split(",")]
        await asyncio.gather(*(shot(ctx, gate, d, k) for d, k in jobs))
        await b.close()

asyncio.run(main())
