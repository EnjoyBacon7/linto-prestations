# Génère les schémas branchements-*.svg et logiciel-*.svg (les autres SVG sont écrits à la main).
# Usage : python3 src/diagrams/generate.py  (écrase ces SVG : modifier ici, ou directement le SVG sans relancer)
import os
OUT=os.path.dirname(os.path.abspath(__file__))
STYLE='''  <defs>
    <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#334155"/>
    </marker>
    <style>
      .box{fill:#f8fafc;stroke:#334155;stroke-width:1.4}
      .key{fill:#e0ecff;stroke:#1d4ed8;stroke-width:2}
      .linto{fill:#fff4e5;stroke:#c2410c;stroke-width:2}
      .cloud{fill:#ecfdf5;stroke:#047857;stroke-width:1.6}
      .group{fill:none;stroke:#94a3b8;stroke-width:1.4;stroke-dasharray:5 4}
      .port{fill:#1e293b;stroke:#0f172a}
      .inner{fill:#ffffff;stroke:#64748b;stroke-width:1.1}
      .t{fill:#0f172a;text-anchor:middle}
      .w{fill:#ffffff;text-anchor:middle;font-size:10px;font-weight:700}
      .b{font-weight:700}
      .s{fill:#475569;font-size:11px;text-anchor:middle}
      .g{fill:#64748b;font-size:11px;font-weight:700}
      .l{fill:#334155;font-size:10.5px}
      .lm{fill:#334155;font-size:10.5px;text-anchor:middle}
      .v{stroke:#334155;stroke-width:1.6;fill:none;marker-end:url(#a)}
      .au{stroke:#b45309;stroke-width:1.6;fill:none;stroke-dasharray:6 4;marker-end:url(#a)}
      .net{stroke:#047857;stroke-width:1.6;fill:none;stroke-dasharray:2 4;marker-end:url(#a)}
      .ctl{stroke:#7c3aed;stroke-width:1.4;fill:none;stroke-dasharray:1 3;marker-end:url(#a);marker-start:url(#a)}
      .pw{stroke:#64748b;stroke-width:1.6;fill:none}
    </style>
  </defs>
'''
def svg(name,w,h,body):
    open(f'{OUT}/{name}','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Helvetica, Arial, sans-serif" font-size="13">\n{STYLE}{body}</svg>\n')
def box(x,y,w,h,title,lines=(),cls='box',rx=8,tsize=13):
    o=f'  <rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>\n'
    cx=x+w/2; n=len(lines); ty=y+h/2-(n*14)/2+4 if n else y+h/2+4
    if title: o+=f'  <text class="t b" x="{cx}" y="{ty}" font-size="{tsize}">{title}</text>\n'
    for i,l in enumerate(lines): o+=f'  <text class="s" x="{cx}" y="{ty+15+i*14}">{l}</text>\n'
    return o
def path(d,cls='v'): return f'  <path class="{cls}" d="{d}"/>\n'
def txt(x,y,s,cls='l'): return f'  <text class="{cls}" x="{x}" y="{y}">{s}</text>\n'
def legend(x,y,items):
    o=''
    for i,(cls,lab) in enumerate(items):
        yy=y+i*18
        o+=f'  <line class="{cls}" x1="{x}" y1="{yy}" x2="{x+34}" y2="{yy}" style="marker-end:none;marker-start:none"/>\n'+txt(x+40,yy+4,lab)
    return o


