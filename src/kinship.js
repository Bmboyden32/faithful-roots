// Selection-relative kinship. Never traverse spouse, legal, uncertain or genealogy edges as biological ancestry.
export function createKinship(people,edges,roles){
 const explicit=r=>r.certainty==='explicit'&&r.type==='biological-parent';
 const parents=id=>(edges.get(id)||[]).filter(e=>explicit(e.r)&&e.r.toPersonId===id);
 const direct=(a,b)=>(edges.get(a)||[]).filter(e=>e.other===b).map(e=>e.r);
 const sexWord=(id,m,f,u)=>people.get(id)?.sex==='male'?m:people.get(id)?.sex==='female'?f:u;
 const special={
 'abraham-relative-lot':['Nephew','Uncle','extended'],
 'amram-father-of-moses-relative-jochebed':['Aunt','Nephew','extended'],
 'annas-relative-caiaphas':['Son-in-law','Father-in-law','affinity'],
 'hanamel-relative-jeremiah-prophet':['Cousin','Cousin','extended'],
 'judah-son-of-jacob-relative-tamar-daughter-in-law-of-judah':['Daughter-in-law','Father-in-law','affinity'],
 'mark-in-colossians-relative-barnabas':['Cousin','Cousin','extended'],
 'shallum-uncle-of-jeremiah-relative-jeremiah-prophet':['Nephew','Uncle','extended'],
 'uzziel-son-of-kohath-relative-aaron':['Nephew','Uncle','extended'],
 'jethro-other-moses':['Son-in-law','Father-in-law','affinity'],
 'putiel-other-eleazar-son-of-aaron':['Son-in-law','Father-in-law','affinity'],
 'eliphaz-son-of-esau-other-timna-concubine-of-eliphaz':['Concubine','Partner','spouse'],
 'nahor-son-of-terah-other-reumah':['Concubine','Partner','spouse'],
 'manaen-other-herod-tetrarch-of-galilee':['Foster brother','Foster brother','care']};
 function category(r){if(r.certainty!=='explicit')return 'uncertain';if(special[r.id])return special[r.id][2];return ({'biological-parent':'bio','spouse':'spouse','sibling':'sibling','half-sibling':'sibling','adoptive-parent':'care','legal-parent':'care','parent-unspecified':'uncertain','ancestor':'genealogy','genealogical-predecessor':r.id==='joseph-husband-of-mary-genealogical-predecessor-jesus-christ'?'care':'genealogy','relative':'extended','other':'other'})[r.type]||'other';}
 function directRoles(a,b){return direct(a,b).map(r=>({text:(special[r.id]&&r.certainty==='explicit'?special[r.id][r.fromPersonId===a?0:1]:roles([r],a,b).join(' · '))||'Recorded connection',kind:category(r),derived:false,refs:r.scriptureReferences||[],ids:[r.id]}));}
 const ancestryCache=new Map(); function ancestry(id){if(ancestryCache.has(id))return ancestryCache.get(id);const out=new Map([[id,{n:0,rs:[]}]]),q=[id];while(q.length){const cur=q.shift(),v=out.get(cur);if(v.n>=8)continue;for(const e of parents(cur)){if(out.has(e.other))continue;out.set(e.other,{n:v.n+1,rs:[...v.rs,e.r]});q.push(e.other);}}ancestryCache.set(id,out);return out;}
 function labels(a,b){if(a===b)return [{text:'Selected person',kind:'selected',derived:false,refs:[],ids:[]}];const result=directRoles(a,b);const add=(text,kind,rs)=>{if(!text||result.some(v=>v.text===text))return;result.push({text,kind,derived:true,refs:[...new Set(rs.flatMap(r=>r.scriptureReferences||[]))],ids:[...new Set(rs.map(r=>r.id))]});};
 const A=ancestry(a),B=ancestry(b);const word=(m,f,u)=>sexWord(b,m,f,u);const ap=A.get(b),bp=B.get(a);const grand=(n,m,f,u)=>n===2?word('Grand'+m,'Grand'+f,'Grand'+u):n===3?word('Great-grand'+m,'Great-grand'+f,'Great-grand'+u):word('Ancestor','Ancestor','Ancestor');
 if(ap?.n>=2&&!result.some(v=>v.kind==='bio'))add(grand(ap.n,'father','mother','parent'),'extended',ap.rs);
 if(bp?.n>=2&&!result.some(v=>v.kind==='bio'))add(bp.n===2?word('Grandson','Granddaughter','Grandchild'):bp.n===3?word('Great-grandson','Great-granddaughter','Great-grandchild'):'Descendant','extended',bp.rs);
 if(!ap&&!bp){const common=[...A].filter(([id])=>B.has(id)).map(([id,v])=>({a:v,b:B.get(id)})).sort((u,v)=>u.a.n+u.b.n-v.a.n-v.b.n);const c=common[0];if(c){const x=c.a.n,y=c.b.n,rs=[...c.a.rs,...c.b.rs];if(x===1&&y===1&&!result.some(v=>v.kind==='sibling')){const aa=parents(a),bb=parents(b),shared=aa.filter(e=>bb.some(f=>f.other===e.other));const both=shared.length>=2,half=shared.length===1&&new Set(aa.map(e=>e.other)).size===2&&new Set(bb.map(e=>e.other)).size===2;add(half?word('Half-brother','Half-sister','Half-sibling'):word('Brother','Sister','Sibling')+(both?'':' (shared parent)'),'sibling',[...aa.filter(e=>shared.some(f=>f.other===e.other)).map(e=>e.r),...bb.filter(e=>shared.some(f=>f.other===e.other)).map(e=>e.r),...(half?[...aa,...bb].map(e=>e.r):[])]);}else if(x===1&&y===2)add(word('Nephew','Niece','Sibling’s child'),'extended',rs);else if(x===2&&y===1)add(word('Uncle','Aunt','Parent’s sibling'),'extended',rs);else if(x===2&&y===2)add('First cousin','extended',rs);else if(x>0&&y>0&&Math.min(x,y)>=2){const degree=Math.min(x,y)-1,removed=Math.abs(x-y);add(`Cousin (degree ${degree}${removed?`, ${removed} removed`:''})`,'extended',rs);}}}
 // Explicit sibling designations can establish an uncle/niece relationship without inventing a second parent.
 for(const e of parents(b))for(const s of direct(a,e.other))if(s.certainty==='explicit'&&['sibling','half-sibling'].includes(s.type))add(word('Nephew','Niece','Sibling’s child'),'extended',[s,e.r]);
 for(const e of parents(a))for(const s of direct(b,e.other))if(s.certainty==='explicit'&&['sibling','half-sibling'].includes(s.type))add(word('Uncle','Aunt','Parent’s sibling'),'extended',[s,e.r]);
 // Co-parenting is not a marriage assertion.
 if(!result.some(v=>v.kind==='spouse')){const ac=(edges.get(a)||[]).filter(e=>explicit(e.r)&&e.r.fromPersonId===a);for(const e of ac){const q=direct(b,e.other).find(r=>explicit(r)&&r.fromPersonId===b);if(q){add('Recorded co-parent','bio',[e.r,q]);break;}}}
 if(result.some(v=>v.text!=='Relative'))return result.filter(v=>v.text!=='Relative'||result.length===1);return result;
 }
 return {labels,category};
}
