import asyncio, json
from playwright.async_api import async_playwright
ROOT="/home/claude/valia-assets/1br"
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
        rooms=["entry","living","kitchen","bed","bath","laundry","balcony"]
        order=["living","bath","balcony","kitchen","laundry","bed","entry","balcony","bath","bed","kitchen","entry"]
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
                if k in (1,2) and 1200<t<=1260: await pg.screenshot(path=f"/tmp/mid_{r}.jpg",type="jpeg",quality=70)
            s=await pg.evaluate("window.__state()")
            res.append((r,round(t/1000,1),round(s["px"],2),round(s["py"],2),round(s["yaw"])))
        print("frames",frames,"out-of-bounds",bad,"errors",errs[:3])
        for x in res: print(x)
        await b.close()
asyncio.run(main())
