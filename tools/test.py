import json, sys
from playwright.sync_api import sync_playwright
url=sys.argv[1] if len(sys.argv)>1 else "http://127.0.0.1:8973/"
errs=[];out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/home/hatch/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome",args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--no-sandbox"])
    pg=b.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
    pg.on("console",lambda m: errs.append(f"{m.type}: {m.text}") if m.type=="error" else None)
    pg.on("response",lambda r: errs.append(f"http{r.status}: {r.url}") if r.status>=400 else None)
    pg.on("pageerror",lambda e: errs.append(f"pageerror: {e}"))
    pg.goto(url,wait_until="load",timeout=60000);pg.wait_for_timeout(3000)
    out["menu_visible"]=pg.evaluate("()=>document.getElementById('start').classList.contains('on')")
    out["load_hidden"]=pg.evaluate("()=>!document.getElementById('load').classList.contains('on')")
    pg.evaluate("document.getElementById('go').click()");pg.wait_for_timeout(1200)
    out["build_all_towers"]=pg.evaluate("""()=>{window.__set('gold',99999);window.__set('speed',8);
      const spots=[['archer',3,3],['cannon',5,3],['frost',3,8],['sniper',6,10],['tesla',5,8],['mortar',6,5],['mine',2,10],['laser',2,5],['venom',4,10]];
      for(const[t,c,r]of spots){window.__setBuild(t);window.__tap(c,r)}
      return window.__towers()}""")
    out["upgrade"]=pg.evaluate("()=>window.__upgT()")
    out["maxall"]=pg.evaluate("()=>{window.__maxall();return window.__towers().map(t=>t.lv)}")
    out["spawn_all_enemies"]=pg.evaluate("""()=>{const ts=['grunt','runner','brute','healer','shield','flyer','splitter','armored','wraith','dragon','bat','ghostking','berserker','wisp','voidlord','pharaoh','mini','boss','titan'];
      ts.forEach((t,i)=>{window.__spawn(t);window.__setProg(i,.02+i*.012)});return window.__g()}""")
    pg.evaluate("()=>{window.__startWave();window.__hgo()}")
    pg.wait_for_timeout(12000)
    out["after_combat"]=pg.evaluate("()=>window.__g()")
    out["hero"]=pg.evaluate("()=>window.__hero()")
    out["stages"]=pg.evaluate("""()=>{const r=[];for(let i=0;i<9;i++){window.__setStage(i);r.push(window.__g().state)}return r}""")
    pg.wait_for_timeout(2000)
    out["render"]=pg.evaluate("()=>window.__renderer.info.render")
    out["save_keys"]=pg.evaluate("()=>Object.keys(localStorage).filter(k=>k.startsWith('cg3d_')).sort()")
    b.close()
print(json.dumps(out,ensure_ascii=False,indent=1))
print("ERRORS",json.dumps(errs,ensure_ascii=False))
