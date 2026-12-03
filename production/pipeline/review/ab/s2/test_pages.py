"""Play the /ab/ copy of the A/B page as the game's site serves it (repo root over HTTP, so ../v2/img resolves), and
check that the pictures load and each version reaches its end. Dec 2. Usage: python3 test_pages.py [round ...]"""
import functools, http.server, json, socketserver, sys, threading
from playwright.sync_api import sync_playwright
ROOT = "/home/claude/ozakura"
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
H.log_message = lambda *a: None
httpd = socketserver.TCPServer(("127.0.0.1", 8766), H); threading.Thread(target=httpd.serve_forever, daemon=True).start()
want = sys.argv[1:] or ["r3", "r4"]
rounds = json.loads(open(f"{ROOT}/ab/index.html", encoding="utf-8").read().split('<script id="rounds-data" type="application/json">')[1].split("</script>")[0])
with sync_playwright() as p:
    b = p.chromium.launch()
    for vp in [(1180, 820), (844, 390)]:
        pg = b.new_page(viewport={"width": vp[0], "height": vp[1]})
        bad = []
        pg.on("response", lambda r: r.status >= 400 and bad.append(f"{r.status} {r.url[-70:]}"))
        pg.goto("http://127.0.0.1:8766/ab/index.html")
        for n, r in enumerate(rounds):
            if r["id"] not in want: continue
            for i, v in enumerate(r["versions"]):
                pg.locator(f"#round-{r['id']} .tile").nth(i).click()
                pg.wait_for_timeout(1200)
                fr = pg.frame_locator("#frame")
                taps, shown = 0, set()
                for taps in range(400):
                    done = pg.evaluate("() => { const f = document.getElementById('frame').contentDocument; return !!(f && f.querySelector('#endCard') && f.querySelector('#endCard').classList.contains('on')); }")
                    imgs = pg.evaluate("() => [...document.querySelector('#frame').contentDocument.images].filter(i => i.src && getComputedStyle(i).opacity !== '0').map(i => [i.src.split('/').slice(-2).join('/'), i.complete && i.naturalWidth > 0])")
                    shown |= {tuple(x) for x in imgs}
                    if done: break
                    fr.locator("body").click(position={"x": vp[0] // 2, "y": vp[1] // 2}); pg.wait_for_timeout(200)
                broken = sorted(s for s, ok in shown if not ok)
                loaded = len({s for s, ok in shown if ok})
                print(f"{vp[0]}x{vp[1]} {r['id']} {v['label']}: end={done} taps={taps} pictures loaded={loaded} broken={broken[:5]}", flush=True)
                pg.screenshot(path=f"/tmp/pages-{r['id']}-{v['label']}-{vp[0]}.png")
                pg.evaluate("() => { const b=document.getElementById('closeP'); b && b.click(); }"); pg.wait_for_timeout(300)
        print("HTTP errors:", sorted(set(bad))[:8])
    b.close()
httpd.shutdown()
