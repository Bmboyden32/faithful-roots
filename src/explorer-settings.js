/* VX.1: shared gallery, isolated preview, explicit Apply/Cancel. */
export function initSettings(){
  const A=window.FaithfulAppearance, $=id=>document.getElementById(id);
  const dialog=$('explorer-appearance'), select=$('expl-theme'), size=$('expl-size'), preview=$('expl-preview'), message=$('expl-appearance-status'), form=$('expl-appearance-form');
  if(!A || !dialog || dialog.dataset.vxReady) return;
  dialog.dataset.vxReady='true';
  const el=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text)e.textContent=text;return e;};
  const gallery=el('div','vx-gallery'); gallery.setAttribute('aria-label','Theme gallery');
  select.after(gallery);
  const buttons=[];
  for(const [id,name,desc,ref] of A.themes){
    select.add(new Option(name,id));
    if(id==='system')continue;
    const b=el('button','vx-theme-tile');b.type='button';b.dataset.choice=id;b.setAttribute('aria-pressed','false');
    const sample=el('span','vx-swatch');sample.dataset.theme=A.resolve(id);sample.setAttribute('aria-hidden','true');
    sample.dataset.font='heritage';const bar=el('span','vx-swatch-bar'),tree=el('span','vx-swatch-tree');
    tree.append(el('span','vx-swatch-node'),el('span','vx-swatch-node'),el('span','vx-swatch-node'));sample.append(bar,tree);
    b.append(sample,el('strong','',name),el('small','',desc));if(ref)b.append(el('small','vx-theme-reference',ref));
    b.onclick=()=>{select.value=id;update();}; gallery.append(b);buttons.push(b);
  }
  for(const n of A.sizes)size.add(new Option(n+'%',String(n)));
  function field(id,title,options){const l=el('label','',title);l.htmlFor=id;const s=el('select');s.id=id;for(const [v,n] of options)s.add(new Option(n,v));preview.before(l,s);return s;}
  const font=field('vx-font','Typography',[['heritage','Theme signature (recommended)'],['system','System fonts'],['accessible','Readable sans-serif']]);
  const effects=field('vx-effects','Interactive effects',[['off','Off — instant changes'],['subtle','Subtle'],['balanced','Balanced (recommended)'],['immersive','Immersive']]);
  effects.after(el('p','muted vx-setting-note','VX.1.4 · Independent ornament and material-preserving arches. Traveling lineage and radiant exploration effects are planned for VX.2. Device reduced-motion preferences always take priority.'));
  preview.replaceChildren(el('strong','vx-preview-heading','Faithful Roots'),el('p','','Every name. Every generation. One story.'));
  const graph=el('div','vx-preview-tree');const sample1=el('span','vx-preview-node vx-preview-selected','Noah');sample1.append(el('small','','Selected person'));const sample2=el('span','vx-preview-node','Shem');sample2.append(el('small','','Son'));graph.append(sample1,el('span','vx-preview-line'),sample2);preview.append(graph,el('span','preview-accent','Sample action'));const specimen=el('p','vx-font-specimen');preview.append(specimen);const inspiration=el('p','vx-preview-reference');preview.append(inspiration);
  // Separate the catalog, preview and settings while retaining form controls.
  const layout=el('div','vx-appearance-layout'), catalog=el('section','vx-catalog'), detail=el('section','vx-detail'), fields=el('div','vx-setting-fields');
  const themeLabel=form.querySelector('label[for=expl-theme]'); const sizeLabel=form.querySelector('label[for=expl-size]');
  themeLabel.before(layout);layout.append(catalog,detail);catalog.append(themeLabel,select,gallery);
  const note=form.querySelector('.vx-setting-note');fields.append(sizeLabel,size,form.querySelector('label[for=vx-font]'),font,form.querySelector('label[for=vx-effects]'),effects,note);detail.append(preview,fields,message);
  form.querySelector('.controls.start').classList.add('vx-appearance-actions');
  function values(){return {theme:select.value,textSize:Number(size.value),font:font.value,effects:effects.value};}
  function update(){const p=values();A.paint(p,preview);preview.style.fontSize=p.textSize+'%';inspiration.textContent=A.themes.find(t=>t[0]===A.resolve(p.theme))[3];specimen.textContent='Typography: '+getComputedStyle(preview).getPropertyValue('--vx-title-font').split(',')[0].replace(/["']/g,'')+' / '+getComputedStyle(preview).getPropertyValue('--vx-ui-font').split(',')[0].replace(/["']/g,'');for(const b of buttons){b.setAttribute('aria-pressed',String(b.dataset.choice===p.theme));if(b.dataset.choice==='system')b.firstChild.dataset.theme=A.resolve('system');}message.textContent='Preview: '+A.themes.find(t=>t[0]===A.resolve(p.theme))[1]+'. Apply to use across the website.';}
  function fill(p){select.value=p.theme;size.value=String(p.textSize);font.value=p.font;effects.value=p.effects;update();}
  $('appearance-open').onclick=()=>{fill(A.get());dialog.showModal();};
  for(const field of [select,size,font,effects])field.onchange=update;
  $('expl-reset').onclick=()=>fill(A.defaults);
  $('expl-cancel').onclick=()=>dialog.close();
  form.onsubmit=e=>{e.preventDefault();try{A.apply(values());dialog.close();}catch(_){message.textContent='Your browser blocked saving. Settings have not been applied.';}};
  dialog.addEventListener('close',()=>{fill(A.get());$('appearance-open').focus();});
  A.media.addEventListener('change',()=>{if(dialog.open)update();});
  fill(A.get());
}
