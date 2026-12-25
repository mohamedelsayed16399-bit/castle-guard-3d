import sys, json
from playwright.sync_api import sync_playwright
url, prefix = sys.argv[1], sys.argv[2]
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/home/hatch/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome",args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--no-sandbox"])
    pg=b.new_page(viewport={"width":390,"height":844},device_scale_factor=1,is_mobile=True,has_touch=True,
      user_agent="Mozilla/5.0 (Linux; Android 14; SM-A165F) AppleWebKit/537.36 Chrome/126 Mobile Safari/537.36")
    pg.on("console",lambda m: errs.append(f"{m.type}: {m.text}") if m.type in ("error","warning") else None)
    pg.on("response",lambda r: errs.append(f"http{r.status}: {r.url}") if r.status>=400 else None)
    pg.on("pageerror",lambda e: errs.append(f"pageerror: {e}"))
    pg.goto(url,wait_until="load",timeout=60000)
    pg.wait_for_timeout(3500)
    pg.screenshot(path=f"{prefix}-menu.png",timeout=120000)
    try:
        pg.evaluate("document.getElementById('go').click()")
        pg.wait_for_timeout(1500)
        pg.evaluate("""()=>{window.__set('gold',9999);window.__set('speed',6);
          const B=(t,c,r)=>{window.__setBuild(t);window.__tap(c,r)};
          B('archer',3,3);B('cannon',5,3);B('frost',3,8);B('tesla',5,8);B('sniper',6,10);B('mine',2,10);B('mortar',6,5);B('laser',2,5);B('venom',4,10);
          ['grunt','runner','brute','healer','shield','flyer','armored','berserker','dragon'].forEach(t=>window.__spawn(t));
          for(let i=0;i<9;i++)window.__setProg(i,.04+i*.035);
          window.__hgo();}""")
        pg.wait_for_timeout(9000)
        pg.screenshot(path=f"{prefix}-play.png",timeout=120000)
        # closeup: hero + nearest enemies, camera low
        pg.evaluate("""()=>{const h=window.__heroObj().position;
          window.__base.set(h.x+3.4,3.2,h.z+5.2);window.__look.set(h.x,.9,h.z);
          window.__cam.position.copy(window.__base);window.__cam.lookAt(window.__look)}""")
        pg.wait_for_timeout(2500)
        pg.screenshot(path=f"{prefix}-closeup.png",timeout=120000)
        print("STATE",pg.evaluate("()=>window.__g()"))
        print("RENDER",pg.evaluate("()=>window.__renderer.info.render"))
    except Exception as e:
        errs.append(f"play-flow: {e}")
    b.close()
print("ERRORS",json.dumps(errs,ensure_ascii=False))
