#!/usr/bin/env python3
# Optional local browser regression; not added to GitHub Actions.
# pip install playwright; python -m playwright install chromium
# Or set CHROMIUM_EXECUTABLE to a local Chromium binary.
from playwright.sync_api import sync_playwright
from pathlib import Path
import re,json
U='about:blank?person='
S=Path(__file__).resolve().parents[1];html=re.sub(r'<script[^>]*>.*?</script>','',(S/'explore.html').read_text(),flags=re.S);html=re.sub(r'<link[^>]*>','',html);html=html.replace('</head>','<style>'+(S/'styles/explorer.css').read_text()+'</style></head>')
data=(S/'app-data/explorer.json').read_text()
code='window.fetch=async()=>new Response('+json.dumps(data)+',{headers:{"content-type":"application/json"}});\n'
for file,names in [('canvas-gestures.js',['attachCanvasGestures']),('family-layout.js',['layoutFamilies']),('kinship.js',['createKinship']),('family-tree.js',['createFamilyTree']),('explorer-settings.js',['initSettings']),('scripture-preview.js',['scriptureLink','initScripture'])]:
 src=(S/'src'/file).read_text();src=re.sub(r'^import .*?;\n','',src,flags=re.M).replace('export ','').replace('import.meta.url','"https://fixture.test/src/file.js"');code+='const {'+','.join(names)+'}=(()=>{'+src+'\nreturn {'+','.join(names)+'};})();\n'
src=(S/'src/explorer.js').read_text();src=re.sub(r'^import .*?;\n','',src,flags=re.M).replace('import.meta.url','"https://fixture.test/src/explorer.js"');code+=src
# A new blank document for each fixture, native History API within the document.
def mount(p,id,view):
 p.goto('about:blank');p.evaluate('(url)=>history.replaceState(null,"",url)',U+id+'#'+view);p.set_content(html);p.add_script_tag(content=code);p.wait_for_function("document.querySelector('#load-status').textContent.includes('2,004')",timeout=10000)
