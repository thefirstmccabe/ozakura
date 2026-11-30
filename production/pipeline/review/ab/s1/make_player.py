"""Make the A/B player (Planning, Nov 30): a copy of the v2 engine (v2/index.html is not changed) that plays one
version's script, named by the frame's #hash (v/<id>.json), straight from its first line, with no title screen, no
voices and its own storage keys, and tells the A/B page when the scene ends. Usage: python3 make_player.py OUT.html"""
import sys

src = open("/home/claude/ozakura/v2/index.html", encoding="utf-8").read()


def rep(old, new):
    global src
    assert src.count(old) == 1, old[:60]
    src = src.replace(old, new)


rep('<link rel="apple-touch-icon" href="icon-180.png">\n', '')
rep('<link rel="icon" href="icon-192.png">\n', '')
rep('<link rel="manifest" href="manifest.webmanifest">\n', '')
rep("localStorage.getItem('ozk.'+k)", "localStorage.getItem('ozkab.'+k)")
rep("localStorage.setItem('ozk.'+k,", "localStorage.setItem('ozkab.'+k,")
rep("fetch('script.json')", "fetch('v/'+(location.hash.slice(1).replace(/[^a-z0-9-]/gi,'')||'none')+'.json')")
rep("fetch('voice/index.json').then(r=>r.ok?r.json():null).then(j=>{vIndex=j}).catch(()=>{});", "/* A/B: no voices */")
rep("fetch('voice/ja.json').then(r=>r.ok?r.json():null).then(j=>{jaText=j}).catch(()=>{});", "/* A/B: no voice text */")
rep("""  const n=Math.max(1, ...S.filter(c=>c.t==='chapter').map(c=>c.n)); $('#endNum').textContent='END OF CHAPTER '+n; $('#endText').textContent=NEXT_CH[n]||'';
  $('#endCard').classList.add('on'); playBgm('title'); }""", """  $('#endNum').textContent='END OF THIS VERSION'; $('#endText').textContent='Back to the picks';
  $('#endCard').classList.add('on'); try{ parent.postMessage({ab:'done', v:location.hash.slice(1)}, '*'); }catch(e){} }""")
rep("loadScript().catch(showErr);   // load immediately, independent of the viewer's hot-reload hook",
    "loadScript().then(()=>{ $('#tapStart').hidden=true; startAt(0); }).catch(showErr);   // A/B: straight into the scene")
rep("['cg_cold_mirror','cg_cold_hand','cg_cold_mist','bg_kohei_room_day','bg_fujisawa_kitchen'].forEach(n=>{const i=new Image(); i.src=`img/bg/${n}.webp`;});", "/* A/B: no title art to warm */")
rep('<div class="ch-title" id="endTitle">To be continued</div>', '<div class="ch-title" id="endTitle"> </div>')
rep('<button class="x" id="endBack" type="button">Return to title</button>', '<button class="x" id="endBack" type="button">Back to the picks</button>')
rep("$('#endBack').onclick=()=>toTitle();", "$('#endBack').onclick=()=>{ try{ parent.postMessage({ab:'close'}, '*'); }catch(e){} };")
rep('<div id="title">', '<div id="title" hidden>')
open(sys.argv[1], "w", encoding="utf-8").write(src)
