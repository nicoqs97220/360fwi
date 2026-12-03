p='/home/claude/360fwi/index.html'; s=open(p,encoding='utf-8').read()

def worker(x,y,flip=False,act='hammer',delay='0s'):
    sc='-1' if flip else '1'
    arm = (f'<g><line x1="0" y1="-22" x2="12" y2="-30" stroke="#f1c27d" stroke-width="3.5" stroke-linecap="round"/><rect x="10" y="-38" width="4" height="12" fill="#8a5a2b"/><rect x="6" y="-40" width="12" height="5" rx="1" fill="#9aa6c4"/>'
           f'<animateTransform attributeName="transform" type="rotate" values="0 0 -22;-55 0 -22;0 0 -22" dur=".7s" begin="{delay}" repeatCount="indefinite"/></g>') if act=='hammer' else \
          (f'<g><line x1="0" y1="-22" x2="14" y2="-20" stroke="#f1c27d" stroke-width="3.5" stroke-linecap="round"/><rect x="12" y="-24" width="14" height="4" rx="2" fill="#9aa6c4"/>'
           f'<animateTransform attributeName="transform" type="rotate" values="10 0 -22;-25 0 -22;10 0 -22" dur="1.1s" begin="{delay}" repeatCount="indefinite"/></g>')
    return (f'<g transform="translate({x} {y}) scale({sc} 1)">'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -2;0 0" dur=".7s" begin="{delay}" repeatCount="indefinite"/>'
            f'<rect x="-6" y="-12" width="5" height="12" rx="2" fill="#123a8c"/><rect x="1" y="-12" width="5" height="12" rx="2" fill="#123a8c"/>'
            f'<rect x="-8" y="-30" width="16" height="19" rx="5" fill="#2f7dff"/><rect x="-8" y="-23" width="16" height="3" fill="#f6d000"/>'
            f'<circle cx="0" cy="-37" r="7" fill="#f1c27d"/><path d="M-9 -38a9 9 0 0 1 18 0z" fill="#f6d000"/><rect x="-10" y="-39" width="20" height="3" rx="1.5" fill="#e0b800"/>'
            f'<circle cx="3" cy="-36" r="1.2" fill="#222"/>{arm}</g></g>')

