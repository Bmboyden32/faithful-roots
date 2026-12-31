// Development 8: compact visible family units and independent orthogonal connector lanes.
// The layout consumes existing records only. A shared rail is allowed only within
// one recorded parent/family combination; crossings between families are not junctions.
export function layoutFamilies({nodes,links,allLinks,geometry,root,parent,bio,familyOf,account=false}){
 const {w,h,gap,level,pad}=geometry, rowGap=Math.max(30,gap), unit=w+gap;
 const byId=new Map(nodes.map(n=>[n.id,n]));
 const incoming=new Map(),outgoing=new Map();
 for(const l of allLinks){if(!parent(l.r)&&!account)continue; if(!incoming.has(l.b.id))incoming.set(l.b.id,[]);incoming.get(l.b.id).push(l);if(!outgoing.has(l.a.id))outgoing.set(l.a.id,[]);outgoing.get(l.a.id).push(l);}
 const family=n=>{if(!account&&familyOf){const key=familyOf(n.id);if(key)return key;}const ps=incoming.get(n.id)||[],bs=ps.filter(l=>bio(l.r));return (bs.length?bs:ps).map(l=>l.a.id).sort().join('|')||'@'+n.id;};
 // Household adjacency is based only on recorded spouses or co-parents.
 const household=new Map(),adj=new Map(nodes.map(n=>[n.id,new Set()]));
 const pair=(a,b)=>{if(a===b||!byId.has(a)||!byId.has(b)||byId.get(a).logicalRow!==byId.get(b).logicalRow)return;adj.get(a).add(b);adj.get(b).add(a);};
 if(!account){for(const l of links)if(l.r.type==='spouse'&&l.r.certainty==='explicit')pair(l.a.id,l.b.id);for(const ps of incoming.values()){const ids=ps.filter(l=>bio(l.r)).map(l=>l.a.id);if(ids.length===2)pair(...ids);}}
 for(const n of nodes){if(household.has(n.id)||!adj.get(n.id).size)continue;const seen=new Set([n.id]),q=[n.id];for(let i=0;i<q.length;i++)for(const id of adj.get(q[i]))if(!seen.has(id)){seen.add(id);q.push(id);}const score=id=>adj.get(id).size*100+(outgoing.get(id)||[]).length;const leader=q.sort((a,b)=>score(b)-score(a)||byId.get(a).originalX-byId.get(b).originalX||a.localeCompare(b))[0];const ordered=[leader],remaining=new Set(q.filter(id=>id!==leader));while(remaining.size){const next=[...remaining].sort((a,b)=>Number(adj.get(ordered.at(-1)).has(b))-Number(adj.get(ordered.at(-1)).has(a))||Number(adj.get(leader).has(b))-Number(adj.get(leader).has(a))||byId.get(a).originalX-byId.get(b).originalX||a.localeCompare(b))[0];ordered.push(next);remaining.delete(next);}const key=ordered.join('|');ordered.forEach((id,i)=>household.set(id,{key,index:i}));}
 const groups=new Map(),rows=new Map();
 // The inventory's logical levels are assigned before its old terminal lists are positioned.
 for(const n of nodes){n.row=n.logicalRow;n.h=h;n.stackRail=null;n.n.classList.remove('ft4-list-person');n.family=family(n);n.n.dataset.familyParents=n.family.startsWith("@")?"":n.family;if(!rows.has(n.row))rows.set(n.row,[]);const signature=(incoming.get(n.id)||[]).map(l=>l.a.id+':'+l.r.type).sort().join('|');const key=n.row+'::'+n.family+'::'+signature+(household.has(n.id)?'::household:'+n.id:'');if(!groups.has(key)){const g={key,items:[],row:n.row};groups.set(key,g);rows.get(n.row).push(g);}groups.get(key).items.push(n);}
 const sorted=[...rows.keys()].sort((a,b)=>a-b),ri=new Map(sorted.map((v,i)=>[v,i]));
 const canStack=n=>!household.has(n.id)&&!(outgoing.get(n.id)||[]).some(l=>byId.has(l.b.id))&&!links.some(l=>!parent(l.r)&&(l.a===n||l.b===n))&&(incoming.get(n.id)||[]).filter(l=>byId.has(l.a.id)).every(l=>ri.get(n.row)===ri.get(l.a.row)+1);
 // In mixed families, stack only terminal siblings without lateral relationships.
 for(const g of [...groups.values()]){const eligible=g.items.filter(canStack);if(!account&&eligible.length>=2&&eligible.length<g.items.length){g.items=g.items.filter(n=>!eligible.includes(n));const sub={key:g.key+':terminal',row:g.row,items:eligible};groups.set(sub.key,sub);rows.get(g.row).push(sub);}}
 for(const g of groups.values()){
   g.items.sort((a,b)=>a.originalX-b.originalX||a.originalY-b.originalY||a.id.localeCompare(b.id));
   // Keep terminal families compact, without stacking nodes that have lateral links or visible descendants.
   const stack=!account&&g.items.length>=2&&g.items.every(canStack);
   g.stack=stack;g.per=stack?(sorted.length>=9?Math.min(4,Math.max(2,Math.ceil(Math.sqrt(g.items.length)))):rows.get(g.row).reduce((n,b)=>n+b.items.length,0)>=24?Math.min(5,g.items.length):Math.min(4,Math.max(2,Math.ceil(Math.sqrt(g.items.length))))):1;
   g.cols=Math.ceil(g.items.length/g.per);g.width=g.cols*w+(g.cols-1)*(gap+12)+(stack?36:0);g.height=stack?g.per*(h*.73+8)-8:h;
   for(const [i,n] of g.items.entries()){n.h=stack?h*.73:h;n.n.classList.toggle('ft4-list-person',stack);n.group=g;n.offsetX=(stack?18:0)+Math.floor(i/g.per)*(w+gap+12);n.offsetY=(i%g.per)*(n.h+8);}
 }
 const center=n=>n.x+w/2;
 const mean=a=>a.reduce((s,x)=>s+x,0)/Math.max(1,a.length);
 const parents=g=>[...new Set(g.items.flatMap(n=>(incoming.get(n.id)||[]).map(l=>l.a.id)))].map(id=>byId.get(id)).filter(n=>n&&n.row<g.row);
 const childNodes=g=>[...new Set(g.items.flatMap(n=>(outgoing.get(n.id)||[]).map(l=>l.b.id)))].map(id=>byId.get(id)).filter(n=>n&&n.row>g.row);
 function pack(row,desired,order=false){
   if(order){const blocks=new Map();for(const g of row){const hh=household.get(g.items[0].id),key=hh?'household:'+hh.key:'group:'+g.key;if(!blocks.has(key))blocks.set(key,[]);blocks.get(key).push(g);}const ordered=[...blocks.values()].sort((a,b)=>mean(a.map(desired))-mean(b.map(desired))||Math.min(...a.flatMap(g=>g.items.map(n=>n.originalX)))-Math.min(...b.flatMap(g=>g.items.map(n=>n.originalX))));row.splice(0,row.length,...ordered.flatMap(gs=>gs.sort((a,b)=>(household.get(a.items[0].id)?.index||0)-(household.get(b.items[0].id)?.index||0))));}
   let x=0;for(const g of row){g.left=x;x+=g.width+rowGap;}
   // A rigid, compact row, shifted toward its connected parents/children. No hidden subtree widths.
   const shift=mean(row.map(g=>desired(g)-g.left-g.width/2));
   for(const g of row){g.left+=shift;for(const n of g.items){n.x=g.left+n.offsetX;if(g.stack)n.stackRail=n.x-13;}}
 }
 for(const n of nodes)n.x=n.originalX;
 // Parent-pair identity forms the group, including when one parent is outside this view.
 // Sort by connected family position, not an invisible descendant's subtree extent.
 for(const r of sorted){const row=rows.get(r);pack(row,g=>{const ps=parents(g);return ps.length?mean(ps.map(center)):mean(g.items.map(n=>n.originalX+w/2));},true);}
 // Pull upper rows toward their visible children without changing family ordering.
 for(const r of [...sorted].reverse()){const row=rows.get(r);pack(row,g=>{const cs=childNodes(g);return cs.length?mean(cs.map(center)):g.left+g.width/2;});}
 // Center around anchor in scene coordinates. Horizontal extent uses visible nodes only.
 const minX=Math.min(...nodes.map(n=>n.x));for(const n of nodes){n.x-=minX;if(n.stackRail!=null)n.stackRail-=minX;}
 const right=Math.max(...nodes.map(n=>n.x+w));
 // Ports for independent parent-family routes. A parent with several families has separate exits.
 const isParent=l=>parent(l.r)||account;
 const sharedPair=l=>{if(account||!bio(l.r))return '';const ps=(incoming.get(l.b.id)||[]).filter(x=>bio(x.r));const ids=[...new Set(ps.map(x=>x.a.id))].sort();if(ids.length!==2||l.b.family!==ids.join('|')||ps.some(x=>!byId.has(x.a.id)||ri.get(x.a.row)+1!==ri.get(l.b.row)))return '';return ids.join('|');};
 const routes=links.map(l=>({l,group:isParent(l)?`P:${sharedPair(l)||l.a.id}:${l.b.family}:${l.r.type}`:`L:${l.r.id}`,a:l.a,b:l.b}));
 const exits=new Map(),entries=new Map();
 const add=(m,n,g)=>{if(!m.has(n.id))m.set(n.id,new Set());m.get(n.id).add(g);};
 for(const q of routes){const down=isParent(q.l)&&ri.get(q.b.row)===ri.get(q.a.row)+1;add(down?exits:entries,q.a,q.group);add(entries,q.b,q.group);}
 function port(n,m,key){const gs=[...(m.get(n.id)||[])].sort(),i=gs.indexOf(key);return n.x+w/2+(i-(gs.length-1)/2)*Math.min(17,w/(gs.length+1));}
 const gapTracks=new Map();
 function track(gapId,key,x1,x2){if(!gapTracks.has(gapId))gapTracks.set(gapId,new Map());const m=gapTracks.get(gapId),a=Math.min(x1,x2)-5,b=Math.max(x1,x2)+5;const old=m.get(key);if(old){old.lo=Math.min(old.lo,a);old.hi=Math.max(old.hi,b);return old;}const t={lo:a,hi:b,key,lane:0};m.set(key,t);return t;}
 let outside=0;
 for(const q of routes){const a=ri.get(q.a.row),b=ri.get(q.b.row);q.ax=port(q.a,isParent(q.l)&&b===a+1?exits:entries,q.group);q.bx=port(q.b,entries,q.group);q.ar=a;q.br=b;
   if(isParent(q.l)&&b===a+1){q.kind='down';if(q.b.stackRail!=null){const gs=[...(entries.get(q.b.id)||[])].sort();const ix=gs.indexOf(q.group);q.stackRight=ix%2===1;q.bx=q.stackRight?q.b.x+w+13+Math.floor(ix/2)*5:q.b.stackRail-Math.floor(ix/2)*5;}q.t=track(a,q.group,q.ax,q.bx);}
   else if(!isParent(q.l)&&a===b&&!q.a.group.stack&&!q.b.group.stack){const lo=Math.min(q.a.x,q.b.x),hi=Math.max(q.a.x,q.b.x);const between=nodes.some(n=>n.row===q.a.row&&n.x>lo&&n.x<hi);const pair=routes.filter(z=>(z.a===q.a&&z.b===q.b)||(z.a===q.b&&z.b===q.a));if(!between&&hi-lo<=w+gap+15&&pair.length===1)q.kind='adjacent';else{q.kind='same';q.t=track(a-1,q.group,q.ax,q.bx);}}
   else{q.kind='outer';q.rail=right+24+(outside++)*10;const fromGap=a-1,toGap=b-1;q.t=track(fromGap,q.group+':from',q.ax,q.rail);q.u=track(toGap,q.group+':to',q.bx,q.rail);}
 }
 for(const m of gapTracks.values()){const end=[];for(const t of [...m.values()].sort((a,b)=>a.lo-b.lo||a.hi-b.hi||a.key.localeCompare(b.key))){let lane=end.findIndex(x=>x<t.lo);if(lane<0)lane=end.length;end[lane]=t.hi;t.lane=lane;}m.count=end.length;}
 const rowHeights=sorted.map(r=>Math.max(...rows.get(r).map(g=>g.height)));
 const channel=g=>Math.max(32,18+(gapTracks.get(g)?.count||0)*10);
 const tops=[];let y=channel(-1);for(let i=0;i<sorted.length;i++){tops[i]=y;for(const g of rows.get(sorted[i]))for(const n of g.items)n.y=y+n.offsetY;y+=rowHeights[i]+channel(i);}
 const laneY=(g,t)=>g<0?tops[0]-9-t.lane*10:tops[g]+rowHeights[g]+9+t.lane*10;
 // The lane below a row is after its tallest stack. Only stacks with no outgoing edges are used.
 for(const q of routes){const {a,b,ax,bx,ar,br}=q;let pts;
   if(q.kind==='down'){const ly=laneY(ar,q.t);pts=[[ax,a.y+a.h],[ax,ly],[bx,ly]];if(b.stackRail!=null)pts.push([bx,b.y+b.h/2],[q.stackRight?b.x+w:b.x,b.y+b.h/2]);else pts.push([bx,b.y]);}
   else if(q.kind==='adjacent'){const left=a.x<b.x?a:b,rightNode=left===a?b:a;pts=[[left.x+w,left.y+left.h/2],[rightNode.x,rightNode.y+rightNode.h/2]];}
   else if(q.kind==='same'){const ly=laneY(ar-1,q.t);pts=[[ax,a.y],[ax,ly],[bx,ly],[bx,b.y]];}
   else{const ly=laneY(ar-1,q.t),ty=laneY(br-1,q.u);pts=[[ax,a.y],[ax,ly],[q.rail,ly],[q.rail,ty],[bx,ty],[bx,b.y]];}
   q.points=pts;
 }
 // Translate to positive scene coordinates, including exterior lanes and top connectors.
 const dx=pad,dy=pad;for(const n of nodes){n.x+=dx;n.y+=dy;}
 for(const q of routes)q.points=q.points.map(([x,y])=>[x+dx,y+dy]);
 // Break horizontal strokes where they cross an unrelated vertical stroke. Shared
 // branches from exactly the same recorded parent/family keep their junctions.
 const vertical=[];for(const q of routes)for(let i=1;i<q.points.length;i++){const [x,y]=q.points[i-1],[x2,y2]=q.points[i];if(x===x2&&y!==y2)vertical.push({x,lo:Math.min(y,y2),hi:Math.max(y,y2),group:q.group});}
 const paths=new Map();for(const q of routes){let d=`M${q.points[0].join(' ')}`;for(let i=1;i<q.points.length;i++){const [x,y]=q.points[i-1],[x2,y2]=q.points[i];if(y===y2&&x!==x2){const sign=Math.sign(x2-x),cuts=[...new Set(vertical.filter(v=>v.group!==q.group&&v.x>Math.min(x,x2)+6&&v.x<Math.max(x,x2)-6&&y>v.lo&&y<v.hi).map(v=>v.x))].sort((a,b)=>sign*(a-b));let end=x;for(const c of cuts){const before=c-sign*3.5,after=c+sign*3.5;if(sign*(before-end)>0){d+=` H${before} M${after} ${y}`;end=after;}}d+=` H${x2}`;}else d+=` L${x2} ${y2}`;}paths.set(q.l.r.id,{d,group:q.group,points:q.points});}
 const contentW=Math.max(right+dx,...routes.flatMap(q=>q.points.map(p=>p[0])))+pad,contentH=Math.max(...nodes.map(n=>n.y+n.h),...routes.flatMap(q=>q.points.map(p=>p[1])))+pad;
 return {paths,contentW,contentH};
}
