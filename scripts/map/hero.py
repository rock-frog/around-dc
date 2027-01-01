import sys
p=sys.argv[1];h=open(p).read()
old_css=".band{background:var(--red);color:#fff;padding:20px 16px 0}"
new_css=(".band{position:relative;overflow:hidden;color:#fff;padding:26px 16px 0;background:linear-gradient(180deg,#0f1c38 0%,#24376a 45%,#7d5a8c 72%,#e0927a calc(100% - 48px),#0c1730 calc(100% - 48px))}.band nav{margin-top:64px}"
".band .wrap{position:relative;z-index:1}.band h1{text-shadow:0 2px 12px rgba(0,0,0,.35)}"
".sky{position:absolute;left:0;right:0;bottom:47px;width:100%;height:118px;overflow:visible;z-index:0;pointer-events:none}"
".sky .s{fill:#0c1730}.sky .w{fill:#ffe6a8}.sky .st{fill:#fff;opacity:.8}.sky .bl{fill:#f4b6c9}"
"nav a{text-shadow:0 1px 4px rgba(0,0,0,.5)}nav a[aria-current=page]{text-shadow:none}")
assert h.count(old_css)==1;h=h.replace(old_css,new_css)
h=h.replace(".rbtn{background:#fff;color:#8c0a20;",".rbtn{background:#fff;color:#14233f;")
# columns for Lincoln Memorial
cols=''.join(f'<rect class="s" x="{52+i*11}" y="118" width="5" height="26"/>' for i in range(9))
# capitol windows
wins=''.join(f'<rect class="w" x="{x}" y="128" width="3" height="5" opacity=".7"/>' for x in list(range(548,600,9))+list(range(668,720,9)))
stars=''.join(f'<circle class="st" cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in [(30,20,1),(120,8,1.2),(210,30,.8),(300,14,1),(470,22,1.1),(520,6,.8),(650,18,1),(720,34,.8),(780,10,1.2),(-150,24,1),(-300,12,.9),(900,22,1),(1050,12,.9)])
blossom=''.join(f'<circle class="bl" cx="{x}" cy="{y}" r="{r}" opacity=".85"/>' for x,y,r in [(-40,132,9),(-22,124,8),(-6,134,7),(812,130,9),(830,122,8),(848,133,7),(-120,136,7),(930,136,7)])
svg=('<svg class="sky" viewBox="0 0 800 160" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false">'
 +stars+
 # tree line and ground, extended past both sides
 '<path class="s" d="M-2000 160V146Q-1950 136-1900 146T-1800 146T-1700 146T-1600 146T-1500 146T-1400 146T-1300 146T-1200 146T-1100 146T-1000 146T-900 146T-800 146T-700 146T-600 146T-500 146T-400 146T-300 146T-200 146T-100 146T0 146T100 146T200 146T300 146T400 146T500 146T600 146T700 146T800 146T900 146T1000 146T1100 146T1200 146T1300 146T1400 146T1500 146T1600 146T1700 146T1800 146T1900 146T2000 146T2100 146T2200 146T2300 146T2400 146T2500 146T2600 146T2700 146T2800 146V160Z"/>'
 # Lincoln Memorial
 '<path class="s" d="M38 146h120v-4H38zM44 142h108v-3H44zM46 118h104v-6H46zM50 112h96v-5H50z"/>'+cols+
 # Washington Monument
 '<path class="s" d="M391 146 395 24 400 12 405 24 409 146Z"/>'
 # reflecting pool glint
 '<rect x="190" y="150" width="180" height="2" fill="#e0927a" opacity=".55"/><rect x="430" y="150" width="90" height="2" fill="#e0927a" opacity=".45"/>'
 # Capitol: wings, center, drum, dome, lantern, statue
 '<path class="s" d="M540 146V126h64v-6h8v6h48v-6h8v6h64v20Z"/>'
 '<path class="s" d="M610 126V112h70v14Z"/>'
 '<path class="s" d="M618 112V100h54v12Z"/>'
 '<path class="s" d="M622 100Q624 70 645 66Q666 70 668 100Z"/>'
 '<path class="s" d="M640 66V56h10v10Z"/><path class="s" d="M643 56 645 48 647 56Z"/>'
 +wins+'</svg>')
old_hdr='<header class="band"><div class="wrap">'
assert h.count(old_hdr)==1;h=h.replace(old_hdr,'<header class="band">'+svg+'<div class="wrap">')
open(p,'w').write(h)
