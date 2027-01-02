#!/usr/bin/env python3
"""VX.1.4 isolated Chromium regression. External web font requests are stubbed; only CSS font assignments are verified. pip install playwright; python -m playwright install chromium.
Uses actual page markup, scripts, CSS and data in an isolated fixture. Storage and fetch
are simulated; live HTTP navigation and physical gestures are not verified.
Set CHROMIUM_EXECUTABLE for installed Chromium; VX_SCREENSHOTS for optional screenshots.
"""
import base64,json,os,re
from pathlib import Path
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]; OUT=os.getenv('VX_SCREENSHOTS'); KEY='faithful-roots:appearance'
if OUT:Path(OUT).mkdir(parents=True,exist_ok=True)
data=json.loads((R/'app-data/explorer.json').read_text())
css='\n'.join((R/'styles'/f).read_text() for f in ['themes.css','explorer.css','vx1.css','vx11.css','vx12.css','vx13.css','vx14.css'])
def inline_asset(m):
    path=(R/'styles'/m.group(1)).resolve()
    if not path.is_file():return m.group(0)
    mime={'.svg':'image/svg+xml','.webp':'image/webp','.png':'image/png'}.get(path.suffix); return 'url("data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode()+'")' if mime else m.group(0)
css=re.sub(r"url\(['\"]?(\.\./[^)'\"]+)['\"]?\)",inline_asset,css)
star=base64.b64encode((R/'assets/visuals/stars-of-abraham.svg').read_bytes()).decode()
# Preserve module scope when bundling the actual exported functions.
def module(file,names):
    src=(R/'src'/file).read_text();src=re.sub(r'^import .*?;\n','',src,flags=re.M).replace('export ','').replace('import.meta.url','"https://fixture.test/src/file.js"');return 'const {'+','.join(names)+'}=(()=>{'+src+'\nreturn {'+','.join(names)+'};})();\n'
