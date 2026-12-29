// The source records are authoritative; this page reads a generated static index.
const $ = id => document.getElementById(id);
const el = (tag, text, cls) => { const node = document.createElement(tag); if (text !== undefined) node.textContent = text; if (cls) node.className = cls; return node; };
const normalize = value => String(value ?? '').normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();
const words = value => normalize(value).split(' ').filter(Boolean);
const PAGE = 20;
let people = new Map(), edges = new Map(), accounts, matches = [], searchable = [], page = 0, selected = '';
const forward = {
  'biological-parent':'Biological child', 'legal-parent':'Legal child', 'adoptive-parent':'Adopted child', 'parent-unspecified':'Child (parentage unspecified)', 'ancestor':'Descendant', 'genealogical-predecessor':'Genealogical successor', 'spouse':'Spouse', 'sibling':'Sibling','half-sibling':'Half-sibling','relative':'Relative','other':'Other recorded connection'
};
const reverse = {...forward, 'biological-parent':'Biological parent','legal-parent':'Legal parent','adoptive-parent':'Adoptive parent','parent-unspecified':'Parent (parentage unspecified)','ancestor':'Ancestor','genealogical-predecessor':'Genealogical predecessor'};
function label(p) { return p.disambiguation ? `${p.name} — ${p.disambiguation}` : p.name; }
function personButton(id, detailed = false) {
  const p = people.get(id), b = el('button',label(p),'person-link'); b.type='button';
  if (detailed) b.append(el('span',p.id,'record-id'));
  b.addEventListener('click',()=>choose(id,true)); return b;
}
function searchableRows() {
  return [...people.values()].map(p=>({p, name:normalize(p.name), aliases:(p.aliases || []).map(normalize), all:normalize([p.name,p.id,p.disambiguation,...(p.aliases||[]),...(p.scriptureReferences||[])].join(' '))}));
}
function search(q, filter='all') {
  const key = normalize(q), tokens=words(q);
  return searchable.filter(({p,all}) => (filter==='all'||(filter==='connected' ? edges.get(p.id).length>0 : edges.get(p.id).length===0)) && tokens.every(t=>all.includes(t)))
    .map(r=>({...r,score:!key?0:r.name===key||r.aliases.includes(key)?0:r.name.startsWith(key)||r.aliases.some(a=>a.startsWith(key))?1:2}))
    .sort((a,b)=>a.score-b.score || a.p.name.localeCompare(b.p.name) || a.p.id.localeCompare(b.p.id)).map(r=>r.p);
}
function updateDirectory(reset=true) {
  if(reset) {page=0;matches=search($('query').value,$('connection-filter').value);}
  const pages=Math.max(1,Math.ceil(matches.length/PAGE));page=Math.max(0,Math.min(page,pages-1));
  const list=$('results');list.replaceChildren();
  for(const p of matches.slice(page*PAGE,(page+1)*PAGE)) {const li=el('li'), b=personButton(p.id,true);if(p.id===selected)b.setAttribute('aria-current','true');li.append(b);list.append(li);}
  $('result-count').textContent=`${matches.length.toLocaleString()} matching records`;
  $('page-number').textContent=`Page ${page+1} of ${pages}`;$('prev').disabled=page===0;$('next').disabled=page+1>=pages;
  if(!matches.length)list.append(el('li','No matching records. Try another name or reference.'));
}
function appendField(parent,name,value) {if(value===undefined||value===null||value==='')return;const p=el('p');p.append(el('strong',`${name}: `),document.createTextNode(String(value)));parent.append(p);}
function evidence(parent,r) {
  appendField(parent,'Scripture',(r.scriptureReferences||[]).join('; '));
  appendField(parent,'Source IDs',(r.sourceIds||[]).join(', '));
  appendField(parent,'Review status',r.reviewStatus);
  appendField(parent,'Evidence certainty',r.certainty);
  if(r.notes)appendField(parent,'Notes',r.notes);
}
function connectionLabel(r,from) { return (r.fromPersonId===from?forward:reverse)[r.type] || r.type; }
function choose(id, focus=false) {
  const p=people.get(id);if(!p)return;selected=id;
  const panel=$('profile-body');panel.replaceChildren();
  $('profile-heading').textContent=label(p);
  panel.append(el('p',p.id,'record-id'));
  if(p.description)panel.append(el('p',p.description));
  appendField(panel,'Aliases',(p.aliases||[]).join(', '));appendField(panel,'Sex',p.sex);appendField(panel,'Identity certainty',p.identityCertainty);appendField(panel,'Review status',p.reviewStatus);
  appendField(panel,'Source IDs',(p.sourceIds||[]).join(', '));appendField(panel,'Notes',p.notes);
  panel.append(el('h3','Scripture references'));const refs=el('ul');for(const ref of p.scriptureReferences||[])refs.append(el('li',ref));panel.append(refs);
  const links=edges.get(id);panel.append(el('h3',`Recorded connections (${links.length})`));
  if(!links.length)panel.append(el('p','No connections are currently recorded for this person.'));
  else {const list=el('ul',undefined,'connections');for(const {other,r} of links){const li=el('li');li.append(el('strong',connectionLabel(r,id)),personButton(other,true));const detail=el('details');detail.append(el('summary','Scripture evidence and record details'));evidence(detail,r);li.append(detail);list.append(li);}panel.append(list);}
  const url=new URL(location.href);url.searchParams.set('person',id);history.replaceState(null,'',url);
  updateDirectory(false);$('path-output').textContent='';updateTargets();
  if(focus){$('profile-heading').focus();$('profile-heading').scrollIntoView({block:'start'});}
}
function updateTargets() {
  const select=$('target-select'),old=select.value;select.replaceChildren(new Option('Choose a destination',''));
  const candidates=search($('target').value).filter(p=>p.id!==selected);
  for(const p of candidates)select.add(new Option(`${label(p)} [${p.id}]`,p.id));
  if(candidates.some(p=>p.id===old))select.value=old;
  $('find-path').disabled=!candidates.length;
}
function findPath(start,end) {
  const visited=new Map([[start,null]]),queue=[start];
  for(let head=0;head<queue.length;head++){const id=queue[head];if(id===end)break;for(const edge of edges.get(id)){if(!visited.has(edge.other)){visited.set(edge.other,{from:id,r:edge.r});queue.push(edge.other);}}}
  if(!visited.has(end))return null;
  const path=[];let id=end;while(id!==start){const step=visited.get(id);path.push({...step,to:id});id=step.from;}return path.reverse();
}
function renderPath(){
  const out=$('path-output'),target=$('target-select').value;out.replaceChildren();
  if(!target){out.textContent='Choose a destination record first.';return;}
  const path=findPath(selected,target);if(!path){out.textContent='No path exists in the current recorded database. This does not rule out a relationship.';return;}
  out.append(el('p',`${path.length} recorded link${path.length===1?'':'s'} (one shortest path).`));const list=el('ol',undefined,'path-list');
  for(const step of path){const li=el('li');li.append(el('p',`${label(people.get(step.from))} → ${connectionLabel(step.r,step.from)} → ${label(people.get(step.to))}`));evidence(li,step.r);list.append(li);}out.append(list);
}
function renderGenealogy(){
  const a=accounts.accounts.find(a=>a.accountId===$('genealogy-select').value),out=$('genealogy-body');out.replaceChildren();if(!a)return;
  out.append(el('h3',a.passage));appendField(out,'Reading order',a.direction);appendField(out,'Review status',a.reviewStatus);appendField(out,'Research notes',a.notes);
  const list=el('ol');for(const e of a.entries){const li=el('li');li.append(personButton(e.personId),el('span',` — ${e.namedReferences.join('; ')}`));list.append(li);}out.append(list);
  const extra=accounts.supplementalMentions?.[a.accountId];if(extra){out.append(el('h3','Additional named entries in this account'));for(const [ref,ids] of Object.entries(extra)){out.append(el('p',ref));const ul=el('ul');for(const id of ids){const li=el('li');li.append(personButton(id));ul.append(li);}out.append(ul);}}
}
async function init(){
  try{
    const response=await fetch(new URL('../app-data/explorer.json',import.meta.url));if(!response.ok)throw Error(`HTTP ${response.status}`);
    const data=await response.json();if(data.formatVersion!==1||!Array.isArray(data.people)||!Array.isArray(data.relationships))throw Error('Unsupported data format');
    for(const p of data.people){if(!p.id||people.has(p.id))throw Error('Duplicate/missing person ID');people.set(p.id,p);edges.set(p.id,[]);}
    const relIds=new Set();for(const r of data.relationships){if(relIds.has(r.id)||!people.has(r.fromPersonId)||!people.has(r.toPersonId))throw Error('Invalid relationship record');relIds.add(r.id);edges.get(r.fromPersonId).push({other:r.toPersonId,r});edges.get(r.toPersonId).push({other:r.fromPersonId,r});}
    for(const list of edges.values())list.sort((a,b)=>label(people.get(a.other)).localeCompare(label(people.get(b.other)))||a.r.id.localeCompare(b.r.id));
    accounts=data.genealogyResearch;for(const a of accounts.accounts)$('genealogy-select').add(new Option(a.passage,a.accountId));
    searchable=searchableRows();
    $('query').addEventListener('input',()=>updateDirectory());$('connection-filter').addEventListener('change',()=>updateDirectory());$('prev').addEventListener('click',()=>{page--;updateDirectory(false);});$('next').addEventListener('click',()=>{page++;updateDirectory(false);});
    $('target').addEventListener('input',updateTargets);$('find-path').addEventListener('click',renderPath);$('genealogy-select').addEventListener('change',renderGenealogy);
    updateDirectory();const requested=new URL(location.href).searchParams.get('person');choose(people.has(requested)?requested:people.has('adam')?'adam':matches[0].id);renderGenealogy();
    $('load-status').textContent=`${people.size.toLocaleString()} person records · ${relIds.size.toLocaleString()} recorded connections · ${accounts.accounts.length} research genealogy accounts`;
    $('workspace').hidden=false;
  }catch(err){console.error(err);$('load-status').textContent='The explorer could not load its database. Check the deployment or reload the page. No records have been changed.';}
}
init();
