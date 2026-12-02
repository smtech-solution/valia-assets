import asyncio, json, sys
from playwright.async_api import async_playwright
ROOT=sys.argv[1] if len(sys.argv)>1 else "/home/claude/valia-assets/1br"
LIB={"three.min.js":"/tmp/t3/package/build/three.min.js","GLTFLoader.js":"/tmp/t3/package/examples/js/loaders/GLTFLoader.js"}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await b.new_page(viewport={"width":1100,"height":650})
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        async def route(rt):
            u=rt.request.url
            for k,v in LIB.items():
                if u.endswith(k): return await rt.fulfill(path=v,content_type="application/javascript")
            if u.startswith("http://x/"): return await rt.fulfill(path=ROOT+"/"+u[9:])
            await rt.abort()
        await pg.route("**/*",route); await pg.goto("http://x/index.html")
        await pg.wait_for_function("window.__ready&&window.__ready()",timeout=240000)
        await pg.screenshot(path="/tmp/t_title.jpg",type="jpeg",quality=70)
        await pg.click("#enter"); await pg.wait_for_timeout(1500)
        tb=0; seen=set(); rooms_seen=set()
        for _ in range(500):
            s=await pg.evaluate("window.__state()")
            if not s["ok"]: tb+=1
            seen.add(s["tour"]); rooms_seen.add(s["room"])
            if len(seen)>=4: break
            await pg.wait_for_timeout(80)
        await pg.screenshot(path="/tmp/t_tour.jpg",type="jpeg",quality=70)
        print("tour stops",sorted(seen),"rooms",sorted(r for r in rooms_seen if r),"tour out-of-bounds",tb)
        await pg.keyboard.press("Shift")
        rooms=await pg.evaluate("[...document.querySelectorAll('[data-go]')].map(b=>b.dataset.go)")
        order=rooms[1:]+rooms[::-1]
        bad=0;frames=0;res=[]
        for k,r in enumerate(order):
            await pg.click(f'[data-go="{r}"]')
            t=0;moved=False
            while t<9000:
                s=await pg.evaluate("window.__state()"); frames+=1
                if not s["ok"]: bad+=1
                if s["moving"]: moved=True
                if moved and not s["moving"]: break
                await pg.wait_for_timeout(60); t+=60
            s=await pg.evaluate("window.__state()")
            res.append((r,round(t/1000,1),round(s["px"],2),round(s["py"],2),round(s["yaw"])))
        print("frames",frames,"out-of-bounds",bad,"errors",errs[:3])
        for x in res: print(x)
        await b.close()
asyncio.run(main())
