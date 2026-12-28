const M=require('./match.js'), S=require('./koblizek.json');
const words=[];const cues=[];
for(const p of S.paragraphs) for(const t of p.replace(/\{([^|}]+)\|[^}]+\}/g,(m,w)=>w+'§').split(/\s+/)){const n=M.norm(t);if(!n)continue;words.push(n);if(t.includes('§'))cues.push(words.length-1)}
function run(drop){let pos=0,seed=1;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 for(let i=0;i<words.length;i+=6){const h=words.slice(i,i+6).filter(()=>rnd()>drop);pos=M.advance(words,pos,h);if(pos>i+6+1)return 'PREDBEHL u '+i+' -> '+pos}
 return pos+'/'+words.length}
console.log('presne',run(0),'| 15% vypadku',run(.15),'| 30% vypadku',run(.3),'| zvuku',cues.length);
console.log('cizi recnik', M.advance(words,0,M.tokens('mami kdy bude večeře já mám hlad')));
