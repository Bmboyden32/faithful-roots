#!/usr/bin/env python3
"""Optional local browser regression; pip install playwright; python -m playwright install chromium.
Set CHROMIUM_EXECUTABLE to use an installed Chromium binary. Uses the actual page HTML, CSS, data and script bodies in an isolated browser fixture; network navigation is not tested.
"""
from pathlib import Path
import json, os, mimetypes, re
from urllib.parse import urlparse,unquote
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];data=json.loads((R/'app-data/explorer.json').read_text());rs={r['id']:r for r in data['relationships']};BASE='about:blank?person='
html=re.sub(r'<script[^>]*>.*?</script>','',(R/'explore.html').read_text(),flags=re.S);html=re.sub(r'<link[^>]*>','',html);html=html.replace('</head>','<style>'+(R/'styles/explorer.css').read_text()+'</style></head>')
code='window.fetch=async()=>new Response('+json.dumps(json.dumps(data,ensure_ascii=False))+',{headers:{"content-type":"application/json"}});\n'
for file,names in [('canvas-gestures.js',['attachCanvasGestures']),('family-layout.js',['layoutFamilies']),('kinship.js',['createKinship']),('family-tree.js',['createFamilyTree']),('explorer-settings.js',['initSettings']),('scripture-preview.js',['scriptureLink','initScripture'])]:
 src=(R/'src'/file).read_text();src=re.sub(r'^import .*?;\n','',src,flags=re.M).replace('export ','').replace('import.meta.url','"https://fixture.test/src/file.js"');code+='const {'+','.join(names)+'}=(()=>{'+src+'\nreturn {'+','.join(names)+'};})();\n'
