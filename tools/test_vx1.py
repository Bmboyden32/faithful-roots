#!/usr/bin/env python3
"""Optional local Chromium regression. pip install playwright; python -m playwright install chromium.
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
css='\n'.join((R/'styles'/f).read_text() for f in ['themes.css','explorer.css','vx1.css'])
def inline_asset(m):
    path=(R/'styles'/m.group(1)).resolve()
    if not path.is_file() or 'branding' in str(path):return m.group(0)
    return 'url("data:image/svg+xml;base64,'+base64.b64encode(path.read_bytes()).decode()+'")' if path.suffix=='.svg' else m.group(0)
css=re.sub(r"url\(['\"]?(\.\./[^)'\"]+)['\"]?\)",inline_asset,css)
star=base64.b64encode((R/'assets/visuals/stars-of-abraham.svg').read_bytes()).decode()
# Preserve module scope when bundling the actual exported functions.
def module(file,names):
    src=(R/'src'/file).read_text();src=re.sub(r'^import .*?;\n','',src,flags=re.M).replace('export ','').replace('import.meta.url','"https://fixture.test/src/file.js"');return 'const {'+','.join(names)+'}=(()=>{'+src+'\nreturn {'+','.join(names)+'};})();\n'
settings=module('explorer-settings.js',['initSettings']); theme=(R/'src/theme.js').read_text()
code=''.join(module(f,n) for f,n in [('canvas-gestures.js',['attachCanvasGestures']),('family-layout.js',['layoutFamilies']),('kinship.js',['createKinship']),('family-tree.js',['createFamilyTree']),('scripture-preview.js',['scriptureLink','initScripture'])])+settings
code+=re.sub(r'^import .*?;\n','',(R/'src/explorer.js').read_text(),flags=re.M).replace('import.meta.url','"https://fixture.test/src/explorer.js"')
fetch_data={'app-data/explorer.json':data,'app-data/scripture-books.json':json.loads((R/'app-data/scripture-books.json').read_text()),'data/scripture/web/GEN.json':json.loads((R/'data/scripture/web/GEN.json').read_text())}
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM_EXECUTABLE') or None,headless=True,args=['--no-sandbox']);c=b.new_context(viewport={'width':1600,'height':1000},color_scheme='light');p=c.new_page();p.set_default_timeout(6000);p.set_default_navigation_timeout(6000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
    def mount(page='explore',person='adam',view='tree',stored=None):
        p.goto('about:blank',wait_until='domcontentloaded');p.evaluate('(u)=>history.replaceState(null,"",u)', 'about:blank?person='+person+'#'+view)
        html=re.sub(r'<script[^>]*>.*?</script>','',(R/('index.html' if page=='home' else 'explore.html')).read_text(),flags=re.S);html=re.sub(r'<link[^>]*>','',html);html=html.replace('</head>','<style>'+css+'</style></head>');p.set_content(html,wait_until='domcontentloaded')
        p.evaluate('(data)=>{const m=new Map(Object.entries(data));Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})}',stored or {})
        p.evaluate('(data)=>window.fetch=async(u)=>{const k=new URL(u).pathname.slice(1);return new Response(JSON.stringify(data[k]),{status:data[k]?200:404,headers:{"Content-Type":"application/json"}})}',fetch_data)
        p.add_script_tag(content=theme);p.add_script_tag(content=settings+'initSettings();' if page=='home' else code)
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
    mount('home',stored={KEY:json.dumps({'theme':'garden-of-eden','textSize':100})});assert current()=='garden-of-eden'
    select_theme('stars-of-abraham',False);assert current()=='garden-of-eden';p.locator('#expl-cancel').click();assert current()=='garden-of-eden';select_theme('stars-of-abraham');assert current()=='stars-of-abraham';assert star[:200] in style('body','background-image');snap('stars-home');logo=style('.logo','background-image');print('PASS homepage, legacy preference, preview and cancel',flush=True)
    mount(stored=saved());assert current()=='stars-of-abraham';assert style('.logo','background-image')==logo;before=coords();path=paths();z=p.locator('#zoom-readout').inner_text();p.locator('.ft4-person[data-person="eve"]').evaluate('(e)=>e.click()');assert coords()==before and paths()==path and p.locator('#zoom-readout').inner_text()==z
    p.wait_for_timeout(400);assert style('.ft-selected','border-top-left-radius').startswith('50%');assert style('.ft-selected','border-top-color')=='rgb(245, 216, 139)';assert style('svg.ft-lines path.ft-highlight','stroke')=='rgb(255, 153, 144)';snap('stars-tree');select_theme('illuminated-manuscript');assert coords()==before and paths()==path;assert style('.logo','background-image')==logo;assert style('.ft-selected','background-color')=='rgb(32, 55, 91)';assert style('.ft4-person:not(.ft-selected)','color')=='rgb(52, 39, 25)';snap('manuscript-tree');print('PASS actual arch, red SVG lines, stable layout, logo',flush=True)
    ids=p.locator('#expl-theme option').evaluate_all('(a)=>a.map(e=>e.value).filter(v=>v!=="system")');assert len(ids)==11
    for t in ids:
        select_theme(t);assert current()==t;assert coords()==before and paths()==path;stroke=style('svg.ft-lines path.ft-highlight','stroke');assert stroke in ('rgb(179, 39, 38)','rgb(255, 119, 112)','rgb(255, 153, 144)','rgb(0, 0, 0)'),(t,stroke)
    assert current()=='high-contrast';assert style('body','background-color')=='rgb(255, 255, 255)' and style('body','color')=='rgb(0, 0, 0)' and style('body','background-image')=='none';assert style('.ft-selected','transition-duration').startswith('0s');snap('high-contrast');print('PASS all 11 themes, preserved coordinates, monochrome',flush=True)
    select_theme('stars-of-abraham');p.locator('#appearance-open').click();p.select_option('#vx-effects','off');p.select_option('#vx-font','accessible');p.locator('#expl-appearance-form button[type=submit]').click();assert style('.ft-selected','transition-duration').startswith('0s');assert p.locator('html').get_attribute('data-font')=='accessible';assert coords()==before
    prefs=saved();mount(stored=prefs);assert current()=='stars-of-abraham' and p.locator('html').get_attribute('data-effects')=='off'
    for name in ['People','Relationships','Genealogies']:
        p.locator('.site-header nav').get_by_role('link',name=name,exact=True).click();assert current()=='stars-of-abraham';assert star[:200] in style('body','background-image')
    mount(person='javan',view='paths',stored=prefs);p.fill('#start-query','Javan');p.locator('#start-query-suggestions [role=option]').filter(has_text='Son of Japheth').first.click();p.fill('#target','Judah');p.locator('#target-suggestions [role=option]').filter(has_text='Son of Jacob').first.click();p.select_option('#path-mode','biological');p.check('#path-visual');p.click('#find-path');assert p.locator('.route-person').count()==16;assert p.locator('.route-edge.ft5-bio').count()==15;snap('stars-route');print('PASS preserved 15-link biological route',flush=True)
    mount(person='adam',view='people',stored=prefs);p.locator('[data-tab="scripture"]').click();p.locator('#profile-body .scripture-link').first.click();p.wait_for_function("document.querySelector('#scripture-content .cited-verse')");assert p.locator('#scripture-versions a').count()==6;assert style('#scripture-dialog','background-color')=='rgb(23, 39, 67)';snap('stars-scripture');p.locator('#scripture-close').click();mount('home',stored=prefs);assert current()=='stars-of-abraham';print('PASS settings persistence in fixture, global themes, Scripture reader',flush=True)
    p.emulate_media(reduced_motion='reduce');mount(stored=prefs);p.locator('#appearance-open').click();p.select_option('#vx-effects','immersive');p.locator('#expl-appearance-form button[type=submit]').click();assert style('.ft-selected','transition-duration').startswith('0s');p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(250);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1');snap('stars-mobile');p.locator('#appearance-open').click();assert p.locator('#explorer-appearance').bounding_box()['width']<=390;snap('mobile-gallery');p.locator('#expl-cancel').click();assert not errors,errors;print('PASS reduced motion, mobile viewport, no JS errors',flush=True);b.close()