from collections import Counter
import math
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_EXECUTABLE') or None,headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':2560,'height':1080});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 def tree_case(id,mode,d):
  mount(p,id,'tree');p.select_option('#tree-mode',mode);p.select_option('#tree-up',d);p.select_option('#tree-down',d);p.click('#zoom-reset');p.wait_for_timeout(80)
  items=p.locator('.ft4-person:visible').evaluate_all('(a)=>a.filter(e=>getComputedStyle(e).visibility==="visible").map(e=>({id:e.dataset.person,family:e.dataset.familyParents,x:parseFloat(e.style.left),y:parseFloat(e.style.top),w:parseFloat(e.style.width),h:parseFloat(e.style.height)}))')
  for i,a in enumerate(items):
   for c in items[i+1:]:assert not (a['x']<c['x']+c['w']-0.01 and c['x']<a['x']+a['w']-0.01 and a['y']<c['y']+c['h']-0.01 and c['y']<a['y']+a['h']-0.01),(id,a,c)
  return {a['id']:a for a in items}
 def segments(d):
  pts=[];cur=None
  for typ,raw in re.findall(r'([MHLV])\s*([^MHLV]+)',d):
   vals=list(map(float,raw.split()));n=(vals[0],vals[1]) if typ in 'ML' else (vals[0],cur[1]) if typ=='H' else (cur[0],vals[0]);
   if typ!='M' and cur!=n:pts.append((cur,n))
   cur=n
  return pts
 def overlap(a,b):
  (x,y),(x2,y2)=a;(u,v),(u2,v2)=b
  if abs(y-y2)<.01 and abs(v-v2)<.01 and abs(y-v)<.01:return min(max(x,x2),max(u,u2))-max(min(x,x2),min(u,u2))>.01
  if abs(x-x2)<.01 and abs(u-u2)<.01 and abs(x-u)<.01:return min(max(y,y2),max(v,v2))-max(min(y,y2),min(v,v2))>.01
  return False
 dataobj=json.loads(data);rs={r['id']:r for r in dataobj['relationships']};
 for id,mode,d in [('isaac','focused','4'),('abraham','focused','4'),('abraham','extended','2'),('peleg','extended','2'),('peleg','expanded','8'),('joktan','extended','2'),('jacob','extended','2'),('noah','expanded','4')]:
  items=tree_case(id,mode,d);paths=p.locator('svg.ft-lines path').evaluate_all('(a)=>a.map(e=>({id:e.dataset.edge,family:e.dataset.familyRoute,d:e.getAttribute("d"),red:e.classList.contains("ft-highlight")}))');red=[a for a in paths if a['red']];assert all(id in [rs[a['id']]['fromPersonId'],rs[a['id']]['toPersonId']] and rs[a['id']]['type']=='biological-parent' for a in red);print('CASE',id,mode,len(items),'nodes',len(red),'red',flush=True)
  assert not any(a['family']!=c['family'] and any(overlap(s,t) for s in segments(a['d']) for t in segments(c['d'])) for i,a in enumerate(paths) for c in paths[i+1:]),(id,mode,'unrelated connector overlap')
  if id=='peleg' and mode=='extended':
   reu=next(a for a in red if rs[a['id']]['toPersonId']=='reu');joktan=[a for a in paths if rs[a['id']]['fromPersonId']=='joktan' and rs[a['id']]['type']=='biological-parent'];assert len(joktan)==13;assert not any(a['red'] for a in joktan);assert not any(overlap(s,t) for a in joktan for s in segments(reu['d']) for t in segments(a['d']));print('Peleg → Reu has no collinear overlap with any of Joktan’s thirteen son connectors.')
  if id=='joktan':assert sum(rs[a['id']]['fromPersonId']=='joktan' for a in red)==13
  if id=='abraham' and mode=='focused':
   children=[a for a in items.values() if 'abraham' in a['family'].split('|') and rs and a['id']!='abraham'];assert Counter(a['family'] for a in children)==Counter({'abraham|keturah':6,'abraham|hagar':1,'abraham|sarah':1});print('Abraham child parent sets',Counter(a['family'] for a in children))
 # The previous audit's 91 corrected biological relationships must remain red.
 ledger=json.loads((S/'docs/research/DEVELOPMENT_7_PARENTAGE_REVIEW.json').read_text());pairs={}
 for item in ledger['decisions']:
  if item['decision']=='biological-parent':
   r=rs[item['id']];pairs.setdefault(r['fromPersonId'],[]).append(r['id'])
 total=0
 for person,ids in pairs.items():
  mount(p,person,'tree');p.select_option('#tree-up','1');p.select_option('#tree-down','1');strokes=p.locator('svg.ft-lines path.ft-highlight').evaluate_all('(a)=>Object.fromEntries(a.map(e=>[e.dataset.edge,getComputedStyle(e).stroke]))');assert all(strokes.get(id)=='rgb(179, 39, 38)' for id in ids),(person,ids);total+=len(ids)
 assert total==91;print('91 corrected biological connectors still red')
 # Relationship route: long route supports drag, zoom, center, fullscreen and open tree.
 def route(page):
  mount(page,'abraham','paths');page.select_option('#path-mode','general');page.fill('#target','Jesus');page.select_option('#target-select','jesus-christ');page.check('#path-visual');page.click('#find-path');page.wait_for_timeout(150);assert page.locator('.route-person').count()>8
 route(p);sc=p.locator('.route-scroll');sc.scroll_into_view_if_needed();p.wait_for_timeout(100);box=sc.bounding_box();before=sc.evaluate('(e)=>[e.scrollLeft,e.scrollTop]');x=box['x']+box['width']*.7;y=box['y']+box['height']*.7;p.mouse.move(x,y);p.mouse.down();p.mouse.move(x-250,y-160,steps=10);p.mouse.up();after=sc.evaluate('(e)=>[e.scrollLeft,e.scrollTop]');assert after[0]-before[0]>200 and after[1]-before[1]>120,(before,after);print('ROUTE mouse drag',before,after)
 p.wait_for_timeout(400);p.get_by_role('button',name='Next step',exact=True).click();assert p.locator('.route-person[aria-pressed=true]').get_attribute('data-gesture-id')=='1';p.locator('.route-zoom-in').click();assert p.locator('.route-zoom-readout').inner_text()=='120%';p.get_by_role('button',name='Fit to screen',exact=True).filter(visible=True).click();assert int(p.locator('.route-zoom-readout').inner_text().strip('%'))<100
 p.get_by_role('button',name='Center selection',exact=True).filter(visible=True).click();p.get_by_role('button',name='Fullscreen',exact=True).filter(visible=True).click();p.wait_for_timeout(250);assert p.evaluate('!!document.fullscreenElement || !!document.querySelector(".route-full")');p.get_by_role('button',name='Exit fullscreen',exact=True).click();p.wait_for_timeout(150);assert not p.evaluate('!!document.fullscreenElement || !!document.querySelector(".route-full")');print('ROUTE controls and fullscreen passed')
 p.get_by_role('button',name='Open in family tree',exact=True).click();assert p.locator('#tree').is_visible();assert 'Isaac' in p.locator('#tree-status').inner_text();print('ROUTE open selected in family tree passed')
 m=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);m.on('pageerror',lambda e:errors.append(str(e)));route(m);sc=m.locator('.route-scroll');sc.scroll_into_view_if_needed();box=sc.bounding_box();start=sc.evaluate('(e)=>[e.scrollLeft,e.scrollTop]');cdp=m.context.new_cdp_session(m);x=box['x']+box['width']*.7;y=box['y']+box['height']*.7
 def touch(t,points):cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':a,'y':c,'id':i} for i,(a,c) in enumerate(points)]})
 touch('touchStart',[(x,y)]);positions=[]
 for k in range(1,7):touch('touchMove',[(x-k*20,y-k*15)]);m.wait_for_timeout(25);positions.append(sc.evaluate('(e)=>[e.scrollLeft,e.scrollTop]'))
 touch('touchEnd',[]);assert positions[-1][0]-start[0]>90 and len({a[0] for a in positions})>=4;print('ROUTE touch continuous',positions)
 x=box['x']+box['width']*.5;y=box['y']+box['height']*.5;old=int(m.locator('.route-zoom-readout').inner_text().strip('%'));touch('touchStart',[(x-25,y),(x+25,y)]);touch('touchMove',[(x-60,y),(x+60,y)]);touch('touchEnd',[]);new=int(m.locator('.route-zoom-readout').inner_text().strip('%'));assert new>old,(old,new);print('ROUTE pinch zoom',old,new);assert not errors,errors;b.close()
