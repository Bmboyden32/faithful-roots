#!/usr/bin/env python3
"""Original hand-composed SVG ornaments for VX.1.4. Not archaeological reconstructions.
Shared geometry helpers only; the eight motif drawings are independent. No random ornament placement.
"""
from pathlib import Path
from math import sin,cos,pi
OUT=Path(__file__).resolve().parents[1]/'assets/visuals/vx14';OUT.mkdir(parents=True,exist_ok=True)
def svg(name,w,h,body,defs=''):
    (OUT/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{body}</svg>\n')
def path(d,fill='none',stroke='none',sw=1,extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def group(body,t='',extra=''):return f'<g transform="{t}" {extra}>{body}</g>'
def circ(x,y,r,fill,stroke='none',sw=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ellipse(x,y,rx,ry,fill,stroke='none',sw=1):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def rect(x,y,w,h,fill,stroke='none',sw=1,rx=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
GOLD='''<linearGradient id="gold" x1="0" y1="0" x2=".8" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#754719"/><stop offset=".23" stop-color="#edc568"/><stop offset=".36" stop-color="#fff0ad"/><stop offset=".52" stop-color="#aa7626"/><stop offset=".72" stop-color="#e7bd63"/><stop offset="1" stop-color="#855522"/></linearGradient><linearGradient id="silver" x2="1" y2="1"><stop stop-color="#61748e"/><stop offset=".35" stop-color="#e6f0ff"/><stop offset=".6" stop-color="#849bb8"/><stop offset="1" stop-color="#e0eaf5"/></linearGradient>'''
def star(x,y,r,col='url(#gold)',n=8):
    pts=[]
    for k in range(2*n):
        a=-pi/2+k*pi/n; q=r if k%2==0 else r*.26
        pts.append(f'{x+cos(a)*q:.2f},{y+sin(a)*q:.2f}')
    return f'<polygon points="{" ".join(pts)}" fill="{col}"/>'
def rosette(x,y,r,fill,stroke='#95612b',n=8):
    a=''.join(group(path(f'M{x} {y} Q{x-r*.62} {y-r*.42} {x} {y-r} Q{x+r*.62} {y-r*.42} {x} {y}Z',fill,stroke,.65),f'rotate({i*360/n} {x} {y})') for i in range(n))
    return a+circ(x,y,r*.25,'#f6db8b',stroke,.7)
def hexagon(x,y,r):
    pts=' '.join(f'{x+cos(pi/3*i)*r:.2f},{y+sin(pi/3*i)*r:.2f}' for i in range(6))
    return f'<polygon points="{pts}" fill="#d49a42" fill-opacity=".23" stroke="#8b541c" stroke-width="1.4"/><polygon points="{pts}" fill="none" stroke="#f7d88e" stroke-width=".5" transform="translate(.3 -.6)"/>'
def milk():
    return ''.join(hexagon(x,y,9.5) for x,y in [(11,11),(25.3,19.2),(11,27.4),(39.6,11),(25.3,2.8)])+circ(6,45,2,'#ad722d')+path('M4 51V5H52',stroke='#ad722d',sw=1.4)
def leaf(x,y,a,s=1,fill='#637f47'):
    b=path('M0 0 C-12 -8 -13 -23 0 -33 C13 -23 12 -8 0 0Z',fill,'#344c32',.65)+path('M0 -1V-30 M0 -9L-6 -17 M0 -14L6 -22 M0 -20L-4 -25',stroke='#d5d5a1',sw=.65)
    return group(b,f'translate({x} {y}) rotate({a}) scale({s})')
def garden():
    b=path('M4 52C4 30 17 12 52 4 M12 29Q25 30 31 20 M23 14Q21 7 18 5',stroke='#45613b',sw=2)
    b+=leaf(12,29,-65,.65)+leaf(19,17,40,.8,'#8b9c59')+leaf(33,9,73,.6)+leaf(8,41,-62,.58)
    b+=rosette(31,20,7,'#a84b57','#783943',5)+circ(48,6,2,'#d6b458')
    return b
def royal():
    b=path('M4 53V4H53 M8 48V8H48',stroke='#805226',sw=3)+path('M6 51V6H51',stroke='url(#gold)',sw=2)
    b+=rosette(20,20,12,'url(#gold)','#785022')+path('M34 9Q43 16 38 24Q31 22 34 9 M9 34Q16 43 24 38Q22 31 9 34', '#b18a49','#79512e',.8)
    b+=path('M11 49L20 40 24 44 15 53 M49 11L40 20 44 24 53 15','url(#gold)','#805226',.6)
    return b
def cedar():
    b=path('M5 52C14 38 26 23 49 6 M18 34Q8 24 7 17 M29 23Q33 13 31 5',stroke='#66462e',sw=2)
    # Needle rosettes clustered around short shoots, not evenly spaced combs.
    for x,y,a,s in [(12,41,-88,1),(19,32,-42,1.15),(26,26,33,1),(35,18,-35,.95),(44,10,65,.86),(7,18,-55,.75),(31,6,5,.65)]:
        spokes=''.join(path(f'M0 0Q{cos(k*pi/9)*5:.2f} {sin(k*pi/9)*5:.2f} {cos(k*pi/9)*11:.2f} {sin(k*pi/9)*11:.2f}',stroke=('#49694e' if k%2 else '#78917b'),sw=.85) for k in range(18))
        b+=group(spokes,f'translate({x} {y}) rotate({a}) scale({s})')
    b+=group(ellipse(0,0,6,10,'#aa8052','#65462c',.8)+''.join(path(f'M-5 {y}Q0 {y+5} 5 {y}',stroke='#67462f',sw=.8) for y in [-7,-3,1,5]),'translate(26 39) rotate(22)')
    return b
def clay():
    b=path('M5 49Q6 12 48 5 M9 43Q12 15 43 10',stroke='#8c4e32',sw=2)
    b+=path('M6 46Q15 31 31 21 M15 34L12 21 M22 28Q31 33 38 30 M29 23L29 12 M10 40L5 35',stroke='#8d4d31',sw=1.8)+path('M7 47Q16 32 32 22 M16 35L13 22 M23 29Q32 34 39 31',stroke='#e4b385',sw=.8)
    b+=circ(38,16,3,'#a3633e')+circ(45,9,1.7,'#bd8148')+path('M5 52L14 49 M48 4L52 6',stroke='#f0bc83',sw=1)
    return b
def linen():
    b=path('M4 54V4H54',stroke='#674278',sw=6)+path('M4 54V4H54',stroke='#d3ae55',sw=1.1,extra='stroke-dasharray="2 2"')
    b+=path('M9 49V9H49',stroke='#a62b3e',sw=2.4)
    # Almond blossoms and pomegranate-shaped embroidery, stylized not replicas.
    b+=path('M11 45Q10 18 44 11 M19 25L12 16 M29 17L34 29',stroke='#a77a31',sw=1.3)
    b+=rosette(13,16,7,'#f8e4c1','#aa7f36',5)+rosette(43,11,6,'#f1d7b3','#aa7f36',5)
    b+=path('M34 26L30 23 30 20 34 23 38 20 38 24Z','#d0a84c','#8e6125',.6)+path('M34 25C21 27 23 42 34 42C45 42 47 27 34 25Z','#a32d43','#6a345c',1)
    b+=''.join(path(f'M{28+i*2} 29Q{27+i*2} 35 {29+i*2} 40',stroke='#dd9a83',sw=.6,extra='stroke-dasharray="1 1"') for i in range(6))
    return b

def manuscript():
    b=path('M4 52V4H52 M7 49V7H49',stroke='url(#gold)',sw=2)
    b+=path('M8 49C8 34 40 35 28 17C20 4 9 13 17 22C24 30 40 9 51 8',stroke='#8c293c',sw=2.1)
    b+=path('M13 35C3 32 11 19 19 29C25 36 32 33 33 26C39 41 22 48 13 35Z','#183c73','#ad7b30',.7)
    b+=path('M28 18C32 3 48 11 40 17C35 21 34 26 34 30C27 28 23 23 28 18Z','#427452','#b88b38',.8)
    b+=path('M8 43C15 38 19 45 16 51L8 49Z','#a42d3d','#d7ad59',.8)
    b+=rosette(19,16,7,'url(#gold)','#8b4f24',6)+star(42,8,5)+star(7,47,3)+circ(44,24,2,'url(#gold)')+circ(33,46,1.8,'#9b303f')
    b+=path('M14 34Q22 39 29 32 M30 19Q36 15 39 14',stroke='#e9ca76',sw=.75)
    return b

def stars():
    b=path('M4 52V4H52 M7 41V7H41',stroke='url(#silver)',sw=1)
    b+=circ(18,18,12,'none','#98acc6',.6)+circ(18,18,9,'none','#d0dceb',.45)+star(18,18,11,'url(#silver)')+star(18,18,6,'url(#gold)',4)
    b+=path('M4 49Q10 38 19 37Q12 31 14 26 M49 4Q38 10 37 19Q31 12 26 14',stroke='#a8b9d1',sw=.9)
    b+=star(8,43,3.8,'url(#silver)',4)+star(43,8,3.8,'url(#silver)',4)+circ(32,6,1.2,'#ebd7a0')+circ(6,32,1.2,'#e5edf9')
    return b

motifs={'milk':milk(),'garden':garden(),'royal':royal(),'cedar':cedar(),'clay':clay(),'linen':linen(),'manuscript':manuscript(),'stars':stars()}
colors={'milk':'#a36b28','garden':'#557347','royal':'#95704a','cedar':'#916338','clay':'#a46239','linen':'#674278','manuscript':'#ae8332','stars':'#9bafcc'}
# The frames leave the entire central text-safe area empty. Ordinary and selected art are separate.
for name,m in motifs.items():
    c=colors[name];gold='url(#gold)';s=.84
    # Deliberately smaller motifs; top-left and bottom-right use the full design, others quieter.
    corner=lambda t:group(m,t)
    card=path('M10 5H390Q395 5 395 10V180Q395 185 390 185H10Q5 185 5 180V10Q5 5 10 5Z',stroke=c,sw=2)+path('M13 9H387Q391 9 391 13V177Q391 181 387 181H13Q9 181 9 177V13Q9 9 13 9Z',stroke=gold if name in ('royal','manuscript','linen','milk') else c,sw=.9)
    card+=corner('translate(7 7) scale(.8)')+corner('translate(393 183) rotate(180) scale(.8)')+corner('translate(393 7) scale(-.66 .66)')+corner('translate(7 183) scale(.66 -.66)')
    if name=='garden':card+=path('M45 8Q102 2 158 9 M243 181Q300 188 355 181',stroke='#617a4c',sw=1.2)+leaf(71,8,90,.27)+leaf(328,181,-90,.27)
    if name=='linen':card+=path('M49 9H351 M49 181H351',stroke='#a32638',sw=2,extra='stroke-dasharray="3 2"')+path('M49 13H351 M49 177H351',stroke='#be9747',sw=1.3,extra='stroke-dasharray="1 2"')
    if name=='manuscript':card+=path('M50 9H350 M50 181H350',stroke=gold,sw=2)+star(200,9,3.4)+star(200,181,3.4)
    # arch fits within the established rounded-top silhouette; trim is below crown where safe.
    arch=path('M9 177V89Q9 9 200 9Q391 9 391 89V177Q391 181 387 181H13Q9 181 9 177Z',stroke=c,sw=5)+path('M13 176V90Q13 15 200 15Q387 15 387 90V176Z',stroke=gold,sw=2.5)+path('M18 173V91Q18 20 200 20Q382 20 382 91V173Z',stroke=c,sw=1)
    arch+=corner('translate(12 176) scale(.8 -.8)')+corner('translate(388 176) rotate(180) scale(.8)')
    # Keep crown small to avoid name at top of existing footprint.
    if name=='stars':arch+=star(200,18,8,'url(#gold)',8)+star(184,22,3,'url(#silver)',4)+star(216,22,3,'url(#silver)',4)
    elif name in ('royal','manuscript','linen'):arch+=rosette(200,17,7,'url(#gold)','#845726',6)
    elif name=='milk':arch+=hexagon(200,16,5)
    else:arch+=circ(200,16,3,c)
    svg(name+'-card',400,190,card,GOLD);svg(name+'-arch',400,190,arch,GOLD);svg(name+'-corner',56,56,m,GOLD)
# Environmental panels: separately composed art, fixed aspect ratios, central content left clear.
# Crop-free side art is anchored to the edges by CSS rather than stretched across the canvas.
wheat=''
for x,y,a,h in [(15,226,-13,72),(32,244,5,100),(51,246,17,83),(75,247,-5,56),(92,248,14,69)]:
    stem=path(f'M0 0Q-6 {-h*.55} 0 {-h}',stroke='#9b7334',sw=1.4)
    for k in range(6):
        yy=-h+k*4.8
        stem+=path(f'M0 {yy+7}Q-12 {yy-1} -6 {yy-4}Q2 {yy} 0 {yy+7} M0 {yy+7}Q12 {yy-1} 6 {yy-4}Q-2 {yy} 0 {yy+7}', '#bd934e','#90692e',.5)
    wheat+=group(stem,f'translate({x} {y}) rotate({a})')
svg('milk-margin',110,250,wheat+path('M3 248Q46 234 106 249',stroke='#8c7538',sw=1),GOLD)
# Connected stems with foliage anchored at each branch junction, alternating leaf orientations.
g=path('M25 590Q34 567 45 542T57 491T41 438T30 384T47 315T61 257T46 198T29 147T26 91T33 35T35 13',stroke='#405e3a',sw=5)+path('M25 590Q34 567 45 542T57 491T41 438T30 384T47 315T61 257T46 198T29 147T26 91T33 35T35 13',stroke='#a2b06a',sw=1.1)
for x,y,ex,ey,a in [(45,542,92,512,65),(57,491,15,463,-58),(41,438,96,413,59),(30,384,7,350,-34),(47,315,98,286,66),(61,257,19,224,-54),(46,198,94,167,54),(29,147,7,114,-35),(26,91,76,62,50),(33,35,64,11,55)]:
    g+=path(f'M{x} {y}Q{(x+ex)/2:.1f} {y-8} {ex} {ey}',stroke='#79915c',sw=1.8)+leaf(ex,ey,a,.86,'#769556')+leaf((x+ex)/2,y-8,-a*.6,.48,'#a0b278')
g+=path('M45 542Q48 514 39 493 M41 438Q64 429 76 431 M47 315Q22 289 24 266 M46 198Q61 175 63 150',stroke='#78915c',sw=1.1)+leaf(39,493,-25,.47,'#839b60')+leaf(76,431,97,.42,'#5e8152')+leaf(24,266,-24,.47,'#9eac6f')+leaf(63,150,28,.43,'#88a26d')
g+=rosette(97,286,9,'#a6535b','#67413c',5)+rosette(19,224,8,'#d8c7a3','#9b8651',5)+rosette(76,62,7,'#a6535b','#67413c',5)
svg('garden-margin',120,600,g,GOLD)
# Royal relief: a solid architectural pilaster with fluted recesses and a carved palmette capital.
r=rect(18,65,78,474,'#715038','#af8855',1.8)+rect(25,69,64,466,'#a8865c','#422c28',2)+rect(31,75,52,454,'#96744e','#e3bc77',1)
for x in [40,52,64,76]:r+=rect(x,90,5,424,'#73543a','#b99261',.7,2)
for y in [63,539]:r+=rect(9,y-7,96,14,'#b29060','#4b3026',1.4)+rect(5,y-12,104,5,'#d0ac76','#805c38',.8)
r+=rosette(57,38,18,'url(#gold)','#735133')+path('M11 57Q57 36 103 57 M25 56Q24 32 11 23Q43 21 57 49Q71 21 103 23Q90 32 89 56', '#9e7949','#e0bb78',1.2)+rosette(57,562,16,'url(#gold)','#735133')
svg('royal-margin',114,600,r,GOLD)
# Cedar landscape: broad irregular horizontal crowns, short shoots and upright cones.
# The art sits along the edge rather than reproducing a claimed Biblical landscape.
c=path('M19 600Q32 478 26 330Q20 170 35 23L47 24Q37 176 43 334Q49 476 64 600Z','#654b34','#9a8057',1.4)
# Distant branches are broad, tiered cedar canopies, not generic conical pines.
for x,y,w,depth in [(39,65,88,28),(36,144,119,34),(34,225,131,38),(35,313,139,42),(39,410,131,42),(47,508,119,44)]:
    c+=path(f'M{x} {y+12}Q{x+w*.38} {y+6} {x+w} {y-4}',stroke='#796348',sw=3.6)
    d=f'M{x-11} {y+4}Q{x-12} {y-12} {x+6} {y-13}Q{x+12} {y-depth} {x+27} {y-depth+9}Q{x+39} {y-depth-5} {x+53} {y-depth+7}Q{x+69} {y-depth-2} {x+76} {y-depth+11}Q{x+w-8} {y-depth+4} {x+w} {y-7}Q{x+w+9} {y+2} {x+w-9} {y+6}Q{x+w*.72} {y+13} {x+w*.52} {y+9}Q{x+w*.29} {y+18} {x-11} {y+4}Z'
    c+=path(d,'#355943','#6a8161',1)
    for q,dy in [(.18,-11),(.39,-18),(.59,-14),(.81,-8)]:
        xx=x+w*q;yy=y+dy
        c+=path(f'M{xx-9} {yy+9}Q{xx} {yy+2} {xx+10} {yy-1}',stroke='#899d76',sw=.8)
        for k in range(9):
            a=k*pi/4; c+=path(f'M{xx} {yy}L{xx+cos(a)*6:.2f} {yy+sin(a)*6:.2f}',stroke='#91a48b',sw=.65)
    for q in [.26,.72]:
        xx=x+w*q; yy=y-18
        c+=ellipse(xx,yy,3,6,'#ad8757','#5f5738',.7)+path(f'M{xx-2} {yy-2}Q{xx} {yy} {xx+2} {yy-2} M{xx-2} {yy+1}Q{xx} {yy+3} {xx+2} {yy+1}',stroke='#715638',sw=.6)
svg('cedar-margin',200,600,c,GOLD)
# Exposed roots: a single origin at the edge and tapering connected branches
# spread downward through earth. Fine secondary roots join the primary curves.
r=path('M0 9Q27 16 35 45Q49 78 46 115L30 126Q34 73 0 53Z','#79503a','#a6794f',1.2)
branches=[('M34 81C43 160 8 230 30 330S51 479 9 598',10),('M39 110C77 153 89 214 104 291S95 416 139 485',8),('M22 251C50 287 78 339 79 393S61 517 92 589',5),('M67 165C101 170 128 196 148 233',4),('M102 288C127 310 136 360 140 401',3),('M33 346C8 376 10 421 4 458',4),('M79 393C100 414 106 439 107 465',2.5),('M36 472C16 499 22 528 21 555',2.4),('M126 457Q147 472 151 514',2.1)]
for d,w in branches:
    r+=path(d,stroke='#77513a',sw=w+2)+path(d,stroke='#bb8b5e',sw=w)+path(d,stroke='#deb282',sw=.7)
svg('clay-margin',155,600,r,GOLD)
# Textile margin: fabric strip, woven edge, alternating almond-blossom and pomegranate medallions.
l=rect(10,0,86,600,'#38284e','#b98d47',2)+rect(16,0,74,600,'#254477','#b79652',1)+rect(21,0,64,600,'#5b386e','#cfae64',.8)
for x in [13,19,87,93]:l+=path(f'M{x} 0V600',stroke='#e0bf72',sw=1.5,extra='stroke-dasharray="2 3"')
l+=path('M27 0V600 M79 0V600',stroke='#a42b3d',sw=3)
for y in [44,159,274,389,504]:
    l+=path(f'M53 {y-27}L75 {y} 53 {y+27} 31 {y}Z','#2b3b6b','#d4ac59',1.4)+rosette(53,y,14,'#e9d3aa','#bc954c',5)
for y in [102,217,332,447,562]:
    l+=group(path('M0 -18L-6 -24 -7 -29 0 -25 7 -29 6 -24Z','#e5c06a','#986934',.7)+path('M0 -18C-23 -17 -21 13 0 15C21 13 23 -17 0 -18Z','#a82d43','#d9af60',1.6)+''.join(path(f'M{x} -13Q{x*1.1} 0 {x*.65} 10',stroke='#e39c7f',sw=.9,extra='stroke-dasharray="2 2"') for x in [-10,-5,0,5,10]),f'translate(53 {y}) scale(.7)')
svg('linen-margin',106,600,l,GOLD)
# Continuous manuscript margin: flowing stems, painted leaves, burnished gold roundels.
m=path('M17 0V600 M23 0V600',stroke='url(#gold)',sw=2.8)+path('M35 0Q42 17 50 36T64 83T35 125T48 159T69 202T63 250T49 299T35 351T46 406T58 446T73 495T60 553T35 600',stroke='url(#gold)',sw=3.2)
for x,y,a,s in [(50,36,45,1),(64,83,-48,.9),(35,125,-65,.85),(48,159,55,1),(69,202,70,.95),(63,250,-70,.9),(49,299,65,1),(35,351,-55,.8),(46,406,65,.9),(58,446,-65,1),(73,495,55,.9),(60,553,-65,.9)]:
    m+=group(path('M0 0C-14 -5 -17 -21 0 -36C17 -23 15 -6 0 0Z','#95354a' if y%2 else '#396e54','#cda357',1.1)+path('M0 -1V-32 M0 -9L-7 -19 M0 -17L7 -24',stroke='#e8c675',sw=.8),f'translate({x} {y}) rotate({a}) scale({s})')
    m+=circ(x+8,y+9,2.2,'url(#gold)')
for x,y in [(60,60),(40,145),(72,232),(40,327),(60,420),(74,512)]:m+=rosette(x,y,7,'url(#gold)','#9d6531',6)+star(x+16,y+11,3.3)
svg('manuscript-margin',106,600,m,GOLD)
# A sparse celestial border, no constellation segments. Decorative rays never connect stars.
s=path('M12 0V600 M17 0V600',stroke='url(#silver)',sw=.9)
for x,y,r in [(39,24,13),(51,162,8),(35,298,11),(49,442,8),(38,575,13)]:
    s+=circ(x,y,r+5,'none','#7084a6',.65)+star(x,y,r,'url(#silver)')+star(x,y,r*.52,'url(#gold)',4)+circ(x,y,2.1,'#f8e9b6')
for x,y in [(65,52),(26,89),(53,228),(68,366),(27,405),(63,538)]:s+=star(x,y,3.2,'url(#silver)',4)
svg('stars-margin',84,600,s,GOLD)
# Low agricultural horizon with contour rows and irregular olive trees, a separate
# composition from the honeycomb relief. Central records remain above this band.
p=path('M0 116C140 57 257 75 400 100S680 44 840 75S1060 31 1200 78V200H0Z','#b9b284')+path('M0 147C135 105 200 81 322 115S545 139 686 106S978 89 1200 120V200H0Z','#a0a36d')+path('M0 174C192 133 300 153 447 174S682 126 818 143S1029 178 1200 152V200H0Z','#879456')
for d in ['M0 167Q150 125 300 155T590 166','M0 177Q150 135 300 165T590 176','M0 187Q150 145 300 175T590 186','M631 157Q770 119 936 150T1200 150','M628 166Q770 128 936 159T1200 159','M625 175Q770 137 936 168T1200 168','M622 184Q770 146 936 177T1200 177']:
    p+=path(d,stroke='#dbcb8a',sw=1.8,extra='opacity=".75"')
for x,y,s in [(83,125,.65),(121,118,.85),(167,112,.7),(1015,112,.72),(1068,113,1),(1112,119,.8)]:
    tree=path('M0 15Q-2 5 0 -11 M0 4L-10 -10 M0 0L11 -10',stroke='#756041',sw=2.7)+path('M-21 -10C-31 -28 -13 -36 -3 -30C4 -42 19 -34 20 -24C35 -19 23 -7 14 -8C7 1 -3 -3 -7 -7C-17 -2 -24 -4 -21 -10Z','#6d824d','#566942',.8)+path('M-18 -20Q-5 -33 8 -25T20 -18',stroke='#a8ab73',sw=1.4)
    p+=group(tree,f'translate({x} {y}) scale({s})')
svg('milk-horizon',1200,200,p)

# Build opposite edge variants from the corresponding full side compositions.
import re
for name in motifs:
    p=OUT/(name+'-margin.svg'); text=p.read_text()
    w=re.search(r'viewBox="0 0 (\d+) (\d+)"',text).group(1)
    text=text.replace('</defs>','</defs><g transform="translate('+w+' 0) scale(-1 1)">').replace('</svg>','</g></svg>')
    p.with_name(name+'-margin-right.svg').write_text(text)