src=(R/'src/explorer.js').read_text();src=re.sub(r'^import .*?;\n','',src,flags=re.M).replace('import.meta.url','"https://fixture.test/src/explorer.js"');code+=src
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE') or None,headless=True,args=['--no-sandbox']);ctx=b.new_context(viewport={'width':2560,'height':1080});p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 def loaded():p.wait_for_function("document.querySelector('#load-status').textContent.includes('2,003')",timeout=7000)
 def mount(id,view='tree'):
  p.goto('about:blank');p.evaluate('(u)=>history.replaceState(null,"",u)',BASE+id+'#'+view);p.set_content(html);p.add_script_tag(content=code);loaded()
 def setup(id,mode='focused',d='2'):
  mount(id);p.select_option('#tree-mode',mode);p.select_option('#tree-up',d);p.select_option('#tree-down',d)
 def nodes():return p.locator('.ft4-person').evaluate_all('(a)=>Object.fromEntries(a.map(e=>[e.dataset.person,{x:parseFloat(e.style.left),y:parseFloat(e.style.top),w:parseFloat(e.style.width),h:parseFloat(e.style.height)}]))')
 def paths():return p.locator('svg.ft-lines path').evaluate_all('(a)=>a.map(e=>({id:e.dataset.edge,group:e.dataset.familyRoute,d:e.getAttribute("d"),red:e.classList.contains("ft-highlight")}))')
 def select(id):p.locator(f'.ft4-person[data-person="{id}"]').evaluate('(e)=>e.click()')
 def options(q,query):p.fill('#'+q,query);return p.locator('#'+q+'-suggestions [role=option]')
 def pick(q,query,contains):options(q,query).filter(has_text=contains).first.click()
 home=(R/'index.html').read_text();assert './explore.html?person=adam#tree' in home and './explore.html#people' in home and './explore.html#paths' in home and './explore.html#genealogies' in home;assert '<a href="./">Home</a>' in (R/'explore.html').read_text();print('Static home links verified; cross-page live test pending',flush=True)
 setup('cain');assert p.evaluate('identifiers.size===people.size && new Set([...people.values()].map(full)).size===people.size');assert {'adam','eve','abel','cain','seth'}<=nodes().keys();before=nodes();zoom=p.locator('#zoom-readout').inner_text();scroll=p.locator('#tree-viewport').evaluate('(e)=>[e.scrollLeft,e.scrollTop]');select('seth');assert nodes()==before and p.locator('#zoom-readout').inner_text()==zoom and p.locator('#tree-viewport').evaluate('(e)=>[e.scrollLeft,e.scrollTop]')==scroll;print('Cain/Abel/Seth visible; stationary selection passed',flush=True)
 setup('abraham');before=nodes();select('midian-son-of-abraham');assert nodes()==before;print('Midian single click stable',flush=True)
 o=options('tree-query','Hezron');assert o.count()>=2 and 'Reuben' in ' '.join(o.all_text_contents()) and 'Perez' in ' '.join(o.all_text_contents());p.locator('#tree-query').press('ArrowDown');p.locator('#tree-query').press('Enter');assert 'Hezron' in p.locator('#tree-status').inner_text();o=options('tree-query','Simeon');assert o.count()>=4 and len(set(o.all_text_contents()))==o.count();o=options('tree-query','Jesus');assert 'Jesus Christ' in o.first.inner_text();print('Autocomplete Hezron, Simeon, Jesus, keyboard passed',flush=True)
 setup('adam','focused','1');pair=[r for r in paths() if rs[r['id']]['type']=='biological-parent'];assert len(pair)==6 and len({r['group'] for r in pair})==1;assert len([r for r in pair if r['red']])==3;select('cain');assert len([r for r in paths() if r['red']])==2;print('Adam/Eve shared rail and child selection highlight passed',flush=True)
 setup('isaac','extended','2');ns=nodes();es=['esau']+[id for id in ns if any(r['type']=='spouse' and {r['fromPersonId'],r['toPersonId']}=={'esau',id} for r in rs.values())];ja=['jacob','bilhah','leah','rachel','zilpah'];assert all(x in ns for x in ja) and len(es)>=4;assert max(ns[x]['x'] for x in es)<min(ns[x]['x'] for x in ja) or max(ns[x]['x'] for x in ja)<min(ns[x]['x'] for x in es),(es,[(x,ns[x]['x']) for x in es+ja]);print('Esau and Jacob households contiguous',flush=True)
 setup('isaac','focused','2');a=set(nodes());p.select_option('#tree-mode','extended');bb=set(nodes());p.select_option('#tree-mode','expanded');c=set(nodes());assert a<bb<=c,(len(a),len(bb),len(c));print('Isaac mode breadth:',len(a),len(bb),len(c),flush=True)
 setup('shemida-father-of-likhi','focused','1');ns=nodes();assert 'shemida-son-of-gilead' in ns and 'shemida-father-of-likhi' not in ns;assert len([r for r in paths() if r['red'] and rs[r['id']]['fromPersonId']=='shemida-son-of-gilead'])==4;print('Shemida redirect and four biological sons',flush=True)
 setup('javan','focused','1');assert 'Kittim' in p.locator('#tree-collectives').inner_text() and 'Dodanim' in p.locator('#tree-collectives').inner_text();print('Javan qualified collective entries shown',flush=True)
 mount('javan','paths');pick('start-query','Javan','Son of Japheth');pick('target','Judah','Son of Jacob');p.select_option('#path-mode','biological');p.check('#path-visual');p.click('#find-path');assert p.locator('.route-person').count()==16,(p.locator('#path-output').inner_text()[:500],errors);assert 'Noah' in p.locator('.route-person').all_text_contents()[2];assert 'Judah' in p.locator('.route-person').last.inner_text();assert p.locator('.route-evidence').get_attribute('open') is None;assert p.locator('.route-edge.ft5-bio').count()==15;print('Javan → Judah son of Jacob: 15 biological steps via Noah',flush=True)
 # Verify route drag/zoom, current display limit, and real double-click behavior.
 sc=p.locator('.route-scroll');sc.scroll_into_view_if_needed();p.wait_for_timeout(80);box=sc.bounding_box();before=sc.evaluate('(e)=>[e.scrollLeft,e.scrollTop]');x=box['x']+box['width']*.75;y=box['y']+box['height']*.65;p.mouse.move(x,y);p.mouse.down();p.mouse.move(x-170,y-100,steps=8);p.mouse.up();after=sc.evaluate('(e)=>[e.scrollLeft,e.scrollTop]');assert after[0]-before[0]>100,(before,after);p.locator('.route-zoom-in').click();assert p.locator('.route-zoom-readout').inner_text()=='120%';print('Route mouse drag and zoom passed',flush=True)
 setup('isaac','expanded','8');p.select_option('#tree-cap','200');assert len(nodes())==200 and 'display limit reached' in p.locator('#tree-status').inner_text();p.select_option('#tree-cap','500');assert len(nodes())>200;print('Display cap warning and larger limit passed',flush=True)
 setup('abraham','focused','2');p.locator('#zoom-in').click();z=p.locator('#zoom-readout').inner_text();p.evaluate("tree.center('midian-son-of-abraham')");p.locator('.ft4-person[data-person="midian-son-of-abraham"]').dblclick();assert 'anchored on Midian' in p.locator('#tree-status').inner_text() and p.locator('#zoom-readout').inner_text()==z;print('Double-click reanchor without magnification change passed',flush=True)
 # Geometry checks for visible scenes; same family rail may be shared intentionally.
 def segments(d):
  import re
  cur=None;out=[]
  for typ,raw in re.findall(r'([MHLV])\s*([^MHLV]+)',d):
   v=list(map(float,raw.split()));n=(v[0],v[1]) if typ in 'ML' else (v[0],cur[1]) if typ=='H' else (cur[0],v[0]);
   if typ!='M' and cur!=n:out.append((cur,n))
   cur=n
  return out
 def overlap(a,b):
  (x,y),(x2,y2)=a;(u,v),(u2,v2)=b
  if abs(y-y2)<.01 and abs(v-v2)<.01 and abs(y-v)<.01:return min(max(x,x2),max(u,u2))-max(min(x,x2),min(u,u2))>.01
  if abs(x-x2)<.01 and abs(u-u2)<.01 and abs(x-u)<.01:return min(max(y,y2),max(v,v2))-max(min(y,y2),min(v,v2))>.01
  return False
 for id,mode,d in [('isaac','focused','2'),('abraham','extended','2'),('peleg','extended','2'),('joktan','focused','2'),('jacob','extended','2'),('noah','expanded','4'),('isaac','expanded','8')]:
  setup(id,mode,d);ns=list(nodes().values());assert not any(a['x']<c['x']+c['w']-.01 and c['x']<a['x']+a['w']-.01 and a['y']<c['y']+c['h']-.01 and c['y']<a['y']+a['h']-.01 for i,a in enumerate(ns) for c in ns[i+1:]),(id,'boxes overlap')
  ps=paths();ss=[segments(x['d']) for x in ps];bad=[(a['id'],c['id']) for i,a in enumerate(ps) for j,c in enumerate(ps[i+1:],i+1) if a['group']!=c['group'] and any(overlap(v,u) for v in ss[i] for u in ss[j])];print('Geometry',id,mode,d,len(ns),'nodes',len(bad),'unrelated collinear overlaps',bad[:2],flush=True)
  assert not bad,(id,mode,bad[:10])
  if id=='peleg':assert not any((rs[x]['fromPersonId']=='peleg' and rs[y]['fromPersonId']=='joktan') or (rs[y]['fromPersonId']=='peleg' and rs[x]['fromPersonId']=='joktan') for x,y in bad)
 ledger=json.loads((R/'docs/research/DEVELOPMENT_7_PARENTAGE_REVIEW.json').read_text());pairs={}
 for item in ledger['decisions']:
  if item['decision']=='biological-parent':
   r=rs[item['id']];pairs.setdefault(r['fromPersonId'],[]).append(r['id'])
 total=0
 setup('adam','focused','1')
 for parent,ids in pairs.items():
  p.evaluate('(id)=>tree.reanchor(id)',parent);strokes=p.locator('svg.ft-lines path.ft-highlight').evaluate_all('(a)=>Object.fromEntries(a.map(e=>[e.dataset.edge,getComputedStyle(e).stroke]))');assert all(strokes.get(i)=='rgb(179, 39, 38)' for i in ids),(parent,ids,strokes);total+=len(ids)
 print(total,'previously corrected biological lines retained',flush=True);assert not errors,errors;b.close()
