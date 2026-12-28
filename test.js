const M=require('./match.js'), ALL=require('./pohadky.json');
for(const S of ALL){const words=[];let cues=0;
 for(const p of S.paragraphs) for(const t of p.replace(/\{([^|}]+)\|[^}]+\}/g,(m,w)=>w+'§').split(/\s+/)){const n=M.norm(t);if(!n)continue;words.push(n);if(t.includes('§'))cues++}
 const res=[];
 for(const drop of [0,.15,.3]) for(let s=1;s<=30;s++){let pos=0,seed=s*7919,early=0,lag=0;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
  for(let i=0;i<words.length;i+=6){pos=M.advance(words,pos,words.slice(i,i+6).filter(()=>rnd()>drop));early=Math.max(early,pos-Math.min(words.length,i+6));lag=Math.max(lag,Math.min(words.length,i+6)-pos)}
  if(early>1||words.length-pos>6)res.push({drop,s,early,lag,end:pos})}
 console.log(S.id,'slov',words.length,'zvuku',cues,'selhani',res.length,'z 90',JSON.stringify(res.slice(0,3)))}