# ---------- 1. ATEM rear panel ----------
def panel(name, variant):
    W,H=800,470
    b=''
    b+=f'  <rect class="key" x="15" y="190" width="770" height="96" rx="10"/>\n'
    b+=txt(28,208,'ATEM Mini Pro : face arrière','g')
    ports=[('12 V',50),('ETHERNET',135),('USB-C',220),('HDMI OUT',305),('HDMI 1',380),('HDMI 2',455),('HDMI 3',530),('HDMI 4',605),('MIC 1',675),('MIC 2',748)]
    P={}
    for lab,x in ports:
        b+=f'  <rect class="port" x="{x-30}" y="222" width="60" height="34" rx="4"/>\n'
        b+=f'  <text class="w" x="{x}" y="243">{lab}</text>\n'
        P[lab]=x
    ins=[('HDMI 1','Caméra 1',['plan large']),('HDMI 2','Caméra 2',['facultative']),('HDMI 3','PC orateur',['diapositives'])]
    if variant=='nominal': ins.append(('HDMI 4','Libre',['visio, 2e PC']))
    else: ins.append(('HDMI 4','PC secours',['sous-titres']))
    ins+= [('MIC 1','Console',['sortie ligne']),('MIC 2','Micro',['direct'])]
    for port,t,l in ins:
        x=P[port]; c='linto' if (variant=='b' and port=='HDMI 4') else 'box'
        b+=box(x-35,40,70,56,t,l,cls=c,tsize=11.5)
        cls='au' if port.startswith('MIC') else 'v'
        b+=path(f'M{x} 96 V222',cls)
        b+=txt(x+4,165,'jack 3,5' if port.startswith('MIC') else 'HDMI')
    pc='PC LinTO' if variant=='nominal' else 'PC secours'
    outs=[('12 V','Secteur',['bloc 12 V'],'pw',''),
          ('ETHERNET','Réseau',['facultatif'],'net','RJ45'),
          ('USB-C',pc,['webcam :','image + son'] if variant=='nominal' else ['son du','programme'],'v','USB-C 3')]
    if variant=='nominal': outs.append(('HDMI OUT','Écran régie',['Multiview','(bouton M/V)'],'v','HDMI'))
    else: outs.append(('HDMI OUT','Projecteur',['programme','(bouton PGM)'],'v','HDMI'))
    for port,t,l,cls,cab in outs:
        x=P[port]; c='linto' if t.startswith('PC') else 'box'
        b+=box(x-40,345,80,70,t,l,cls=c,tsize=11.5)
        if cls=='pw': b+=path(f'M{x} 345 V256','pw')
        elif cls=='net': b+=f'  <path class="net" d="M{x} 256 V345" style="marker-start:url(#a)"/>\n'
        else: b+=path(f'M{x} 256 V345',cls)
        if cab: b+=txt(x+4,305,cab)
    if variant=='nominal':
        notes=['Le vidéoprojecteur se branche sur le PC LinTO,','pas sur l\'ATEM (voir les prises du PC LinTO).','USB-C pris par la webcam : pas','d\'enregistrement sur disque par l\'ATEM.']
    else:
        notes=['HDMI OUT passe en programme (PGM) vers le','vidéoprojecteur : plus de Multiview.','HDMI 4 reçoit la page des sous-titres,','incrustée par l\'Upstream Key (DVE).']
    for i,n in enumerate(notes): b+=txt(375,352+i*16,n)
    b+=legend(375,428,[('v','vidéo'),('au','audio')])+legend(500,428,[('net','réseau'),('pw','alimentation')])
    svg(name,W,H,b)
panel('branchements-atem.svg','nominal')
panel('branchements-atem-secours-b.svg','b')

# ---------- 2. PC LinTO hub ----------
b=''
b+=box(290,150,220,120,'PC LinTO',['Mac Apple Silicon','ou Ubuntu 24.04+','sur secteur'],cls='linto',tsize=15)
items=[
 (20,30,190,60,'ATEM Mini Pro',['sortie USB-C (webcam)'],'M210 60 H250 V180 H290','v',['USB-C ↔ USB-C/A, câble USB 3'],30,112,'key'),
 (20,330,190,60,'Vidéoprojecteur',['entrée HDMI de la salle'],'M290 240 H250 V360 H210','v',['HDMI (ou adaptateur USB-C → HDMI)','2e écran : fenêtre de sortie, plein écran'],30,296,'box'),
 (590,30,190,60,'Réseau filaire',['ou routeur 4G/5G'],'M590 60 H550 V180 H510','net',['RJ45 (adaptateur USB-C si besoin)'],560,112,'cloud'),
 (590,330,190,60,'Casque fermé',['retour audio'],'M510 240 H550 V360 H590','au',['jack 3,5 ou USB'],560,312,'box'),
 (305,350,190,56,'Secteur',['chargeur du PC'],'M400 350 V270','pw',[],0,0,'box'),
]
for x,y,w,h,t,l,d,cls,lab,lx,ly,bc in items:
    b+=box(x,y,w,h,t,l,cls=bc)
    if cls=='net': b+=f'  <path class="net" d="{d}" style="marker-start:url(#a)"/>\n'
    else: b+=path(d,cls)
    for i,ll in enumerate(lab): b+=txt(lx,ly+i*14,ll)
