// hrubá kontrola: skript stránky doběhne na mapě i v každé pohádce (bez prohlížeče)
const h=require('fs').readFileSync('index.html','utf8');
const js=[...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
const el=()=>new Proxy({style:{},dataset:{},classList:{toggle(){},add(){}},append(){},scrollIntoView(){}},{get:(t,k)=>k in t?t[k]:undefined,set:(t,k,v)=>(t[k]=v,true)});
for(const hash of ['',...require('./pohadky.json').map(x=>'#'+x.id)]){const ids={};const g={location:{hash},window:{},navigator:{},addEventListener(){},scrollTo(){},document:{getElementById:i=>ids[i]=ids[i]||el(),createElement:el,querySelector:s=>ids[s]=ids[s]||el(),querySelectorAll:()=>[]}};
 const Match=require('./match.js');new Function(...Object.keys(g),'Match',js[1])(...Object.values(g),Match);
 console.log(hash||'mapa','ok, mapa zobrazena:',ids.home?.hidden===false)}
