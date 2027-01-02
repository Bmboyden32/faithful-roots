/* VX.1.3: shared appearance state, loaded before first paint on both pages. */
(function () {
  'use strict';
  const KEY = 'faithful-roots:appearance';
  const themes = [
    ['system','Follow device','Use your device’s light or dark preference.',''],
    ['milk-and-honey','Milk and Honey','Cream, honey gold and cultivated land.','Exodus 3:8'],
    ['garden-of-eden','Garden of Eden','Botanical ivory, leaves and forest light.','Genesis 2:8–9'],
    ['kingdom-of-judah','Kingdom of Judah','Royal burgundy, stone and gilded inscriptions.','2 Samuel 7:12–16'],
    ['olive-and-cedar','Cedar of Lebanon','Carved timber and natural cedar boughs.','Psalm 92:12'],
    ['dust-to-glory','Dust to Glory','Fired clay, earth and harvest gold.','Genesis 2:7; 1 Corinthians 15:42–49'],
    ['tabernacle','The Tabernacle','Royal textiles, gold thread and fine linen.','Exodus 26:1'],
    ['illuminated-manuscript','Illuminated Manuscript','Lapis, gold leaf and parchment.','Psalm 119:105'],
    ['stars-of-abraham','Stars of Abraham','Midnight sapphire and a natural star field.','Genesis 15:5']
  ];
  const sizes = [90,100,112.5,125,150];
  const effects = ['off','subtle','balanced','immersive'];
  const fonts = ['heritage','system','accessible'];
  const defaults = {theme:'system',textSize:100,effects:'balanced',font:'heritage'};
  const media = matchMedia('(prefers-color-scheme: dark)');
  const oldNames = {'minimalist':'ancient-scripture','faith-focused':'garden-of-eden','steampunk':'jerusalem','western':'dead-sea-scrolls','victorian':'kingdom-of-judah','dark-rpg':'olive-and-cedar','sunset':'dust-to-glory'};
  function normalize(p={}) {
    if (!p || typeof p !== 'object') p={};
    const old=oldNames[p.theme] || p.theme;
    const t=({'high-contrast':'milk-and-honey','ancient-scripture':'illuminated-manuscript','dead-sea-scrolls':'illuminated-manuscript','jerusalem':'kingdom-of-judah','cedar-of-lebanon':'olive-and-cedar'})[old] || old;
    return {theme:themes.some(a=>a[0]===t)?t:defaults.theme,textSize:sizes.includes(Number(p.textSize))?Number(p.textSize):100,effects:effects.includes(p.effects)?p.effects:defaults.effects,font:fonts.includes(p.font)?p.font:defaults.font};
  }
  function get() {
    try {
      const saved=localStorage.getItem(KEY);
      if(saved) return normalize(JSON.parse(saved));
      const legacy=localStorage.getItem('faithful-roots-theme');
      if(legacy) return normalize({theme:legacy});
      const old=localStorage.getItem('bft-theme');
      if(old==='light'||old==='dark') return normalize({theme:old==='light'?'milk-and-honey':'dust-to-glory'});
    } catch (_) {}
    return {...defaults};
  }
  function resolve(t) { return t==='system'?(media.matches?'dust-to-glory':'milk-and-honey'):t; }
  const fontURLs={"milk-and-honey":"https://fonts.googleapis.com/css2?family=Berkshire+Swash&family=Fraunces:wght@400;600;700&family=Source+Serif+4:wght@400;600;700&display=swap","ancient-scripture": "https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;600;700&family=Source+Serif+4:wght@400;600;700&display=swap", "garden-of-eden": "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=Nunito+Sans:wght@400;600;700&display=swap", "jerusalem": "https://fonts.googleapis.com/css2?family=Forum:wght@400&family=Lora:wght@400;600;700&display=swap", "dead-sea-scrolls": "https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@400;600;700&family=Literata:wght@400;600;700&display=swap", "kingdom-of-judah": "https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Libre+Baskerville:wght@400;700&display=swap", "olive-and-cedar": "https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@400;700&family=Bitter:wght@400;600;700&display=swap", "dust-to-glory": "https://fonts.googleapis.com/css2?family=Alegreya:wght@400;600;700&family=Source+Sans+3:wght@400;600;700&display=swap", "tabernacle": "https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@400;600;700&family=Spectral:wght@400;600;700&display=swap", "illuminated-manuscript": "https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700&family=EB+Garamond:wght@400;600;700&display=swap", "stars-of-abraham": "https://fonts.googleapis.com/css2?family=Lato:wght@400;700&family=Marcellus:wght@400&display=swap"};
  const requestedFonts=new Set();
  function requestFonts(theme){
    const url=fontURLs[theme]; if(!url||requestedFonts.has(theme))return;
    requestedFonts.add(theme);const link=document.createElement("link");link.rel="stylesheet";link.href=url;link.dataset.vxFont=theme;document.head.append(link);
  }
  function paint(p,root=document.documentElement) {
    p=normalize(p); root.dataset.theme=resolve(p.theme); if(p.font==='heritage')requestFonts(root.dataset.theme); root.dataset.effects=p.effects; root.dataset.font=p.font;
    if(root===document.documentElement) {
      root.style.fontSize=p.textSize+'%';
      const inspiration=document.getElementById('vx-theme-inspiration');
      const t=themes.find(a=>a[0]===root.dataset.theme);if(inspiration && t)inspiration.textContent=t[1]+' · Inspired by '+t[3];const viewInspiration=document.getElementById('vx-view-inspiration');if(viewInspiration && t)viewInspiration.textContent=t[1]+' · '+t[3];
      const meta=document.querySelector('meta[name="theme-color"]');
      if(meta) {const c=getComputedStyle(root).getPropertyValue('--color-background').trim();if(c)meta.content=c;}
    }
  }
  function apply(p) {
    p=normalize(p); localStorage.setItem(KEY,JSON.stringify(p));paint(p);
    window.dispatchEvent(new CustomEvent('faithful-roots:appearance-changed',{detail:p}));
  }
  window.FaithfulAppearance={build:'1.5-a01',themes,sizes,effects,fonts,defaults,get,resolve,paint,apply,normalize,media};
  paint(get());
  media.addEventListener('change',()=>{if(get().theme==='system')paint(get());});
  window.addEventListener('storage',e=>{if(e.key===KEY){paint(get());window.dispatchEvent(new CustomEvent('faithful-roots:appearance-changed',{detail:get()}));}});
  document.addEventListener('DOMContentLoaded',()=>paint(get()),{once:true});
})();
