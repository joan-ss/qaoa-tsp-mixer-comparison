(function () {
  'use strict';
  const data = window.QAOA_DATA, sim = window.QaoaLab;
  const motion = window.QaoaMotion;
  const $ = id => document.getElementById(id);
  const fmt = (v, digits=2) => v.toLocaleString('ca-ES', {minimumFractionDigits:digits, maximumFractionDigits:digits});
  const pct = v => fmt(v*100) + '%';
  const clamp = v => Math.max(0, Math.min(1, v));
  const colors = {XY:'#7150a2', 'Row-Swap':'#1f5fae'};
  const esc = text => String(text).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const instance = seed => data.instances.find(d => d.seed === Number(seed));
  const problems = new Map(data.instances.map(d => [d.seed, sim.problem(d.coordinates)]));
  const getProblem = seed => problems.get(Number(seed));
  document.querySelectorAll('[data-seeds]').forEach(select => {
    select.innerHTML = data.instances.map(d => `<option value="${d.seed}">Llavor ${d.seed}</option>`).join('');
  });

  function matrix(rows, variant='') {
    const sums = [0,1,2].map(c => rows.reduce((sum,r) => sum+r[c],0));
    return `<table class="matrix ${variant}" aria-label="Matriu ciutat-posició"><thead><tr><th scope="col">Ciutat</th>${[1,2,3].map(c=>`<th scope="col">Pos. ${c}</th>`).join('')}</tr></thead><tbody>${rows.map((r,i)=>`<tr><th scope="row">${i+1}</th>${r.map((v,c)=>`<td class="${v?'on':''} ${sums[c]!==1?'conflict':''}">${v}</td>`).join('')}</tr>`).join('')}</tbody><tfoot><tr><th scope="row">Suma</th>${sums.map(n=>`<th class="${n!==1?'invalid':''}">${n}</th>`).join('')}</tr></tfoot></table>`;
  }
  function routeMatrix(route) {return [1,2,3].map(city => route.slice(1).map(c => +(c===city)));}
  let routeIndex=0;
  function drawRoute() {
    const previousMatrix = motion?.captureMatrix($('route-matrix'));
    const p=getProblem($('route-seed').value), coords=instance($('route-seed').value).coordinates;
    const r=p.routes[routeIndex], w=500, h=370, padding=55;
    const xs=coords.map(c=>c[0]), ys=coords.map(c=>c[1]);
    const minX=Math.min(...xs), maxX=Math.max(...xs), minY=Math.min(...ys), maxY=Math.max(...ys);
    const scale=Math.min((w-2*padding)/(maxX-minX||1),(h-2*padding)/(maxY-minY||1));
    const x=v => w/2+(v-(minX+maxX)/2)*scale, y=v => h/2-(v-(minY+maxY)/2)*scale;
    const points=coords.map(c=>[x(c[0]),y(c[1])]);
    const closed=[...r.route,0];
    let markup=`<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Ruta ${r.route.join(', ')}, retorn a 0. Longitud ${fmt(r.cost,4)}."><title>Ruta euclidiana, llavor ${$('route-seed').value}</title>`;
    for(let i=0;i<4;i++) for(let j=i+1;j<4;j++) markup+=`<line x1="${points[i][0]}" y1="${points[i][1]}" x2="${points[j][0]}" y2="${points[j][1]}" stroke="#dededb" stroke-dasharray="4 5"/>`;
    markup+=`<polyline points="${closed.map(i=>points[i].join(',')).join(' ')}" fill="none" stroke="#1f5fae" stroke-width="2.5" stroke-linejoin="round"/>`;
    points.forEach(([px,py],i)=>{
      markup+=`<circle cx="${px}" cy="${py}" r="${i===0?10:7}" fill="${i===0?'#02584c':'#fdfdfb'}" stroke="#02584c" stroke-width="2"/><text x="${px}" y="${py+(i%2===0?-19:28)}" text-anchor="middle" style="font:500 17px Inter, sans-serif;fill:#1b1b1a;paint-order:stroke;stroke:#fdfdfb;stroke-width:4px">${i}${i===0?' · origen':''}</text>`;
    });
    $('route-map').innerHTML=markup+'</svg>';
    $('route-matrix').innerHTML=matrix(routeMatrix(r.route));
    motion?.route($('route-map'));
    motion?.matrix($('route-matrix'), previousMatrix);
    $('route-order').textContent=[...r.route,0].join(' · ');
    const gap=r.cost/p.optimum-1;
    $('route-distance').textContent=`Longitud ${fmt(r.cost,4)} · ${gap<1e-10?'Ruta òptima':fmt(gap*100)+'% per sobre de l’òptim'}`;
  }
  $('route-seed').addEventListener('change',()=>{routeIndex=0;drawRoute();});
  $('next-route').addEventListener('click',()=>{routeIndex=(routeIndex+1)%6;drawRoute();});
  $('best-route').addEventListener('click',()=>{const p=getProblem($('route-seed').value);routeIndex=p.routes.findIndex(r=>p.optimal.has(r.index));drawRoute();});
  drawRoute();

  let xyMoved=false, rsMoved=false;
  function drawMixers() {
    const previousXY = motion?.captureMatrix($('xy-matrix'));
    const previousRS = motion?.captureMatrix($('rs-matrix'), 'column');
    $('xy-matrix').innerHTML=matrix(xyMoved?[[0,1,0],[0,1,0],[0,0,1]]:[[1,0,0],[0,1,0],[0,0,1]],'xy-matrix');
    $('rs-matrix').innerHTML=matrix(rsMoved?[[0,1,0],[1,0,0],[0,0,1]]:[[1,0,0],[0,1,0],[0,0,1]]);
    motion?.matrix($('xy-matrix'), previousXY);
    motion?.matrix($('rs-matrix'), previousRS, 'column');
    $('xy-status').textContent=xyMoved?'Invàlida: dues ciutats a la posició 2; cap a la posició 1.':'Vàlida: un 1 a cada fila i a cada columna.';
    $('rs-status').textContent=rsMoved?'Vàlida: hem intercanviat les ciutats 1 i 2.':'Vàlida: un 1 a cada fila i a cada columna.';
  }
  $('xy-swap').addEventListener('click',()=>{xyMoved=!xyMoved;drawMixers();});
  $('rs-swap').addEventListener('click',()=>{rsMoved=!rsMoved;drawMixers();});
  drawMixers();

  let exactAngles=null;
  function labMixer(){return document.querySelector('input[name="lab-mixer"]:checked').value;}
  function drawLab() {
    const previousBars = motion?.captureBars($('lab-bars'));
    const mixer=labMixer(), p=getProblem($('lab-seed').value);
    const angles=exactAngles || [Number($('gamma').value),Number($('beta').value)];
    $('gamma-value').textContent=fmt(angles[0],3)+' rad';$('beta-value').textContent=fmt(angles[1],3)+' rad';
    const result=sim.run(p,mixer,angles), initial=sim.run(p,mixer,[]);
    const rows=p.routes.map(r=>({name:r.route.join('·')+'·0',value:result.probabilities[r.index],optimal:p.optimal.has(r.index)}));
    rows.push({name:'Invàlides',value:clamp(1-result.p_valid),invalid:true});
    $('lab-bars').innerHTML='<p class="small muted" style="margin-bottom:1rem">Probabilitat per sortida · rutes òptimes en negreta</p>'+rows.map(r=>`<div class="lab-prob-row ${r.optimal?'is-optimal':''}"><span class="route-name">${r.name}${r.optimal?' *':''}</span><div class="lab-prob-track"><span style="width:${100*clamp(r.value)}%;background:${r.invalid?'#aaa9a4':colors[mixer]}"></span></div><strong>${pct(r.value)}</strong></div>`).join('');
    $('lab-metrics').innerHTML=`<span>P(vàlida)<strong>${pct(result.p_valid)}</strong></span><span>P(òptima)<strong>${pct(result.p_opt)}</strong></span><span>Energia F<strong>${fmt(result.energy,4)}</strong></span>`;
    motion?.bars($('lab-bars'), previousBars);
    $('lab-note').textContent=`${exactAngles?'Angles desats de l’experiment p = 1.':'Exploració manual amb una capa.'} Estat inicial: P(vàlida) = ${pct(initial.p_valid)}, P(òptima) = ${pct(initial.p_opt)}. La taula principal no canvia.`;
  }
  ['gamma','beta'].forEach(id=>$(id).addEventListener('input',()=>{exactAngles=null;drawLab();}));
  $('lab-seed').addEventListener('change',()=>{exactAngles=null;drawLab();});
  document.querySelectorAll('[name="lab-mixer"]').forEach(r=>r.addEventListener('change',()=>{exactAngles=null;drawLab();}));
  $('lab-best').addEventListener('click',()=>{const row=data.rows.find(r=>r.seed===Number($('lab-seed').value)&&r.mixer===labMixer()&&r.layers===1);exactAngles=[...row.angles];$('gamma').value=exactAngles[0];$('beta').value=exactAngles[1];drawLab();});
  $('lab-reset').addEventListener('click',()=>{exactAngles=null;$('gamma').value=0;$('beta').value=0;drawLab();});
  drawLab();

  // Charts keep axis labels readable on small screens with an explicitly scrollable frame.
  function chartFrame({host,label,xLabel,yLabel,xMin,xMax,yMax,xTicks,yTicks}) {
    const w=Math.max(540,$(host).clientWidth || 1000),h=365,left=72,right=45,top=35,bottom=62;
    const x=v=>left+(v-xMin)/(xMax-xMin)*(w-left-right);
    const y=v=>h-bottom-v/yMax*(h-top-bottom);
    let markup=`<svg viewBox="0 0 ${w} ${h}" role="group" aria-label="${esc(label)}"><title>${esc(label)}</title><text class="axis-title" x="${left}" y="18">${esc(yLabel)}</text>`;
    yTicks.forEach(v=>{markup+=`<line class="grid" x1="${left}" y1="${y(v)}" x2="${w-right}" y2="${y(v)}"/><text x="${left-12}" y="${y(v)+5}" text-anchor="end">${fmt(v,0)}%</text>`;});
    xTicks.forEach(t=>{const [v,txt]=Array.isArray(t)?t:[t,String(t)];markup+=`<text x="${x(v)}" y="${h-bottom+27}" text-anchor="middle">${esc(txt)}</text>`;});
    markup+=`<text class="axis-title" x="${(left+w-right)/2}" y="${h-8}" text-anchor="middle">${esc(xLabel)}</text>`;
    return {markup,x,y};
  }
  function point(x,y,color,label,shape='circle',extra='') {
    const dot=shape==='square'?`<rect class="dot" x="${x-5}" y="${y-5}" width="10" height="10" fill="${color}" stroke="#fdfdfb"/>`:`<circle class="dot" cx="${x}" cy="${y}" r="6" fill="${color}" stroke="#fdfdfb"/>`;
    return `<g class="chart-point" tabindex="0" role="button" aria-label="${esc(label)}" data-label="${esc(label)}"><title>${esc(label)}</title><circle class="hit" cx="${x}" cy="${y}" r="17"/>${dot}${extra}</g>`;
  }
  function wireChart(host,readout) {
    motion?.chart($(host));
    $(host).querySelectorAll('[data-label]').forEach(p=>{
      const show=()=>{$(readout).textContent=p.dataset.label;};
      p.addEventListener('pointerenter',show);p.addEventListener('focus',show);p.addEventListener('click',show);
      p.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();show();}});
    });
  }
  function renderTable(headers,rows,caption) {
    return `<table><caption>${caption}</caption><thead><tr>${headers.map(s=>`<th scope="col">${s}</th>`).join('')}</tr></thead><tbody>${rows.map(row=>`<tr>${row.map((v,i)=>i===0?`<th scope="row">${v}</th>`:`<td>${v}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
  }
  const metricNames={p_opt:'P(òptima)',p_valid:'P(vàlida)',valid_relative_gap:'Gap vàlid',energy_excess:'Excés d’energia F/L* − 1'};
  function drawInstances() {
    const layers=Number($('result-layers').value),metric=$('result-metric').value;
    const rows=data.rows.filter(r=>r.layers===layers);
    const yMax=metric==='valid_relative_gap'?Math.max(10,Math.ceil(Math.max(...rows.map(r=>r.best[metric]*100))/10)*10):100;
    const f=chartFrame({host:'instances-chart',label:`${metricNames[metric]} per instància, ${layers} capes`,xLabel:'Llavor de la instància',yLabel:metricNames[metric],xMin:-.5,xMax:9.5,yMax,xTicks:data.instances.map((d,i)=>[i,d.seed]),yTicks:Array.from({length:6},(_,i)=>yMax*i/5)});
    let markup=f.markup;
    data.instances.forEach((ins,i)=>{
      ['XY','Row-Swap'].forEach((m,k)=>{
        const row=rows.find(r=>r.seed===ins.seed&&r.mixer===m),value=row.best[metric];
        markup+=point(f.x(i)+(k?7:-7),f.y(value*100),colors[m],`Llavor ${ins.seed} · ${m} · p = ${layers} · ${metricNames[metric]}: ${pct(value)}`,k?'square':'circle');
      });
    });
    $('instances-chart').innerHTML=markup+'</svg>';
    $('instances-readout').textContent=`${metricNames[metric]} · p = ${layers}. Selecciona un punt amb el ratolí, el teclat o el dit.`;
    wireChart('instances-chart','instances-readout');
    $('instances-table').innerHTML=renderTable(['Llavor','XY','Row-Swap'],data.instances.map(d=>[d.seed,...['XY','Row-Swap'].map(m=>pct(rows.find(r=>r.seed===d.seed&&r.mixer===m).best[metric]))]),`${metricNames[metric]} · p = ${layers}`);
  }
  ['result-layers','result-metric'].forEach(id=>$(id).addEventListener('change',drawInstances));drawInstances();

  function drawResources() {
    const deeper=$('show-deeper').checked,rows=data.summary.filter(r=>deeper||r.layers<=2);
    const f=chartFrame({host:'resources-chart',label:'Probabilitat òptima respecte del cost complet en CX',xLabel:'Portes CX totals · preparació inclosa',yLabel:'P(òptima)',xMin:0,xMax:1000,yMax:100,xTicks:[0,200,400,600,800,1000],yTicks:[0,20,40,60,80,100]});
    let markup=f.markup;
    rows.forEach(r=>{
      const x=f.x(r.cx_mean),y=f.y(r.p_opt*100);
      markup+=`<line x1="${f.x(r.cx_min)}" y1="${y}" x2="${f.x(r.cx_max)}" y2="${y}" stroke="${colors[r.mixer]}" stroke-width="2"/>`;
      const label=`${r.mixer} · p = ${r.layers} · P(òptima): ${pct(r.p_opt)} · CX mitjanes: ${fmt(r.cx_mean,1)} · rang: ${r.cx_min}–${r.cx_max}.`;
      markup+=point(x,y,colors[r.mixer],label,r.mixer==='XY'?'circle':'square',`<text class="point-label" x="${x+12}" y="${y-11}">${r.mixer==='XY'?'XY':'RS'} · p=${r.layers}</text>`);
    });
    $('resources-chart').innerHTML=markup+'</svg>';wireChart('resources-chart','resources-readout');
    $('resources-readout').textContent=`${deeper?'Vuit':'Quatre'} configuracions. Selecciona un punt per consultar la qualitat i el rang de CX.`;
  }
  $('show-deeper').addEventListener('change',drawResources);drawResources();

  function drawBudget() {
    const layers=Number($('budget-layers').value),metric=$('budget-metric').value;
    const rows=data.convergence.filter(r=>r.layers===layers);
    const yMax=metric==='p_opt'?100:Math.max(20,Math.ceil(Math.max(...rows.map(r=>r[metric]*100))/20)*20);
    const f=chartFrame({host:'budget-chart',label:`${metricNames[metric]} segons el límit d’avaluacions per inici`,xLabel:'Màxim d’avaluacions per inici · quatre inicis',yLabel:metricNames[metric],xMin:35,xMax:315,yMax,xTicks:[50,100,200,300],yTicks:Array.from({length:6},(_,i)=>i*yMax/5)});
    let markup=f.markup;
    ['XY','Row-Swap'].forEach((m,k)=>{
      const series=rows.filter(r=>r.mixer===m).sort((a,b)=>a.budget_per_start-b.budget_per_start);
      markup+=`<polyline points="${series.map(r=>`${f.x(r.budget_per_start)},${f.y(r[metric]*100)}`).join(' ')}" fill="none" stroke="${colors[m]}" stroke-width="2" ${k?'stroke-dasharray="5 3"':''}/>`;
      series.forEach(r=>{markup+=point(f.x(r.budget_per_start),f.y(r[metric]*100),colors[m],`${m} · p = ${layers} · límit ${r.budget_per_start}/inici (${r.max_total} total) · ${metricNames[metric]}: ${pct(r[metric])} · consum mitjà real: ${fmt(r.mean_actual_evaluations,1)}.`,k?'square':'circle');});
    });
    $('budget-chart').innerHTML=markup+'</svg>';wireChart('budget-chart','budget-readout');
    $('budget-readout').textContent=`${metricNames[metric]} · p = ${layers}. La selecció dels angles és sempre per energia.`;
    $('budget-table').innerHTML=renderTable(['Límit/inici','XY','Row-Swap'],[50,100,200,300].map(b=>[b,...['XY','Row-Swap'].map(m=>pct(rows.find(r=>r.budget_per_start===b&&r.mixer===m)[metric]))]),`${metricNames[metric]} · p = ${layers}`);
  }
  ['budget-layers','budget-metric'].forEach(id=>$(id).addEventListener('change',drawBudget));drawBudget();
  let resizeTimer;
  window.addEventListener('resize',()=>{clearTimeout(resizeTimer);resizeTimer=setTimeout(()=>{drawInstances();drawResources();drawBudget();},150);});
})();