def drop(content,y0,begin,dur='0.7s'):
    # block drops from above and stays until loop restarts (loop 8s)
    return (f'<g opacity="0">{content}'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.06;.92;1" dur="8s" begin="{begin}" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 {y0};0 0;0 0" keyTimes="0;.08;1" dur="8s" begin="{begin}" repeatCount="indefinite"/></g>')

web = ('<svg viewBox="0 0 400 320" style="width:100%;max-width:440px;overflow:visible">'
 '<defs><linearGradient id="wg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1b3d"/><stop offset="1" stop-color="#070b17"/></linearGradient></defs>'
 # crane
 '<path d="M330 300V40h-150" stroke="#f6d000" stroke-width="6" fill="none"/><path d="M330 40l-20-24h-110" stroke="#f6d000" stroke-width="3" fill="none"/><path d="M322 300h30" stroke="#9aa6c4" stroke-width="6"/>'
 '<g><line x1="230" y1="40" x2="230" y2="70" stroke="#9aa6c4" stroke-width="2"><animate attributeName="y2" values="60;110;60" dur="2s" repeatCount="indefinite"/></line>'
 '<g><path d="M224 70h12v6a6 6 0 0 1-12 0z" fill="#9aa6c4"/><rect x="212" y="80" width="36" height="14" rx="3" fill="#4fe3c1"/>'
 '<animateTransform attributeName="transform" type="translate" values="0 -10;0 40;0 -10" dur="2s" repeatCount="indefinite"/></g></g>'
 # browser frame
 '<rect x="40" y="80" width="250" height="190" rx="14" fill="url(#wg)" stroke="#4fe3c1" stroke-width="3"/><path d="M40 104h250" stroke="#4fe3c1" stroke-width="2"/>'
 '<circle cx="56" cy="92" r="4" fill="#f6d000"/><circle cx="70" cy="92" r="4" fill="#2f7dff"/><circle cx="84" cy="92" r="4" fill="#fff"/>'
 '<rect x="100" y="86" width="150" height="12" rx="6" fill="#0a1328" stroke="#22305a"/><text x="110" y="95.5" font-size="8" fill="#9aa6c4" font-family="Inter,sans-serif">votresite.com</text>'
 + drop('<rect x="56" y="116" width="218" height="22" rx="5" fill="#2f7dff"/><rect x="64" y="123" width="40" height="8" rx="4" fill="#fff"/>',-90,'0s')
 + drop('<rect x="56" y="148" width="100" height="70" rx="8" fill="#123a8c"/><circle cx="82" cy="170" r="9" fill="#f6d000"/><path d="M60 212l30-26 20 16 16-12 26 22z" fill="#4fe3c1"/>',-130,'1s')
 + drop('<rect x="168" y="150" width="104" height="7" rx="3.5" fill="#f4f6fb"/><rect x="168" y="164" width="90" height="6" rx="3" fill="#9aa6c4"/><rect x="168" y="176" width="96" height="6" rx="3" fill="#9aa6c4"/><rect x="168" y="188" width="70" height="6" rx="3" fill="#9aa6c4"/>',-140,'2s')
 + drop('<rect x="168" y="202" width="64" height="16" rx="8" fill="#f6d000"/><text x="178" y="213" font-size="8" font-weight="700" fill="#0a0a0a" font-family="Inter,sans-serif">Contact</text>',-160,'3s')
 + drop('<rect x="56" y="230" width="218" height="26" rx="6" fill="#0d1530" stroke="#22305a"/><rect x="66" y="240" width="60" height="6" rx="3" fill="#4fe3c1"/><rect x="200" y="240" width="64" height="6" rx="3" fill="#9aa6c4"/>',-180,'4s')
 # ground + workers
 + '<path d="M10 300h380" stroke="#22305a" stroke-width="2"/>'
 + '<rect x="96" y="284" width="26" height="16" rx="3" fill="#123a8c" stroke="#2f7dff"/><rect x="100" y="276" width="18" height="10" rx="2" fill="#4fe3c1"/>'
 + worker(80,300,False,'hammer','0s') + worker(150,300,True,'push','.3s')
 + '<g><text x="196" y="296" font-size="11" font-weight="700" fill="#f6d000" font-family="Inter,sans-serif">EN CONSTRUCTION</text><animate attributeName="opacity" values="1;.35;1" dur="1.4s" repeatCount="indefinite"/></g>'
 + '</svg>')

def gear(cx,cy,r,teeth,col,dur,rev=False):
    import math
    pts=[]
    for i in range(teeth*2):
        a=math.pi*2*i/(teeth*2); rr=r if i%2==0 else r*0.8
        pts.append(f'{cx+math.cos(a)*rr:.1f},{cy+math.sin(a)*rr:.1f}')
    rot = f'360 {cx} {cy}' if not rev else f'-360 {cx} {cy}'
    return (f'<g><polygon points="{" ".join(pts)}" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="{r*0.35:.1f}" fill="#070b17"/>'
            f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{rot}" dur="{dur}" repeatCount="indefinite"/></g>')

lines=''
for i,(w,c) in enumerate([(90,'#4fe3c1'),(120,'#9b8cff'),(70,'#f6d000'),(110,'#9aa6c4'),(60,'#4fe3c1'),(100,'#9b8cff')]):
    y=118+i*16; x=196+(14 if i in (1,2,4) else 0)
    lines+=(f'<rect x="{x}" y="{y}" height="7" rx="3.5" fill="{c}" width="0">'
            f'<animate attributeName="width" values="0;0;{w};{w};0" keyTimes="0;{i*0.1:.2f};{i*0.1+0.12:.2f};.92;1" dur="7s" repeatCount="indefinite"/></rect>')
code = ('<svg viewBox="0 0 400 320" style="width:100%;max-width:440px;overflow:visible">'
 '<rect x="182" y="70" width="196" height="150" rx="12" fill="#0a1328" stroke="#9b8cff" stroke-width="3"/><path d="M182 94h196" stroke="#9b8cff" stroke-width="2"/>'
 '<circle cx="196" cy="82" r="4" fill="#f6d000"/><circle cx="210" cy="82" r="4" fill="#2f7dff"/><circle cx="224" cy="82" r="4" fill="#fff"/>'
 '<text x="196" y="108" font-size="8" fill="#9aa6c4" font-family="monospace">app.js</text>'
 + lines +
 '<g><rect x="196" y="214" width="6" height="2" fill="#fff"/><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></g>'
 + gear(90,150,46,10,'#9b8cff','6s') + gear(150,206,30,8,'#4fe3c1','4s',True) + gear(58,232,24,7,'#f6d000','3.4s',True)
 + '<path d="M10 300h380" stroke="#22305a" stroke-width="2"/>'
 # conveyor
 '<rect x="190" y="262" width="190" height="14" rx="7" fill="#123a8c"/><circle cx="200" cy="269" r="5" fill="#9aa6c4"/><circle cx="370" cy="269" r="5" fill="#9aa6c4"/>'
 '<g><rect x="0" y="244" width="18" height="18" rx="5" fill="#4fe3c1"/><rect x="40" y="244" width="18" height="18" rx="5" fill="#9b8cff"/><rect x="80" y="244" width="18" height="18" rx="5" fill="#f6d000"/>'
 '<animateTransform attributeName="transform" type="translate" values="196 0;300 0" dur="3s" repeatCount="indefinite"/></g>'
 + worker(112,300,False,'push','0s') + worker(40,300,True,'hammer','.2s') + worker(330,262,True,'hammer','.5s')
 + '</svg>')

bubble=lambda x,y,w,txt,col,tc,begin: (f'<g opacity="0"><rect x="{x}" y="{y}" width="{w}" height="22" rx="11" fill="{col}"/><text x="{x+11}" y="{y+15}" font-size="10" font-weight="600" fill="{tc}" font-family="Inter,sans-serif">{txt}</text>'
  f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{begin:.2f};{begin+0.04:.2f};.94;1" dur="9s" repeatCount="indefinite"/>'
  f'<animateTransform attributeName="transform" type="translate" values="0 8;0 8;0 0;0 0" keyTimes="0;{begin:.2f};{begin+0.05:.2f};1" dur="9s" repeatCount="indefinite"/></g>')
bot = ('<svg viewBox="0 0 400 320" style="width:100%;max-width:440px;overflow:visible">'
 # kiosk
 '<rect x="150" y="40" width="140" height="210" rx="16" fill="#0a1328" stroke="#f6d000" stroke-width="3"/><rect x="160" y="52" width="120" height="170" rx="10" fill="#070b17"/>'
 '<rect x="205" y="250" width="30" height="40" fill="#22305a"/><rect x="180" y="288" width="80" height="10" rx="5" fill="#22305a"/>'
 + bubble(166,62,96,'Bonjour ! 👋','#4fe3c1','#05210f',.02)
 + bubble(176,92,92,'Hello! ','#2f7dff','#fff',.14)
 + bubble(166,122,98,'¡Hola! ','#f6d000','#0a0a0a',.26)
 + bubble(176,152,92,'Olá ! ','#9b8cff','#fff',.38)
 + '<g opacity="0"><circle cx="190" cy="198" r="4" fill="#9aa6c4"><animate attributeName="cy" values="198;193;198" dur=".6s" repeatCount="indefinite"/></circle><circle cx="204" cy="198" r="4" fill="#9aa6c4"><animate attributeName="cy" values="198;193;198" dur=".6s" begin=".15s" repeatCount="indefinite"/></circle><circle cx="218" cy="198" r="4" fill="#9aa6c4"><animate attributeName="cy" values="198;193;198" dur=".6s" begin=".3s" repeatCount="indefinite"/></circle>'
 '<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.5;.52;.9;1" dur="9s" repeatCount="indefinite"/></g>'
 # robot
 '<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="2.4s" repeatCount="indefinite"/>'
 '<rect x="40" y="150" width="76" height="60" rx="18" fill="#0d1530" stroke="#4fe3c1" stroke-width="3"/><circle cx="64" cy="178" r="7" fill="#f6d000"><animate attributeName="r" values="7;7;1;7" keyTimes="0;.9;.95;1" dur="3s" repeatCount="indefinite"/></circle><circle cx="92" cy="178" r="7" fill="#f6d000"><animate attributeName="r" values="7;7;1;7" keyTimes="0;.9;.95;1" dur="3s" repeatCount="indefinite"/></circle>'
 '<path d="M66 196q12 8 24 0" stroke="#4fe3c1" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M78 150v-16" stroke="#fff" stroke-width="3"/><circle cx="78" cy="130" r="6" fill="#2f7dff"><animate attributeName="fill" values="#2f7dff;#4fe3c1;#2f7dff" dur="1.2s" repeatCount="indefinite"/></circle>'
 '<rect x="52" y="214" width="52" height="40" rx="10" fill="#0d1530" stroke="#4fe3c1" stroke-width="3"/>'
 '<g><path d="M116 222l22-18" stroke="#4fe3c1" stroke-width="6" stroke-linecap="round"/><circle cx="140" cy="202" r="6" fill="#4fe3c1"/><animateTransform attributeName="transform" type="rotate" values="0 116 222;-25 116 222;0 116 222" dur="1s" repeatCount="indefinite"/></g></g>'
 '<path d="M10 300h380" stroke="#22305a" stroke-width="2"/>'
 # visitor
 '<g transform="translate(340 300)"><circle cx="0" cy="-58" r="10" fill="#c68642"/><rect x="-11" y="-46" width="22" height="30" rx="7" fill="#9b8cff"/><rect x="-9" y="-16" width="7" height="16" rx="3" fill="#22305a"/><rect x="2" y="-16" width="7" height="16" rx="3" fill="#22305a"/><rect x="-26" y="-40" width="14" height="22" rx="3" fill="#0a1328" stroke="#f6d000"/></g>'
 + '</svg>')

import re
for rid,svg in [('salle-web',web),('salle-logiciels',code),('salle-assistants',bot)]:
    i=s.index("{id:'"+rid+"'"); j=s.index("vis:'",i); k=s.index("',\n",j)
    s=s[:j]+"vis:'"+svg.replace("'","\\'")+s[k:]
open(p,'w',encoding='utf-8').write(s); print('ok')
html='''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Scènes animées 360°FWI</title>
<style>body{margin:0;background:#04060c;color:#f4f6fb;font:16px Inter,system-ui,sans-serif;padding:20px}h2{font-size:18px;margin:28px 0 8px}.c{max-width:460px;margin:auto;background:#070b17;border:1px solid rgba(120,160,255,.18);border-radius:18px;padding:14px}</style></head><body>
<h1 style="font-size:20px">Aperçu des 3 scènes animées</h1>
<h2>Salle Sites web : site en construction</h2><div class="c">'''+web+'''</div>
<h2>Salle Logiciels : l'atelier</h2><div class="c">'''+code+'''</div>
<h2>Salle Assistants IA : la borne qui répond</h2><div class="c">'''+bot+'''</div></body></html>'''
open('/home/claude/scenes-360fwi.html','w',encoding='utf-8').write(html)
