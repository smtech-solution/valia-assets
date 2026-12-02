# Screenshots + console errors on desktop, phone, iPad, and one low-res contact sheet.
# Usage: python3 tpl/shots.py <unit dir> <tag> <spot,spot,...>   (use six spot ids from data/<unit>.json). Output in /tmp/shots.
import os; os.makedirs('/tmp/shots',exist_ok=True)
import asyncio, sys
from playwright.async_api import async_playwright
ROOT=sys.argv[1]; TAG=sys.argv[2]; SPOTS=sys.argv[3].split(",")
LIB={"three.min.js":"/tmp/t3/package/build/three.min.js","GLTFLoader.js":"/tmp/t3/package/examples/js/loaders/GLTFLoader.js"}
async def run(b,vw,vh,name,shots):
    pg=await b.new_page(viewport={"width":vw,"height":vh}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    async def route(rt):
        u=rt.request.url
        for k,v in LIB.items():
            if u.endswith(k): return await rt.fulfill(path=v,content_type="application/javascript")
        if u.startswith("http://x/"): return await rt.fulfill(path=ROOT+"/"+u[9:])
        await rt.abort()
    await pg.route("**/*",route); await pg.goto("http://x/index.html")
    await pg.wait_for_function("window.__ready&&window.__ready()",timeout=300000)
    await pg.click("#enter"); await pg.wait_for_timeout(1200)
    out=[]
    for s in shots:
        await pg.click(f'[data-go="{s}"]')
        for _ in range(150):
            st=await pg.evaluate("window.__state()")
            if not st["moving"]: break
            await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(300)
        f=f"/tmp/shots/{TAG}_{name}_{s}.jpg"; await pg.screenshot(path=f,type="jpeg",quality=60); out.append(f)
    print(name,"errors",errs[:3]); await pg.close(); return out
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        await run(b,1100,650,"desk",SPOTS); await run(b,390,844,"phone",SPOTS[:1]); await run(b,820,1180,"ipad",SPOTS[:1]); await b.close()
asyncio.run(main())
from PIL import Image
fs=[f"/tmp/shots/{TAG}_desk_{s}.jpg" for s in SPOTS[:6]]; th=[Image.open(f).convert('RGB').resize((360,211)) for f in fs]
sh=Image.new('RGB',(1080,422),'white')
for i,x in enumerate(th): sh.paste(x,((i%3)*360,(i//3)*211))
sh.save(f"/tmp/shots/{TAG}_sheet.jpg",quality=60); print("contact sheet",f"/tmp/shots/{TAG}_sheet.jpg")
