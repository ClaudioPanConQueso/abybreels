import {Resvg} from '@resvg/resvg-js';
import fs from 'fs';
import {operador} from './operador-tecnico.mjs';
import {mascotaMinimalista} from './mascota-minimalista.mjs';
const man=JSON.parse(fs.readFileSync(process.argv[2]));
const out=process.argv[3];
let n=0;
for(const m of man){
  const f=`${out}/${m.k}.png`;
  if(fs.existsSync(f))continue;
  const g=m.who==='AB'?mascotaMinimalista(m.p):operador(m.p);
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-220 -470 440 520">${g}</svg>`;
  fs.writeFileSync(f,new Resvg(svg,{fitTo:{mode:'width',value:Math.round(440*m.s)}}).render().asPng());n++;
}
console.log('renderizados',n);
