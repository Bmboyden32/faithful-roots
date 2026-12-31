/* VX.1: shared appearance state, loaded before first paint on both pages. */
(function () {
  'use strict';
  const KEY = 'faithful-roots:appearance';
  const themes = [
    ['system','Follow device','Use your device’s light or dark preference.'],
    ['ancient-scripture','Ancient Scripture','Warm parchment and manuscript ink.'],
    ['garden-of-eden','Garden of Eden','Soft botanical greens and ivory.'],
    ['jerusalem','Jerusalem','Limestone and warm terracotta.'],
    ['dead-sea-scrolls','Dead Sea Scrolls','Mineral teal and Qumran limestone.'],
    ['kingdom-of-judah','Kingdom of Judah','Royal purple and aged gold.'],
    ['olive-and-cedar','Olive & Cedar','Forest greens and timber.'],
    ['dust-to-glory','Dust to Glory','Earth and harvest gold.'],
    ['tabernacle','The Tabernacle','Royal blue, purple and fine linen.'],
    ['illuminated-manuscript','Illuminated Manuscript','Lapis, illuminated gold and parchment.'],
    ['stars-of-abraham','Stars of Abraham','Midnight sapphire and a natural star field.'],
    ['high-contrast','High Contrast','Pure black and white; no decorative motion.']
  ];
  const sizes = [90,100,112.5,125,150];
  const effects = ['off','subtle','balanced','immersive'];
  const fonts = ['heritage','system','accessible'];
  const defaults = {theme:'system',textSize:100,effects:'balanced',font:'heritage'};
  const media = matchMedia('(prefers-color-scheme: dark)');
  const oldNames = {'minimalist':'ancient-scripture','faith-focused':'garden-of-eden','steampunk':'jerusalem','western':'dead-sea-scrolls','victorian':'kingdom-of-judah','dark-rpg':'olive-and-cedar','sunset':'dust-to-glory'};
  function normalize(p={}) {
    if (!p || typeof p !== 'object') p={};
    const t=oldNames[p.theme] || p.theme;
    return {theme:themes.some(a=>a[0]===t)?t:defaults.theme,textSize:sizes.includes(Number(p.textSize))?Number(p.textSize):100,effects:effects.includes(p.effects)?p.effects:defaults.effects,font:fonts.includes(p.font)?p.font:defaults.font};
  }
  function get() {
    try {
      const saved=localStorage.getItem(KEY);
      if(saved) return normalize(JSON.parse(saved));
      const legacy=localStorage.getItem('faithful-roots-theme');
      if(legacy) return normalize({theme:legacy});
      const old=localStorage.getItem('bft-theme');
      if(old==='light'||old==='dark') return normalize({theme:old==='light'?'ancient-scripture':'dust-to-glory'});
    } catch (_) {}
    return {...defaults};
  }
  function resolve(t) { return t==='system'?(media.matches?'dust-to-glory':'ancient-scripture'):t; }
  function paint(p,root=document.documentElement) {
    p=normalize(p); root.dataset.theme=resolve(p.theme); root.dataset.effects=p.effects; root.dataset.font=p.font;
    if(root===document.documentElement) {
      root.style.fontSize=p.textSize+'%';
      const meta=document.querySelector('meta[name="theme-color"]');
      if(meta) {const c=getComputedStyle(root).getPropertyValue('--color-background').trim();if(c)meta.content=c;}
    }
  }
  function apply(p) {
    p=normalize(p); localStorage.setItem(KEY,JSON.stringify(p));paint(p);
    window.dispatchEvent(new CustomEvent('faithful-roots:appearance-changed',{detail:p}));
  }
  window.FaithfulAppearance={themes,sizes,effects,fonts,defaults,get,resolve,paint,apply,normalize,media};
  paint(get());
  media.addEventListener('change',()=>{if(get().theme==='system')paint(get());});
  window.addEventListener('storage',e=>{if(e.key===KEY){paint(get());window.dispatchEvent(new CustomEvent('faithful-roots:appearance-changed',{detail:get()}));}});
  document.addEventListener('DOMContentLoaded',()=>paint(get()),{once:true});
})();
