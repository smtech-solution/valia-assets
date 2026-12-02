# Headless check: page opens with no errors, tour path clear, desktop + iPad screenshots, one contact sheet of the 10 spots.
import asyncio, json, os, sys
from playwright.async_api import async_playwright
from PIL import Image
PAGE = "/home/claude/c1w/valia_3brc1_walk.html"; OUT = "/home/claude/c1w/shots"; os.makedirs(OUT, exist_ok=True)
NM = "/home/claude/c1w/t/node_modules/three/"
async def route(r):
    u = r.request.url
    if "cdn.jsdelivr.net/npm/three@0.160.0/" in u:
        p = NM + u.split("three@0.160.0/")[1]
        return await r.fulfill(path=p, content_type="text/javascript")
    if "fonts.g" in u: return await r.abort()
    return await r.continue_()
async def run(p, name, vp, touch, spots):
    b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    ctx = await b.new_context(viewport=vp, has_touch=touch, is_mobile=touch, device_scale_factor=1)
    pg = await ctx.new_page(); errs = []
    pg.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type in ("error", "warning") else None)
    pg.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
    await pg.route("**/*", route)
    await pg.goto("file://" + PAGE)
    await pg.wait_for_function("window.__walk && window.__walk.ready", timeout=180000)
    await pg.screenshot(path=f"{OUT}/{name}_title.jpg", quality=70, type="jpeg")
    await pg.click("#enter"); await pg.wait_for_timeout(2500)
    await pg.screenshot(path=f"{OUT}/{name}_entry.jpg", quality=70, type="jpeg")
    res = {"errors": errs}
    if spots:
        res["tourClearance"] = await pg.evaluate("__walk.tourClearance()")
        res["spotsFree"] = await pg.evaluate("Object.fromEntries(Object.entries(__walk.spots).map(([k,s])=>[k,__walk.free(s[0],s[1])]))")
        await pg.evaluate("document.getElementById('hud').style.display='none'")
        for k in spots:
            await pg.evaluate(f"__walk.teleport('{k}')"); await pg.wait_for_timeout(900)
            await pg.screenshot(path=f"{OUT}/s_{k}.jpg", quality=75, type="jpeg")
        await pg.evaluate("document.getElementById('hud').style.display=''")
        # drive the guided tour a little to make sure it moves
        await pg.evaluate("__walk.teleport('entry'); __walk.startTour()"); await pg.wait_for_timeout(1500)
        res["tourStops"] = await pg.evaluate("__walk.sim(600)")
        await pg.evaluate("document.getElementById('hud').style.display='none'")
        res["tourEnd"] = await pg.evaluate("[+__walk.me.x.toFixed(2), +__walk.me.y.toFixed(2), __walk.tour.on]")
    await b.close(); return res
async def main():
    spots = ["entry", "living", "kitchen", "balcony", "master", "mbath", "bath", "bed2", "bed3", "maid"]
    async with async_playwright() as p:
        d = await run(p, "desktop", {"width": 1440, "height": 900}, False, spots)
        i = await run(p, "ipad", {"width": 1024, "height": 768}, True, [])
    print(json.dumps({"desktop": d, "ipad": i}, indent=1))
    ims = [Image.open(f"{OUT}/s_{k}.jpg").resize((400, 250)) for k in spots]
    sheet = Image.new("RGB", (2000, 500)); [sheet.paste(im, (400 * (n % 5), 250 * (n // 5))) for n, im in enumerate(ims)]
    sheet.save(f"{OUT}/contact.jpg", quality=72)
asyncio.run(main())
