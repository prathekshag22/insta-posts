"""Theme 'riso': Swiss-grid risograph print look. Paper, muted cobalt/sky/coral/mustard, halftone dots, mono labels."""
import sys, json, os
F='file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/'
def ff(fam,file,w): return f"@font-face{{font-family:'{fam}';src:url('{F}{file}') format('woff2');font-weight:{w}}}"
FONTS=''.join([*[ff('SG',f'space-grotesk-latin-{w}-normal.woff2',w) for w in (400,500,600,700)],
 ff('SM','space-mono-latin-400-normal.woff2',400),ff('SM','space-mono-latin-700-normal.woff2',700),
 ff('IS','instrument-serif-latin-400-italic.woff2',400)])
INK='#1F2A44'
C={'cobalt':'#3A5F94','sky':'#A9C8DA','coral':'#E28A72','mustard':'#E6BE6A','sage':'#A9B79C'}
CSS=FONTS+r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{background:#F3EEE4;color:#1F2A44;font-family:'SG';position:relative}
.grain{position:absolute;inset:0;opacity:.32;mix-blend-mode:multiply;pointer-events:none;z-index:9;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .3  0 0 0 0 .3  0 0 0 0 .35  0 0 0 .5 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.dots{background-image:radial-gradient(circle,var(--dc) 2.6px,transparent 3px);background-size:13px 13px}
.art{position:absolute;z-index:1}
.wrap{position:absolute;inset:0;z-index:2;padding:72px 84px 0}
.bar{display:flex;justify-content:space-between;align-items:center;font-family:'SM';font-size:20px;letter-spacing:.06em;text-transform:uppercase;border-bottom:2.5px solid #1F2A44;padding-bottom:18px}
.bar b{font-weight:700;background:#1F2A44;color:#F3EEE4;padding:4px 12px;margin-right:12px}
.lab{font-family:'SM';font-size:22px;letter-spacing:.08em;text-transform:uppercase;margin-top:56px;color:var(--acd)}
h2{font-family:'SG';font-weight:700;font-size:86px;line-height:.98;letter-spacing:-.035em;margin-top:16px;max-width:600px;text-shadow:4px 3px 0 var(--mis)}
h2 i{font-family:'IS';font-style:italic;font-weight:400;letter-spacing:-.01em;text-shadow:none;color:var(--acd)}
.rows{margin-top:64px}
.row{display:grid;grid-template-columns:86px 1fr auto;column-gap:20px;align-items:start;padding:40px 0;border-top:1.5px solid #1F2A4440}
.row:last-child{border-bottom:1.5px solid #1F2A4440}
.idx{font-family:'SM';font-size:24px;color:var(--acd);padding-top:6px}
.row b{display:block;font-size:36px;font-weight:600;letter-spacing:-.015em;line-height:1.15}
.row span{display:block;font-size:27px;line-height:1.4;color:#4A5268;margin-top:6px}
.row code{font-family:'SM';font-size:22px;background:#1F2A440F;padding:1px 8px}
.tag{font-family:'SM';font-size:17px;text-transform:uppercase;letter-spacing:.06em;border:1.8px solid #1F2A44;border-radius:100px;padding:5px 14px;margin-top:8px;white-space:nowrap}
.tag.ga{background:var(--ac)}
.big{position:absolute;z-index:1;right:84px;top:150px;width:250px;height:250px;border-radius:50%;background:var(--ac);display:flex;align-items:center;justify-content:center}
.big .d{position:absolute;inset:0;border-radius:50%;transform:translate(16px,14px);--dc:#1F2A4440;z-index:-1}
.big span{font-family:'SG';font-weight:700;font-size:120px;letter-spacing:-.05em;color:#1F2A44}
.foot{position:absolute;z-index:3;left:84px;right:84px;bottom:58px;display:flex;justify-content:space-between;align-items:center;font-family:'SM';font-size:20px;text-transform:uppercase;letter-spacing:.06em;border-top:2.5px solid #1F2A44;padding-top:18px}
.foot .sw{display:flex;align-items:center;gap:10px}
.foot .sw i{display:inline-block;width:56px;height:2.5px;background:#1F2A44;position:relative}
.foot .sw i:after{content:'';position:absolute;right:-2px;top:-6px;border:7px solid transparent;border-left:12px solid #1F2A44}
"""
DARK={'#3A5F94':'#2E4C78','#A9C8DA':'#3A5F94','#E28A72':'#B4543B','#E6BE6A':'#8E6A1C','#A9B79C':'#5F7351'}
def shell(inner,i,n,spec,ac,mis,art=''):
    sw='<span class=sw>swipe <i></i></span>' if i<n else '<span>save ✦ share</span>'
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body style="--ac:{ac};--acd:{DARK[ac]};--mis:{mis}55">{art}
<div class=wrap><div class=bar><span><b>{spec.get("issue","")}</b>{spec["series"]}</span><span>{i:02d}/{n:02d}</span></div>{inner}</div>
<div class=foot><span>@{spec["handle"]}</span>{sw}</div><div class=grain></div></body></html>'''
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; S=spec['slides']; n=len(S)
order=['cobalt','coral','mustard','sky','sage']
for i,s in enumerate(S,1):
    ac=C[s.get('ac',order[(i-1)%len(order)])]; mis=C[order[(i+1)%len(order)]]
    if 'html' in s:
        inner=s['html']; art=s.get('art','')
    else:
        rows=''
        for k,it in enumerate(s['items'],1):
            tag=''
            if len(it)>2 and it[2]: tag=f'<div class="tag {"ga" if it[2].upper()=="GA" else ""}">{it[2]}</div>'
            rows+=f'<div class=row><div class=idx>{s["n"]}.{k}</div><div><b>{it[0]}</b><span>{it[1]}</span></div>{tag or "<div></div>"}</div>'
        inner=f'<div class=lab>§ {s["kicker"]}</div><h2>{s["title"]}</h2><div class=rows>{rows}</div>'
        art=f'<div class=big><div class="d dots"></div><span>{s["n"]}</span></div>'
    h=shell(inner,i,n,spec,ac,mis,art).replace('</style>',s.get('css','')+'</style>')
    open(f'{out}/s{i:02d}.html','w').write(h)
print(n)