b+=legend(600,415,[('v','vidéo'),('au','audio')])+legend(690,415,[('net','réseau'),('pw','alim.')])
svg('branchements-pc.svg',800,455,b)

def dests(rows):
    o=''
    for y,t in rows: o+=box(610,y,160,40,t,[],tsize=12)
    return o

# ---------- 3. Software nominal ----------
b=''
b+=box(10,216,150,80,'ATEM Mini Pro',['« Blackmagic Design »','caméra + micro'],cls='key')
b+=f'  <rect class="group" x="180" y="20" width="390" height="445" rx="12"/>\n'+txt(194,38,'PC LINTO','g')
b+=box(200,50,350,118,'LinTO Live (application)',['connexion, sessions, réglages, transcription à l\'écran','réception des sous-titres + lissage','serveur local de la bande de sous-titres','pilotage d\'OBS (obs-websocket)','relais de diffusion (la clé ne passe jamais par OBS)'],cls='linto')
b+=f'  <rect class="box" x="200" y="200" width="350" height="250" rx="8"/>\n  <text class="t b" x="375" y="220">OBS Studio embarqué (invisible)</text>\n'
b+=box(207,232,96,50,'Caméra + son',['Blackmagic'],cls='inner',tsize=11)
b+=box(311,232,96,50,'Sous-titres',['navigateur intégré'],cls='inner',tsize=11)
b+=box(207,302,200,120,'Scène programme',['1920×1080','image de l\'ATEM','+ bande de sous-titres','+ QR code, filigrane'],cls='inner',tsize=11.5)
b+=path('M255 282 V302')+path('M359 282 V302')
outs=[(232,'Envoi SRT','son → LinTO'),(282,'Projecteur','fenêtre de sortie'),(332,'Enregistrement','MKV ou diffusion'),(382,'Caméra virtuelle','webcam OBS')]
b+=path('M407 362 H415','pw')+path('M415 252 V402','pw')
for y,t,sub in outs:
    b+=box(425,y,115,42,t,[sub],cls='inner',tsize=11)
    b+=path(f'M415 {y+21} H425')
b+=path('M160 256 H207')+txt(166,248,'USB')
b+=box(600,20,190,170,'LinTO',['studio.linto.ai','','session (point SRT)','transcription','traductions','sous-titres en direct','page publique (QR)'],cls='cloud',tsize=15)
b+=path('M540 253 H585 V150 H600','au')
b+=path('M600 90 H550','net')+txt(554,82,'sous-titres')
b+=path('M359 168 V232','net')+txt(365,195,'WebSocket local')
b+=f'  <path class="ctl" d="M255 168 V200"/>\n'+txt(261,189,'pilotage')
b+=dests([(283,'Vidéoprojecteur'),(333,'MKV / YouTube…'),(383,'Zoom / Teams / Visio'),(433,'Téléphones du public')])
b+=path('M540 303 H610')+path('M540 353 H610')+path('M540 403 H610')
b+=path('M780 190 V453 H770','net')
b+=legend(20,340,[('v','image'),('au','son'),('net','réseau / données'),('ctl','commande')])
svg('logiciel-nominal.svg',800,475,b)

