// Numerical regression against all saved experiments and static-site integrity.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(import.meta.url);
const sim=require(path.join(root,'docs/site/simulator.js'));
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const data=JSON.parse(read('docs/site/results.json'));
const html=read('docs/index.html');
const close=(actual,expected,message)=>assert.ok(Math.abs(actual-expected)<1e-8,`${message}: ${actual} != ${expected}`);
const key=r=>`${r.seed}/${r.mixer}/${r.layers}`;

assert.equal(data.rows.length,80);
assert.equal(new Set(data.rows.map(key)).size,80);
const originals=[...JSON.parse(read('results/experiments_10_instances.json')).results,...JSON.parse(read('results/xy_deeper.json')).results];
for(const row of data.rows){
  const original=originals.find(r=>key(r)===key(row));
  assert.deepEqual(row.best,original.best,`Stale web data: ${key(row)}`);
  assert.deepEqual(row.angles,original.angles,`Stale angles: ${key(row)}`);
  const coordinates=data.instances.find(i=>i.seed===row.seed).coordinates;
  const p=sim.problem(coordinates);
  close(p.optimum,row.optimum,`Classical optimum ${key(row)}`);
  assert.equal(p.valid.size,6);
  const initial=sim.run(p,row.mixer,[]);
  close(initial.p_valid,row.initial.p_valid,`Initial validity ${key(row)}`);
  const result=sim.run(p,row.mixer,row.angles);
  for(const metric of ['energy','p_valid','p_opt','valid_relative_gap']) close(result[metric],row.best[metric],`${metric} ${key(row)}`);
  close(result.norm,1,`Normalization ${key(row)}`);
  const phaseOnly=sim.run(p,row.mixer,[.793,0]);
  close(phaseOnly.p_opt,initial.p_opt,`Cost phases preserve probabilities ${key(row)}`);
  if(row.mixer==='Row-Swap') close(sim.run(p,row.mixer,[.813,1.207,2.839,.371]).p_valid,1,`Row-Swap invariant ${key(row)}`);
}
const window={};vm.runInNewContext(read('docs/site/data.js'),{window});
assert.equal(JSON.stringify(window.QAOA_DATA),JSON.stringify(data),'Data download and browser bundle differ');

// Reconcile summaries with the raw experiment records, including resources.
for(const summary of data.summary){
  const rows=data.rows.filter(r=>r.mixer===summary.mixer&&r.layers===summary.layers);
  for(const metric of ['p_opt','p_valid']) close(summary[metric],rows.reduce((s,r)=>s+r.best[metric],0)/rows.length,`Summary ${summary.mixer}/${summary.layers}/${metric}`);
  close(summary.cx_mean,rows.reduce((s,r)=>s+r.total.cx,0)/rows.length,'CX mean');
  assert.equal(summary.cx_min,Math.min(...rows.map(r=>r.total.cx)));
  assert.equal(summary.cx_max,Math.max(...rows.map(r=>r.total.cx)));
}
const fmt=(v,n=2)=>v.toLocaleString('ca-ES',{minimumFractionDigits:n,maximumFractionDigits:n});
const percent=v=>fmt(v*100)+'%';
const plain=text=>text.replace(/<[^>]*>/g,'').trim();
function tableRows(caption){
  const escaped=caption.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  const match=html.match(new RegExp(`<caption>${escaped}</caption>[\\s\\S]*?<tbody>([\\s\\S]*?)</tbody>`));
  assert.ok(match,`Missing table ${caption}`);
  return [...match[1].matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(row=>[...row[1].matchAll(/<t[dh][^>]*>([\s\S]*?)<\/t[dh]>/g)].map(cell=>plain(cell[1])));
}
for(const cells of tableRows('Mitjanes sobre les deu instàncies')){
  const summary=data.summary.find(r=>`${r.mixer} · p = ${r.layers}`===cells[0]);
  const validity=Math.abs(summary.p_valid-1)<1e-10?'100%':percent(summary.p_valid);
  assert.deepEqual(cells.slice(1),[validity,percent(summary.p_opt),percent(summary.valid_gap)],`Editorial main table is stale: ${cells[0]}`);
}
const range=values=>Math.min(...values)===Math.max(...values)?fmt(values[0],0):`${fmt(Math.min(...values),0)}–${fmt(Math.max(...values),0)}`;
for(const cells of tableRows('Ampliació de XY i referències Row-Swap')){
  const rows=data.rows.filter(r=>`${r.mixer} · p = ${r.layers}`===cells[0]);
  const mean=rows.reduce((s,r)=>s+r.best.p_opt,0)/rows.length;
  assert.deepEqual(cells.slice(1),[percent(mean),range(rows.map(r=>r.total.cx)),range(rows.map(r=>r.total.depth))],`Editorial resources table is stale: ${cells[0]}`);
}
for(const [i,cells] of tableRows('XY · p = 7 · només tres instàncies').entries()){
  const row=data.budget[i];
  assert.deepEqual(cells,[fmt(row.limit,0),percent(row.p_opt),percent(row.normalized_energy)],'Editorial budget table is stale');
}

const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
assert.equal(ids.length,new Set(ids).size,'Duplicate HTML IDs');
for(const match of html.matchAll(/(?:href|src)="([^"]+)"/g)){
  const target=match[1];
  if(/^(https?:|data:|mailto:)/.test(target))continue;
  if(target.startsWith('#'))assert.ok(ids.includes(target.slice(1)),`Missing anchor ${target}`);
  else assert.ok(fs.existsSync(path.resolve(root,'docs',target)),`Missing local asset ${target}`);
}
for(const match of read('docs/site/app.js').matchAll(/\$\('([^']+)'\)/g))assert.ok(ids.includes(match[1]),`Missing app target ${match[1]}`);
for(const file of ['inter-latin-variable.woff2','source-serif-4-latin-variable.woff2'])assert.equal(fs.readFileSync(path.join(root,'docs/site/fonts',file)).toString('ascii',0,4),'wOF2');
assert.ok(!html.includes('\uFFFD'),'Invalid UTF-8 replacement character');
assert.ok(fs.existsSync(path.join(root,'docs/.nojekyll')));
console.log('PASS: 80 saved configurations reproduced within 1e-8; exact optima, normalization, phases and Row-Swap validity.');
console.log('PASS: data bundle, all editorial tables, local links, anchors, controls and font files.');
console.log('Browser rendering and user interaction still require a browser preview.');
