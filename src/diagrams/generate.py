# Génère les schémas SVG du guide. Usage : python3 src/diagrams/generate.py
# (écrase les SVG : modifier ici puis relancer, ou retoucher un SVG sans relancer).
import os
OUT = os.path.dirname(os.path.abspath(__file__))

NAVY, BLUE, TEAL, GREY = '#0b1720', '#4BB9EA', '#11977c', '#94a3b8'
STYLE = f'''  <defs>
    <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="{NAVY}"/>
    </marker>
    <style>
      .box{{fill:#ffffff;stroke:{NAVY};stroke-width:1.4}}
      .ours{{fill:#f2f8fb;stroke:{BLUE};stroke-width:1.4;stroke-dasharray:6 4}}
      .atem{{fill:#f1f5f9;stroke:{NAVY};stroke-width:2}}
      .pc{{fill:#e8f6fd;stroke:{BLUE};stroke-width:2}}
      .cloud{{fill:#e7f5f1;stroke:{TEAL};stroke-width:2}}
      .inner{{fill:#ffffff;stroke:{GREY};stroke-width:1.1}}
      .group{{fill:none;stroke:{GREY};stroke-width:1.3;stroke-dasharray:5 4}}
      .port{{fill:{NAVY}}}
      .off{{fill:#cbd5e1}}
      .t{{fill:{NAVY};text-anchor:middle;font-weight:700}}
      .s{{fill:#475569;font-size:11px;text-anchor:middle}}
      .w{{fill:#ffffff;text-anchor:middle;font-size:10px;font-weight:700}}
      .wo{{fill:#64748b;text-anchor:middle;font-size:10px;font-weight:700}}
      .g{{fill:#64748b;font-size:11px;font-weight:700;letter-spacing:.5px}}
      .l{{fill:#334155;font-size:10.5px}}
      .v{{stroke:{NAVY};stroke-width:1.7;fill:none;marker-end:url(#a)}}
      .au{{stroke:{TEAL};stroke-width:1.8;fill:none;stroke-dasharray:6 4;marker-end:url(#a)}}
      .net{{stroke:{BLUE};stroke-width:1.8;fill:none;stroke-dasharray:2 4;marker-end:url(#a)}}
    </style>
  </defs>
'''

def svg(name, w, h, body):
    with open(f'{OUT}/{name}', 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
                f'font-family="Helvetica, Arial, sans-serif" font-size="13">\n{STYLE}{body}</svg>\n')

def box(x, y, w, h, title, lines=(), cls='box', size=13):
    o = f'  <rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>\n'
    cx = x + w / 2
    ty = y + h / 2 - len(lines) * 7 + 4
    if title:
        o += f'  <text class="t" x="{cx}" y="{ty}" font-size="{size}">{title}</text>\n'
    for i, l in enumerate(lines):
        o += f'  <text class="s" x="{cx}" y="{ty + 15 + i * 14}">{l}</text>\n'
    return o

def path(d, cls='v', both=False):
    extra = ' style="marker-start:url(#a)"' if both else ''
    return f'  <path class="{cls}" d="{d}"{extra}/>\n'

def txt(x, y, s, cls='l'):
    return f'  <text class="{cls}" x="{x}" y="{y}">{s}</text>\n'

def legend(x, y, items):
    o = ''
    for i, (cls, lab) in enumerate(items):
        xx = x + i * 95
        o += f'  <line class="{cls}" x1="{xx}" y1="{y}" x2="{xx + 30}" y2="{y}" style="marker-end:none"/>\n'
        o += txt(xx + 36, y + 4, lab)
    return o

# ---------- Branchements : notre matériel / ce que fournit le lieu ----------
b = ''
# Notre matériel (à apporter)
b += f'  <rect class="ours" x="10" y="105" width="780" height="200" rx="12"/>\n'
b += txt(24, 123, 'NOTRE MATÉRIEL (À APPORTER)', 'g')
# Fourni par le lieu : rangée du haut
b += txt(20, 20, 'FOURNI PAR LE LIEU', 'g')
b += box(20, 30, 150, 50, 'Source vidéo', ['sortie HDMI (caméra, PC)'])
b += box(190, 30, 150, 50, 'Son de la salle', ['sortie ligne console / micro'])
b += box(560, 30, 220, 50, 'Internet', ['prise Ethernet, UDP sortant'], cls='cloud')
# ATEM, face arrière
b += f'  <rect class="atem" x="20" y="135" width="440" height="90" rx="10"/>\n'
b += txt(32, 153, 'ATEM MINI PRO : FACE ARRIÈRE', 'g')
ports = [('12 V', 52, True), ('ETHERNET', 112, False), ('USB-C', 172, True), ('HDMI OUT', 232, False),
         ('HDMI 1', 292, True), ('2', 332, False), ('3', 357, False), ('4', 382, False),
         ('MIC 1', 422, True)]
