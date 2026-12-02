"""Play every version of the A/B page headlessly (iPad landscape, then a phone), tapping through to the end; report
errors, missing images, the end message and screenshots. Usage: python3 test_play.py  (serves site/ on :8765)"""
import http.server, json, os, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
SHOTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots")
os.makedirs(SHOTS, exist_ok=True)


class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=SITE, **k)

    def log_message(self, *a):
        pass

    def do_GET(self):
        # Dec 1: the page must not need player.html or v/*.json any more (both are built into index.html), so the
        # test refuses them, as the author's browser in effect did
        if self.path.split("?")[0].split("#")[0] in ("/player.html",) or self.path.startswith("/v/"):
            self.send_error(404); return
        return super().do_GET()


def serve():
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", 8765), Q)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    httpd = serve()
    rounds = json.loads(open(os.path.join(SITE, "index.html"), encoding="utf-8").read().split('<script id="rounds-data" type="application/json">')[1].split("</script>")[0])
    problems = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for name, vp in (("ipad", {"width": 1180, "height": 820}), ("phone", {"width": 844, "height": 390})):
            ctx = b.new_context(viewport=vp, device_scale_factor=1, has_touch=False)
            page = ctx.new_page()
            errs = []
            page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.on("requestfailed", lambda r: errs.append("failed " + r.url))
            page.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 else None)
            page.goto("http://127.0.0.1:8765/index.html")
            page.wait_for_timeout(800)
            page.screenshot(path=f"{SHOTS}/{name}-hub.png", full_page=True)
            for r in rounds:
                for v in r["versions"]:
                    before = len(errs)
                    page.locator(f"#round-{r['id']} .tile").nth(r["versions"].index(v)).click()
                    page.wait_for_timeout(1500)
                    fr = page.frame_locator("#frame")
                    shots = 0
                    for i in range(400):
                        st = page.evaluate("()=>{const f=document.getElementById('frame').contentDocument; if(!f) return 'nf'; return f.querySelector('#endCard').classList.contains('on')?'end':'run'}")
                        if st == "end":
                            break
                        if i in (3, 12) and name == "ipad":
                            page.screenshot(path=f"{SHOTS}/{name}-{r['id']}-{v['label']}-{i}.png"); shots += 1
                        fr.locator("body").click(position={"x": vp["width"] // 2, "y": vp["height"] // 2})
                        page.wait_for_timeout(260)
                    played = page.evaluate(f"()=>JSON.parse(localStorage.getItem('ozk-ab-s1')||'{{}}')['{r['id']}']")
                    ok_end = st == "end"
                    if name == "ipad":
                        page.screenshot(path=f"{SHOTS}/{name}-{r['id']}-{v['label']}-end.png")
                    page.locator("#closeP").click()
                    page.wait_for_timeout(300)
                    new = errs[before:]
                    print(f"{name} {r['id']} {v['label']}: reached end={ok_end} after {i} taps; played={bool(played and v['v'] in played.get('played', []))}; errors={new[:5]}")
                    if not ok_end or new:
                        problems.append((name, r["id"], v["label"], ok_end, new[:5]))
            page.screenshot(path=f"{SHOTS}/{name}-hub-after.png", full_page=True)
            ctx.close()
        b.close()
    httpd.shutdown()
    print("PROBLEMS:" if problems else "all versions played to the end with no errors", problems if problems else "")


if __name__ == "__main__":
    main()
