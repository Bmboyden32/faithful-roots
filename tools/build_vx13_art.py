#!/usr/bin/env python3
"""Original lightweight illustrative textures and vector ornaments. No external imagery.
Requires Pillow, numpy and scipy. Deterministic output for VX.1.3.
"""
from pathlib import Path
import math, random
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
OUT=Path(__file__).resolve().parents[1]/'assets/visuals/vx13';OUT.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(1327)

def noise(w,h,sx,sy=None):
    sy=sy or sx
    a=rng.normal(size=(max(2,math.ceil(h/sy)),max(2,math.ceil(w/sx))))
    a=Image.fromarray(a.astype('float32')).resize((w,h),Image.Resampling.BICUBIC)
    b=np.asarray(a);return (b-b.mean())/(b.std()+.001)

def texture(name,base,w,h,kind):
    y,x=np.mgrid[0:h,0:w];n=noise(w,h,160)+.45*noise(w,h,38)+.24*noise(w,h,8);fine=rng.normal(size=(h,w));v=n*2.1+fine*1.1
    if kind=='wood':
        # Fine, uneven growth rings, with local knot distortions and no repeated tile.
        phase=y*.17+noise(w,h,180,45)*1.15+np.sin(x*.008)*.9
        for kx,ky,amount in [(w*.24,h*.29,1.2),(w*.77,h*.77,.85)]:
            dist=((x-kx)/(w*.17))**2+((y-ky)/(h*.15))**2;phase+=amount*3*np.exp(-dist)
        v+=np.sin(phase)*2.8+np.maximum(0,np.cos(phase*2.9))**6*-4+noise(w,h,105,2)*1.4
    elif kind=='linen':
        # Slubs and fine alternating fibres instead of graph-paper lines.
        p=x*1.33+noise(w,h,27,60)*.8;q=y*1.65+noise(w,h,70,18)*.8
        v+=np.sin(p)*2.1+np.cos(q)*1.4+np.sin(p)*np.cos(q)*1.8+noise(w,h,1,18)*1.2+noise(w,h,24,1)*1.0
    elif kind=='stone':
        phase=(x*.011+y*.026)+noise(w,h,95)*1.0
        v-=np.exp(-((np.sin(phase*1.5))/.11)**2)*3.5;v+=noise(w,h,2)*1.4
    elif kind=='clay':
        v+=noise(w,h,4)*2.2;v-=np.maximum(fine-1.6,0)*6
    elif kind=='pigment':v+=noise(w,h,12)*1.9+noise(w,h,2)*1.5
    elif kind=='ceramic':
        v+=2*np.sin((x+y)*.008)+noise(w,h,3)*.8
    else:v+=noise(w,h,3)*1.6
    out=np.clip(np.array(base,dtype=float)[None,None,:]+v[:,:,None]*np.array([1.1,1,.8]),0,255).astype('uint8')
    Image.fromarray(out).save(OUT/(name+'.webp'),quality=88,method=5)

spec={'milk':((250,244,224),(232,214,160),'ceramic'),'garden':((244,242,218),(25,58,40),'paper'),'royal':((231,219,191),(61,25,43),'stone'),'cedar':((208,174,121),(31,55,42),'wood'),'clay':((204,153,115),(67,39,29),'clay'),'linen':((242,233,208),(28,39,73),'linen'),'manuscript':((245,233,202),(24,44,83),'pigment')}
for name,(card,world,kind) in spec.items():
    texture(name+'-card',card,640,300,kind)
    texture(name+'-world',world,1600,900,kind)
