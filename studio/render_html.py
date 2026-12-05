import sys, json
import os
F='file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/'
def ff(fam,file,w,st='normal'): return f"@font-face{{font-family:'{fam}';src:url('{F}{file}') format('woff2');font-weight:{w};font-style:{st}}}"
FONTS=''.join([ff('IS','instrument-serif-latin-400-normal.woff2',400),ff('IS','instrument-serif-latin-400-italic.woff2',400,'italic'),
 *[ff('DM',f'dm-sans-latin-{w}-normal.woff2',w) for w in (400,500,600,700)],
 ff('Cav','caveat-latin-500-normal.woff2',500),ff('Cav','caveat-latin-700-normal.woff2',700)])
PAL={'sage':'#A9B79C','clay':'#D49A7A','blue':'#9DB0C2','ochre':'#DDBB7B','rose':'#D8AFA6'}
INK='#2A2825'
CSS=FONTS+r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{background:#F3EDE3;color:#2A2825;font-family:'DM';position:relative}
.grain{position:absolute;inset:0;opacity:.35;mix-blend-mode:multiply;pointer-events:none;z-index:5;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45  0 0 0 0 .4  0 0 0 0 .33  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.art{position:absolute;z-index:1}
.wrap{position:absolute;inset:0;padding:80px 90px 0;z-index:2;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;font-size:21px;letter-spacing:.18em;text-transform:uppercase;color:#7a7368;font-weight:500}
.kick{margin-top:70px;font-size:22px;letter-spacing:.2em;text-transform:uppercase;font-weight:600;color:var(--acd)}
h2{font-family:'IS';font-weight:400;font-size:96px;line-height:1;letter-spacing:-.01em;margin-top:18px;max-width:560px}
h2 i{font-style:italic;color:var(--acd)}
.items{margin-top:64px;border-top:1.5px solid #2A282533}
.it{display:flex;gap:30px;padding:42px 0;border-bottom:1.5px solid #2A282533}
.it svg{flex:none;width:44px;height:44px;margin-top:2px}
.it b{display:block;font-size:33px;font-weight:600;letter-spacing:-.01em}
.it span{display:block;font-size:26px;line-height:1.4;color:#5E584F;margin-top:6px}
.it code{font-family:'DM';font-weight:600;color:var(--acd)}
.note{position:absolute;z-index:3;font-family:'Cav';font-weight:700;font-size:40px;color:var(--acd);transform:rotate(-4deg)}
.foot{position:absolute;z-index:3;left:90px;right:90px;bottom:62px;display:flex;justify-content:space-between;align-items:center;font-size:21px;letter-spacing:.14em;text-transform:uppercase;color:#7a7368;font-weight:500}
.foot .sw{font-family:'IS';font-style:italic;text-transform:none;letter-spacing:0;font-size:30px;color:#2A2825}
"""
def chk(c): return f'<svg viewBox="0 0 44 44" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M5 9 C12 7 28 8 34 7 C35 15 34 28 35 35 C26 36 13 35 6 36 C5 27 6 16 5 9 Z" stroke="{INK}" stroke-width="2"/><path d="M11 21 C14 24 16 27 18 29 C22 20 30 10 41 3" stroke="{c}" stroke-width="4.2"/></svg>'
BLOBS=["M420 60 C560 20 700 120 690 270 C680 420 560 520 420 500 C280 480 170 400 180 260 C190 120 290 95 420 60 Z",
 "M380 40 C540 30 680 160 640 320 C600 470 430 540 300 470 C170 400 140 250 210 150 C260 80 300 45 380 40 Z",
 "M450 80 C600 100 690 230 640 370 C590 500 430 530 310 450 C190 370 200 210 290 130 C340 90 390 72 450 80 Z"]
def art(i,c,c2):
    b=BLOBS[i%3]
    return f'''<svg class=art style="right:-170px;top:-40px" width="760" height="620" viewBox="0 0 760 620"><path d="{b}" fill="{c}" opacity=".55"/><circle cx="{300+ (i*37)%200}" cy="{420-(i*23)%120}" r="70" fill="{c2}" opacity=".5"/><path d="M150 {470+(i*13)%60} C260 {420} 380 {560} 520 {470} S 700 420 760 480" stroke="{INK}" stroke-width="1.6" fill="none" opacity=".55"/></svg>'''
def shell(inner,i,n,spec,ac,ac2,artsvg):
    acd={'#A9B79C':'#5F7351','#D49A7A':'#A65A3A','#9DB0C2':'#4B6680','#DDBB7B':'#9A7428','#D8AFA6':'#9C5B50'}[ac]
    sw='swipe →' if i<n else 'save for later'
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body style="--ac:{ac};--acd:{acd}">{artsvg}
<div class=wrap><div class=top><span>{spec["series"]}</span><span>{i:02d} — {n:02d}</span></div>{inner}</div>
<div class=foot><span>@{spec["handle"]}</span><span class=sw>{sw}</span></div><div class=grain></div></body></html>'''
spec=json.load(open(sys.argv[1])); out=sys.argv[2]
S=spec['slides']; n=len(S); order=['sage','clay','blue','ochre','rose']
for i,s in enumerate(S,1):
    ac=PAL[s.get('ac',order[(i-1)%5])]; ac2=PAL[order[(i+1)%5]]
    acd_map={'#A9B79C':'#5F7351','#D49A7A':'#A65A3A','#9DB0C2':'#4B6680','#DDBB7B':'#9A7428','#D8AFA6':'#9C5B50'}
    if 'html' in s:
        inner=s['html']; a=s.get('art','')
    else:
        its=''.join(f'<div class=it>{chk(acd_map[ac])}<div><b>{t}</b><span>{d}</span></div></div>' for t,d in s['items'])
        inner=f'<div class=kick>Nº {s["n"]} · {s["kicker"]}</div><h2>{s["title"]}</h2><div class=items>{its}</div>'
        a=art(i,ac,ac2)+f'<div class=art style="right:120px;top:150px;font-family:IS;font-style:italic;font-size:230px;line-height:1;color:{INK};opacity:.88">{s["n"]}</div>'
        if s.get('note'): a+=f'<div class=note style="{s["note"][1]}">{s["note"][0]}</div>'
    h=shell(inner,i,n,spec,ac,ac2,a).replace('</style>',s.get('css','')+'</style>')
    open(f'{out}/s{i:02d}.html','w').write(h)
print(n)