for lab, x, used in ports:
    wdt = 20 if lab in ('2', '3', '4') else 50
    b += f'  <rect class="{"port" if used else "off"}" x="{x - wdt / 2}" y="175" width="{wdt}" height="30" rx="4"/>\n'
    b += f'  <text class="{"w" if used else "wo"}" x="{x}" y="194">{lab}</text>\n'
b += path('M95 80 V92 H292 V175') + txt(298, 128, 'HDMI')
b += path('M265 80 V99 H422 V175', 'au') + txt(428, 128, 'jack 3,5')
# PC LinTO
b += box(510, 135, 270, 90, 'PC LinTO', ['LinTO Live', 'caméra + micro « Blackmagic Design »'], cls='pc', size=15)
b += path('M172 205 V258 H540 V225') + txt(200, 252, 'USB-C (câble USB 3) : image + son')
b += path('M670 80 V135', 'net', both=True)
b += box(585, 245, 120, 45, 'Casque', ['retour audio'], size=12)
b += path('M645 225 V245', 'au')
# Fourni par le lieu : rangée du bas
b += txt(20, 334, 'FOURNI PAR LE LIEU', 'g')
b += box(20, 342, 130, 46, 'Prise secteur', ['+ notre multiprise'], size=12)
b += f'  <path d="M52 342 V205" stroke="{GREY}" stroke-width="1.7" fill="none"/>\n'
b += box(630, 342, 150, 46, 'Vidéoprojecteur', ['entrée HDMI'], size=12)
b += path('M750 225 V342') + txt(756, 325, 'HDMI')
b += legend(20, 420, [('v', 'vidéo'), ('au', 'audio'), ('net', 'réseau')])
svg('branchements.svg', 800, 435, b)

# ---------- Logiciels : LinTO Live (boîte noire) ----------
b = ''
b += box(10, 110, 150, 60, 'ATEM', ['image + son (USB-C)'], cls='atem')
b += box(250, 80, 260, 120, 'LinTO Live', ['PC LinTO'], cls='pc', size=17)
b += box(250, 0 + 5, 260, 45, 'LinTO', ['transcription, traductions'], cls='cloud')
b += path('M160 140 H250')
b += path('M340 80 V50', 'au') + txt(300, 70, 'son')
b += path('M420 50 V80', 'net') + txt(426, 70, 'sous-titres')
outs = ['Vidéoprojecteur', 'Enregistrement / diffusion', 'Caméra virtuelle (visio)']
for i, t_ in enumerate(outs):
    y = 85 + i * 40
    b += box(590, y, 200, 30, t_, size=11.5)
    b += path(f'M510 {140 + (i - 1) * 25} H550 V{y + 15} H590')
b += legend(10, 230, [('v', 'vidéo'), ('au', 'son'), ('net', 'sous-titres')])
svg('logiciel-linto-live.svg', 800, 245, b)

# ---------- Logiciels : secours OBS ----------
b = ''
b += box(10, 260, 130, 60, 'ATEM', ['USB-C'], cls='atem')
b += f'  <rect class="group" x="160" y="20" width="410" height="330" rx="12"/>\n' + txt(174, 38, 'PC LINTO', 'g')
b += box(180, 50, 370, 70, 'Chrome', ['page publique de la session LinTO'], cls='pc')
b += f'  <rect class="box" x="180" y="150" width="370" height="185" rx="8"/>\n'
b += f'  <text class="t" x="365" y="170">OBS Studio</text>\n'
b += box(195, 185, 160, 60, 'Capture fenêtre', ['Chrome, recadrée'], cls='inner', size=12)
b += box(195, 260, 160, 60, 'Image + son', ['de l\'ATEM'], cls='inner', size=12)
outs = [(195, 'Streaming SRT'), (240, 'Projecteur'), (285, 'Enregistrement')]
for y, t in outs:
    b += box(395, y, 140, 34, t, cls='inner', size=11.5)
b += f'  <path d="M355 215 H375 V302 M355 290 H375" stroke="{GREY}" stroke-width="1.5" fill="none"/>\n'
for y, _ in outs:
    b += path(f'M375 {y + 17} H395')
b += path('M140 290 H195')
b += path('M275 120 V185') + txt(281, 140, 'capture')
b += box(610, 50, 180, 70, 'LinTO Studio', ['session du jour'], cls='cloud', size=15)
b += path('M535 212 H585 V100 H610', 'au') + txt(590, 160, 'son')
b += path('M610 70 H550', 'net')
b += box(610, 240, 180, 34, 'Vidéoprojecteur', size=12)
b += box(610, 285, 180, 34, 'Fichier MKV', size=12)
b += path('M535 257 H610') + path('M535 302 H610')
b += legend(10, 380, [('v', 'image'), ('au', 'son'), ('net', 'sous-titres')])
svg('logiciel-secours.svg', 800, 395, b)
print('ok')