# Corner designs are drawn in a 60x60 coordinate space. World motifs remain fixed-sized via CSS.
def path(d,stroke='#8b6639',width=1,fill='none',extra=''):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def leaf(x,y,angle,c,fill):return f'<g transform="translate({x} {y}) rotate({angle})">'+path('M0 0 Q-7 -7 0 -18 Q7 -7 0 0',c,.8,fill)+path('M0 -1V-15',c,.55)+'</g>'
def circle(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def botanical(c,fill,wheat=False):
    s=path('M3 56 Q14 30 52 5',c,1.45)
    for i in range(6):
        x=7+i*7.5;y=51-i*8
        if wheat:
            s+=leaf(x,y,-45,c,fill)+leaf(x,y,75,c,fill)
        else:s+=leaf(x,y,-42-i*3,c,fill)+leaf(x+2,y-2,79,c,fill)
    s+=leaf(49,9,42,c,fill)
    return s

def cedar(c,fill):
    r=random.Random(321);s=path('M3 57 Q18 33 54 5','#8b6c43',1.25)
    for i in range(7):
        x=8+i*6.6;y=50-i*6.7
        for side in [-1,1]:
            ex=x+side*10;ey=y-10
            s+=path(f'M{x} {y} Q{(x+ex)/2} {y-3} {ex} {ey}',c,.9)
            for j in range(7):
                t=j/7;bx=x+(ex-x)*t;by=y+(ey-y)*t
                angle=-math.pi/2+side*(.25+j*.09)
                length=r.uniform(5,9)
                s+=path(f'M{bx:.1f} {by:.1f} l{math.cos(angle)*length:.1f} {math.sin(angle)*length:.1f}',[c,fill][j%2],.72)
    return s

def manuscript(c,fill):
    s=path('M3 56V4H57 M7 47V8H47',c,1.1)+path('M9 45 C31 43 11 14 33 12 S45 30 30 29 C17 28 24 17 34 20 M10 35 Q24 23 42 7',c,1.35)
    for x,y,a in [(12,35,28),(19,20,-35),(32,15,65),(41,9,85),(9,46,30)]:s+=leaf(x,y,a,c,fill)
    for x,y in [(16,9),(25,32),(47,15)]:
        for a in range(0,360,72):s+=f'<ellipse cx="{x}" cy="{y-3}" rx="1.9" ry="3" fill="{fill}" stroke="{c}" stroke-width=".6" transform="rotate({a} {x} {y})"/>'
        s+=circle(x,y,1.5,c)
    return s

def royal(c,fill):
    s=path('M3 57V3H57 M7 51V7H51 M11 40V11H40',c,1.2)
    for i in range(3):
        a=14+i*8;s+=path(f'M{a} 7l4 4 -4 4 -4 -4z',c,.9,fill)+path(f'M7 {a}l4 4 4 -4 -4 -4z',c,.9,fill)
    s+=path('M11 36 Q14 20 35 12 Q26 32 11 36Z',c,1,fill)+path('M11 36L33 14 M15 29L15 20 M21 24L30 24',c,.7)
    return s

def linen(c,fill):
    s=path('M4 55V4H55 M8 55V8H55',c,1.0)
    for i in range(11):
        a=9+i*4;s+=path(f'M4 {a}l4 -2 M{a} 4l-2 4',fill,1.2)
    for x,y in [(17,17),(30,10),(10,30)]:
        s+=path(f'M{x} {y-6}l6 6 -6 6 -6 -6z',c,.9,fill)+path(f'M{x-3} {y}h6 M{x} {y-3}v6',c,.8)
    return s

def clay(c,fill):
    s=path('M4 54 Q3 19 17 8 Q32 2 54 4',c,1.4)+path('M8 45 Q8 20 22 12 Q35 7 45 8',c,.7)
    for x,y in [(11,30),(18,17),(33,9)]:s+=path(f'M{x} {y}l7 2 -5 5z',c,.8,fill)
    s+=path('M11 50Q14 29 30 20 M20 28l-7 -5 M26 23l-1 -7',c,.8)
    return s

def milk(c,fill):
    s=botanical(c,fill,True)
    for x,y in [(13,10),(22,5),(22,15)]:
        pts=' '.join(f'{x+4.8*math.cos(i*math.pi/3):.2f},{y+4.8*math.sin(i*math.pi/3):.2f}' for i in range(6));s+=f'<polygon points="{pts}" fill="none" stroke="{c}" stroke-width=".7" opacity=".85"/>'
    return s

def star(c,fill):
    s=path('M5 52L12 37 28 33 35 16 53 8',c,.8)
    for x,y,r in [(5,52,1.3),(12,37,2),(28,33,1),(35,16,2),(53,8,1.5)]:s+=circle(x,y,r,fill)
    s+=path('M8 8v10 M3 13h10 M38 43v8 M34 47h8',c,.8)
    return s
func={'milk':milk,'garden':botanical,'royal':royal,'cedar':cedar,'clay':clay,'linen':linen,'manuscript':manuscript,'stars':star}
colors={'milk':('#9a681e','#b99143'),'garden':('#617847','#9eae72'),'royal':('#8e5c25','#b79250'),'cedar':('#486537','#728648'),'clay':('#84513a','#aa704d'),'linen':('#886032','#755080'),'manuscript':('#9a7129','#a43e49'),'stars':('#9aabc8','#efce86')}
for name,f in func.items():
    c,fill=colors[name]
    for variant,cc,ff in [('corner',c,fill),('gold-corner','#e5c88d','#cfad73')]:
        s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60">{f(cc,ff)}</svg>';(OUT/f'{name}-{variant}.svg').write_text(s)
    # Four corner designs at constant relative size on cards; selected arches use bottom pair only.
    for variant,cc,ff in [('ornament',c,fill),('selected','#e5c88d','#cfad73')]:
        g=f(cc,ff); placements=[(5,5,1,1),(315,5,-1,1),(5,155,1,-1),(315,155,-1,-1)] if variant=='ornament' else [(5,155,1,-1),(315,155,-1,-1)]
        ss=''.join(f'<g transform="translate({x} {y}) scale({sx*.72} {sy*.72})">{g}</g>' for x,y,sx,sy in placements)
        (OUT/f'{name}-{variant}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 160" preserveAspectRatio="none">{ss}</svg>')
# An understated woodcut-style Promised Land landscape on the lower canvas edge.
r=random.Random(118);s=[]
for i,(fill,op,base) in enumerate([('#b3a16e',.28,177),('#aab082',.38,195),('#768552',.36,219)]):
    d=f'M0 260V{base} Q110 {base-65} 230 {base-8} T490 {base-15} T750 {base-20} T1020 {base-8} T1280 {base-10} T1600 {base-15} V260Z';s.append(path(d,'none',0,fill,f'opacity="{op}"'))
for x in range(0,1601,22):
    y=234+r.randrange(-9,10);s.append(path(f'M{x} 260Q{x+5} {y+10} {x+13} {y}', '#817c43',.8,'none','opacity=".34"'))
for x in [48,97,1490,1540]:
    y=224;s.append(f'<g transform="translate({x} {y}) scale(.9)">'+botanical('#817b44','#b59b52',True)+'</g>')
(OUT/'milk-landscape.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 260" preserveAspectRatio="none">'+''.join(s)+'</svg>')
# Garden foliage: original engraving; side margins only, no leaves behind the central tree.
s=[];r=random.Random(813)
for side in [0,1]:
 for i in range(9):
    y=50+i*85+r.randrange(-25,25);x=15+r.randrange(0,35);a=r.randrange(-32,30);sc=r.uniform(1.6,2.5)
    transform=f'translate({x} {y}) rotate({a}) scale({sc})' if side==0 else f'translate({1600-x} {y}) scale(-1 1) rotate({a}) scale({sc})'
    s.append(f'<g transform="{transform}" opacity=".22">'+botanical('#adba83','#6b8b56')+'</g>')
(OUT/'garden-foliage.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="none">'+''.join(s)+'</svg>')

# Mirror each corner in the opposite diagonal, preserving its aspect ratio.
for name in func:
    for kind in ['corner','gold-corner']:
        original=(OUT/f'{name}-{kind}.svg').read_text()
        inner=original.split('>',1)[1].rsplit('</svg>',1)[0]
        (OUT/f'{name}-{kind}-opposite.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60"><g transform="rotate(180 30 30)">'+inner+'</g></svg>')

# More natural, irregular landscape silhouettes and etched contours; avoid repeating waves.
from scipy.interpolate import PchipInterpolator
r=random.Random(734)
W,H=1600,260
xs=np.arange(0,W+1,80)
heights=[np.array([155,145,118,98,112,151,162,151,145,132,125,136,110,92,106,135,152,148,125,140,156]),np.array([185,174,172,154,162,188,192,178,159,168,180,197,183,167,158,163,179,193,184,168,176]),np.array([221,211,203,217,235,228,219,216,225,233,219,211,209,224,239,223,214,226,231,217,210])]
curves=[];xx=np.arange(0,W+1,5)
for i,h in enumerate(heights):curves.append(PchipInterpolator(xs,h)(xx))
s=[]
for i,(fill,op) in enumerate([('#b39e6a',.35),('#9da66e',.45),('#78894f',.42)]):
 yy=curves[i];d='M0 260L'+' '.join(f'{a:.0f},{b:.1f}' for a,b in zip(xx,yy))+'L1600 260Z';s.append(path(d,'none',0,fill,f'opacity="{op}"'))
 for j in range(3):
  y2=yy+4+j*5+np.sin(xx*.013+j)*1.3;d='M'+' L'.join(f'{a:.0f},{b:.1f}' for a,b in zip(xx,y2));s.append(path(d,['#927d4f','#76834f','#667546'][i],.7,'none','opacity=".20"'))
# Short individual hatch marks and rows following the terrain rather than tiled wallpaper.
for i in range(210):
 x=r.randrange(0,W);idx=x//5; y=curves[-1][idx]+r.uniform(6,35);ln=r.uniform(5,18)
 if y<255:s.append(path(f'M{x:.0f} {y:.1f} q{ln/3:.1f} {-ln/4:.1f} {ln:.1f} {-ln/2:.1f}','#687346',.7,'none','opacity=".28"'))
# Small etched olive trees set back in the field, with varied outlines.
for x in [132,183,257,1352,1417,1490]:
 y=float(curves[1][x//5])+12;scale=r.uniform(.65,1.1)
 s.append(f'<g transform="translate({x} {y}) scale({scale})" opacity=".48">'+path('M0 8Q-1 -4 2 -14 M1 -3L-9 -12 M1 -6L11 -17','#71684c',1.5)+path('M-19 -13 Q-23 -24 -12 -27 Q-14 -36 1 -32 Q9 -39 16 -30 Q28 -29 24 -18 Q27 -10 13 -9 Q4 -3 -5 -10 Q-15 -7 -19 -13Z','#71834c',.7,'#8b9b63')+path('M-15 -22l9 -5 M2 -29l8 4 M6 -17l10 -4 M-12 -13l6 -5','#677b47',.8)+'</g>')
(OUT/'milk-landscape.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 260" preserveAspectRatio="none">'+''.join(s)+'</svg>')
# Garden: flowing attached vines with variable leaves, angled veins and two distinct branch silhouettes.
r=random.Random(719);s=[]
for right in [False,True]:
    g=path('M19 910 C96 745 16 580 82 427 S18 130 45 -20','#b2bd88',2.8,'none','opacity=".30"')
    for j in range(22):
        y=22+j*41;x=40+23*math.sin(y*.012)+r.uniform(-8,8)
        direction=1 if j%2 else -1; ex=x+direction*r.uniform(32,82);ey=y-r.uniform(18,46)
        g+=path(f'M{x:.1f} {y} Q{(x+ex)/2:.1f} {y-9} {ex:.1f} {ey:.1f}','#a4b780',1.3,'none','opacity=".31"')
        for k in range(2):
            lx=ex-direction*k*17;ly=ey+k*10;angle=direction*(45+r.randrange(-18,25));sc=r.uniform(1.1,2.1)
            g+=f'<g transform="translate({lx:.1f} {ly:.1f}) rotate({angle}) scale({sc:.2f})" opacity=".36">'+path('M0 0 Q-11 -9 -5 -23 Q11 -19 8 -8 Q4 -2 0 0','#a7b981',.65,'#6d8e55')+path('M0 0 Q1 -11 -5 -23 M0 -9l-5 -4 M0 -12l5 -4','#b5c28e',.48)+'</g>'
    s.append(f'<g transform="'+('translate(1600 0) scale(-1 1)' if right else 'translate(0 0)')+'">'+g+'</g>')
(OUT/'garden-foliage.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="none">'+''.join(s)+'</svg>')
# Royal architectural margin, embroidered linen margin, and engraved earthen root details.
for n in ['royal','linen','clay','manuscript']:
    s=[]
    for right in [False,True]:
        g=[];transform='translate(1600 0) scale(-1 1)' if right else 'translate(0 0)'
        if n=='royal':
            g.extend([path('M17 50V850 M31 50V850 M14 50H55 M14 850H55 M34 70V830','#d2a965',1.4,'none','opacity=".23"'),path('M21 40H57L67 54H14Z M14 846H67L57 860H21Z','#d2a965',1,'#b18b50','opacity=".18"')])
            for y in range(100,830,118):g.append(path(f'M30 {y}l12 -18 12 18 -12 18Z M37 {y}l5 -8 5 8 -5 8Z','#e3bd7a',1.1,'none','opacity=".26"'))
        elif n=='linen':
            for x,c in [(14,'#d7b66d'),(20,'#8f608e'),(26,'#af4d55'),(32,'#d7b66d')]:g.append(path(f'M{x} 36V864',c,1.7,'none','opacity=".48"'))
            for y in range(65,850,44):g.append(path(f'M17 {y}l8 -13 8 13 -8 13Z M21 {y}l4 -6 4 6 -4 6Z','#d7b66d',1.2,'none','opacity=".38"'))
        elif n=='clay':
            for j in range(6):
                y=900-j*62;g.append(path(f'M-10 {y+30} C60 {y-30} 31 {y-110} {104+j*13} {y-150} M26 {y-15}Q55 {y-25} 74 {y-80}','#cba16f',1.2,'none','opacity=".20"'))
        else:
            g.append(path('M15 28V872 M21 42V858','#c9a34e',1.2,'none','opacity=".31"'))
            for y in range(90,850,110):g.append(f'<g transform="translate(24 {y}) scale(.9)" opacity=".34">'+manuscript('#c9a34e','#a43e49')+'</g>')
        s.append(f'<g transform="{transform}">'+''.join(g)+'</g>')
    (OUT/f'{n}-margin.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="none">'+''.join(s)+'</svg>')