# ---------- 4. Software secours A ----------
b=''
b+=f'  <rect class="group" x="180" y="20" width="390" height="430" rx="12"/>\n'+txt(194,38,'PC LINTO OU PC DE SECOURS','g')
b+=box(200,50,350,110,'Google Chrome',['page publique de la session','fenêtre dédiée, jamais réduite','police agrandie'],cls='inner')
b+=f'  <rect class="box" x="200" y="190" width="350" height="245" rx="8"/>\n  <text class="t b" x="375" y="210">OBS Studio (installé à part)</text>\n'
ins=[(225,'Capture fenêtre','Chrome, recadrée'),(285,'Bande','rectangle noir ~60 %'),(345,'Capture vidéo + son','Blackmagic')]
for y,t,sub in ins:
    b+=box(207,y,118,48,t,[sub],cls='inner',tsize=11)
    b+=path(f'M325 {y+24} H335')
b+=box(335,225,80,168,'Scène',['« LinTO Live »','1920×1080'],cls='inner',tsize=11.5)
b+=path('M266 160 V225')+txt(272,180,'capture de fenêtre')
b+=box(10,345,150,80,'ATEM Mini Pro',['« Blackmagic Design »','caméra + micro'],cls='key')
b+=path('M160 369 H207')+txt(166,361,'USB')
outs=[(225,'Streaming SRT','son → LinTO'),(285,'Projecteur','plein écran'),(345,'Enregistrement','MKV')]
b+=path('M415 309 H422','pw')+path('M422 249 V369','pw')
for y,t,sub in outs:
    b+=box(430,y,110,48,t,[sub],cls='inner',tsize=11)
    b+=path(f'M422 {y+24} H430')
b+=box(600,20,190,170,'LinTO Studio',['','session préparée','(adresse SRT,','lien public)','transcription','traductions'],cls='cloud',tsize=15)
b+=path('M540 249 H585 V150 H600','au')
b+=path('M600 100 H550','net')+txt(554,92,'sous-titres')
b+=dests([(289,'Vidéoprojecteur'),(349,'Fichier MKV')])
b+=path('M540 309 H610')+path('M540 369 H610')
b+=legend(20,200,[('v','image'),('au','son'),('net','réseau / données')])
svg('logiciel-secours-a.svg',800,460,b)

# ---------- 5. Software secours B ----------
b=''
b+=f'  <rect class="group" x="15" y="20" width="330" height="300" rx="12"/>\n'+txt(29,38,'ORDINATEUR DE SECOURS','g')
b+=box(35,55,290,95,'Navigateur',['page publique de la session','plein écran sur l\'écran relié à l\'ATEM'],cls='inner')
b+=box(35,190,290,105,'Envoi du son',['LinTO Studio dans le navigateur','(micro Blackmagic Design)','ou OBS : streaming SRT'],cls='inner')
b+=f'  <rect class="key" x="420" y="140" width="200" height="180" rx="10"/>\n  <text class="t b" x="520" y="164" font-size="15">ATEM Mini Pro</text>\n'
b+=box(435,178,170,58,'Upstream Key DVE',['source HDMI 4, masque','ON AIR'],cls='inner',tsize=11.5)
b+=box(435,248,170,58,'Programme',['caméras / diapos','+ bande de sous-titres'],cls='inner',tsize=11.5)
b+=path('M520 236 V248')
b+=path('M325 120 H380 V207 H435')+txt(330,112,'HDMI → entrée 4')
b+=path('M435 290 H325','au')+txt(345,284,'USB-C : son')
b+=box(650,230,120,50,'Vidéoprojecteur',['HDMI OUT (PGM)'],tsize=12)
b+=path('M605 262 H650')
b+=box(650,300,120,50,'Diffusion ATEM',['Ethernet, ON AIR'],tsize=12)
b+=path('M605 285 H628 V325 H650')
b+=box(650,20,130,90,'LinTO Studio',['session préparée'],cls='cloud',tsize=14)
b+=path('M650 75 H325','net')+txt(560,67,'sous-titres')
b+=path('M180 295 V400 H785 V110','au')+txt(400,394,'son → LinTO (navigateur ou SRT)')
b+=legend(30,345,[('v','image'),('au','son'),('net','réseau / données')])
svg('logiciel-secours-b.svg',800,420,b)
print('ok')