settings=module('explorer-settings.js',['initSettings']); theme=(R/'src/theme.js').read_text()
code=''.join(module(f,n) for f,n in [('canvas-gestures.js',['attachCanvasGestures']),('family-layout.js',['layoutFamilies']),('kinship.js',['createKinship']),('family-tree.js',['createFamilyTree']),('scripture-preview.js',['scriptureLink','initScripture'])])+settings
code+=re.sub(r'^import .*?;\n','',(R/'src/explorer.js').read_text(),flags=re.M).replace('import.meta.url','"https://fixture.test/src/explorer.js"')
fetch_data={'app-data/explorer.json':data,'app-data/scripture-books.json':json.loads((R/'app-data/scripture-books.json').read_text()),'data/scripture/web/GEN.json':json.loads((R/'data/scripture/web/GEN.json').read_text()),'data/scripture/web/MAT.json':json.loads((R/'data/scripture/web/MAT.json').read_text())}
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM_EXECUTABLE') or None,headless=True,args=['--no-sandbox']);c=b.new_context(viewport={'width':1600,'height':1000},color_scheme='light');p=c.new_page();p.set_default_timeout(6000);p.set_default_navigation_timeout(6000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
    def mount(page='explore',person='adam',view='tree',stored=None):
        p.goto('about:blank',wait_until='domcontentloaded');p.evaluate('(u)=>history.replaceState(null,"",u)', 'about:blank?person='+person+'#'+view)
        html=re.sub(r'<script[^>]*>.*?</script>','',(R/('index.html' if page=='home' else 'explore.html')).read_text(),flags=re.S);html=re.sub(r'<link[^>]*>','',html);html=html.replace('</head>','<style>'+css+'</style></head>');p.set_content(html,wait_until='domcontentloaded')
        p.evaluate('(data)=>{const m=new Map(Object.entries(data));Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})}',stored or {})
        p.evaluate('(data)=>window.fetch=async(u)=>{const k=new URL(u).pathname.slice(1);return new Response(JSON.stringify(data[k]),{status:data[k]?200:404,headers:{"Content-Type":"application/json"}})}',fetch_data)
        p.route('https://fonts.googleapis.com/**',lambda route:route.fulfill(status=200,content_type='text/css',body=''));p.add_script_tag(content=theme);p.add_script_tag(content=settings+'initSettings();' if page=='home' else code)
        if page!='home':p.wait_for_function("document.querySelector('#load-status')?.textContent.includes('2,003')")
    def saved():return p.evaluate('({"faithful-roots:appearance":localStorage.getItem("faithful-roots:appearance")})')
    def current():return p.locator('html').get_attribute('data-theme')
    def style(sel,prop):return p.locator(sel).first.evaluate('(e,p)=>getComputedStyle(e).getPropertyValue(p)',prop)
    def snap(name):
        if OUT:p.screenshot(path=str(Path(OUT)/f'{name}.png'),animations='disabled')
    def select_theme(t,apply=True):
        p.locator('#appearance-open').click();p.select_option('#expl-theme',t);assert p.locator('#expl-preview').get_attribute('data-theme')==t
        if apply:p.locator('#expl-appearance-form button[type=submit]').click()
    def coords():return p.locator('.ft4-person').evaluate_all('(a)=>Object.fromEntries(a.map(e=>[e.dataset.person,[e.style.left,e.style.top,e.style.width,e.style.height]]))')
    def paths():return p.locator('svg.ft-lines path').evaluate_all('(a)=>Object.fromEntries(a.map(e=>[e.dataset.edge,e.getAttribute("d")]))')
    mount(stored={KEY:json.dumps({'theme':'high-contrast','textSize':100})});assert current()=='milk-and-honey'
    p.locator('#vx-view-options summary').click();p.select_option('#tree-up','1');p.select_option('#tree-down','2');p.locator('#vx-view-options summary').click();p.locator('#zoom-reset').click()
    before=coords();path=paths();fontset=set();uiset=set();matset=set();assert len(before)>=7
    ids=p.locator('#expl-theme option').evaluate_all('(a)=>a.map(e=>e.value).filter(v=>v!=="system")');assert len(ids)==8 and p.locator('.vx-theme-tile').count()==8
    assert p.evaluate('FaithfulAppearance.normalize({theme:"ancient-scripture"}).theme')=='illuminated-manuscript'
    assert p.evaluate('FaithfulAppearance.normalize({theme:"dead-sea-scrolls"}).theme')=='illuminated-manuscript'
    assert p.evaluate('FaithfulAppearance.normalize({theme:"jerusalem"}).theme')=='kingdom-of-judah'
    def apply(t):p.evaluate('(t)=>FaithfulAppearance.apply({theme:t,font:"heritage",textSize:100,effects:"off"})',t)
    for t in ids:
        apply(t);assert current()==t and coords()==before and paths()==path,t
        fontset.add(style('h1','font-family'));uiset.add(style('body','font-family'));matset.add(style('.ft4-person:not(.ft-selected)','background-image'))
        assert style('.ft-selected','border-top-left-radius').startswith('50%'),(t,style('.ft-selected','border-top-left-radius'),p.locator('.ft-selected').first.get_attribute('class'))
        assert style('svg.ft-lines path.ft-highlight','stroke') in ('rgb(172, 31, 22)','rgb(255, 80, 80)','rgb(255, 91, 81)','rgb(255, 69, 69)','rgb(255, 89, 75)'),t
        assert len(p.locator('#vx-theme-inspiration').inner_text())>12
        assert float(style('.ft-legend','font-size').removesuffix('px'))>=16
        snap('tree-'+t);print('PASS tree '+t,flush=True)
    assert len(fontset)==len(uiset)==len(matset)==8
    assert p.locator('.ft-legend').bounding_box()['y']+p.locator('.ft-legend').bounding_box()['height']<=1000, p.locator('.ft-legend').bounding_box()
    print('PASS desktop legend within initial viewport',flush=True)
    p.locator('#appearance-open').click(); assert p.locator('.vx-appearance-actions').bounding_box()['y']+p.locator('.vx-appearance-actions').bounding_box()['height']<=1000; assert p.locator('#explorer-appearance').evaluate('(e)=>getComputedStyle(e).backgroundColor') not in ('transparent','rgba(0, 0, 0, 0)');
    for t in ids:
        p.select_option('#expl-theme',t);assert p.locator('#expl-preview').get_attribute('data-theme')==t;assert 'url(' in style('#expl-preview','background-image');assert style('#expl-preview','background-color')!= 'rgba(0, 0, 0, 0)'; assert style('.vx-preview-node:not(.vx-preview-selected)','background-color')==p.locator('#expl-preview').evaluate('(e)=>{let d=document.createElement("div");d.style.backgroundColor="var(--vx-card)";e.append(d);let c=getComputedStyle(d).backgroundColor;d.remove();return c}')
    p.select_option('#expl-theme','olive-and-cedar');snap('appearance-cedar');p.locator('#expl-cancel').click();assert current()=='stars-of-abraham'
    print('PASS gallery independent preview and opaque dialog',flush=True)
    p.locator('#appearance-open').click();p.locator('.vx-theme-tile[data-choice=olive-and-cedar]').click();p.locator('#expl-appearance-form button[type=submit]').click();assert current()=='olive-and-cedar' and json.loads(saved()[KEY])['theme']=='olive-and-cedar'
    assert 'Psalm 92:12' in p.locator('#vx-view-inspiration').inner_text();print('PASS actual gallery Apply and Scripture label',flush=True)
    apply('olive-and-cedar');p.locator('.ft4-person[data-person="eve"]').evaluate('(e)=>e.click()');assert coords()==before and paths()==path
    p.locator('[data-view="genealogies"]').click();p.select_option('#genealogy-select','matthew-1');p.select_option('#genealogy-layout','compact')
    def contrast(rgb1,rgb2):
        def lum(c):
            vals=[int(i)/255 for i in re.findall(r'\d+',c)[:3]]; vals=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals]
            return sum(a*b for a,b in zip(vals,[.2126,.7152,.0722]))
        a,b=sorted([lum(rgb1),lum(rgb2)]);return (b+.05)/(a+.05)
    for t in ids:
        apply(t);assert 'url(' in style('.genealogy-list li','background-image');assert p.locator('.genealogy-list li').count()>20
        p.locator('.genealogy-list .scripture-link').first.click();p.wait_for_selector('.cited-verse')
        fg=style('.cited-verse','color');bg=style('.cited-verse','background-color');ratio=contrast(fg,bg);assert ratio>=4.5,(t,fg,bg,ratio)
        if t=='olive-and-cedar':snap('scripture-cedar')
        p.locator('#scripture-close').click();print('PASS genealogy and cited verse',t,round(ratio,2),flush=True)
    apply('olive-and-cedar');snap('genealogy-cedar')
    p.locator('[data-view="paths"]').click();p.locator('#start-select').evaluate('(e)=>{e.add(new Option("Adam","adam"));e.value="adam"}');p.locator('#target-select').evaluate('(e)=>{e.add(new Option("Jesus Christ","jesus-christ"));e.value="jesus-christ"}');p.select_option('#path-mode','genealogy');p.select_option('#path-account','luke-3');p.locator('#path-visual').check();p.locator('#find-path').click();p.wait_for_selector('.route-person');snap('route-cedar');assert p.locator('.route-person').count()>50;print('PASS relationship route',flush=True)
    p.locator('#appearance-open').click();p.select_option('#expl-theme','milk-and-honey');assert p.locator('#expl-preview').get_attribute('data-theme')=='milk-and-honey';p.locator('#expl-cancel').click();assert current()=='olive-and-cedar'
    state=saved();mount(page='home',stored=state);assert current()=='olive-and-cedar';p.wait_for_function("document.getElementById('vx-theme-inspiration').textContent.includes('Psalm 92:12')");snap('home-cedar');assert 'url(' in style('.hero-logo','background-image');assert not errors,errors;print('PASS appearance cancel, persistence, homepage, no JS errors',flush=True);b.close()
