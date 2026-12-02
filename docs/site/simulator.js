/* Exact statevector demonstration. Same bit order and ordered pair rotations as src/.
   No optimizer, random samples, backend service, or external dependencies. */
(function (root) {
  'use strict';
  const permutations = [[1,2,3], [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1]];
  const pairs = [[0,1], [0,2], [1,2]];
  const mask = (row, col) => 1 << (8 - row * 3 - col);
  const encode = route => route.slice(1).reduce((bits, city, col) => bits | mask(city - 1, col), 0);
  function problem(coordinates) {
    const distances = coordinates.map(a => coordinates.map(b => Math.hypot(a[0]-b[0], a[1]-b[1])));
    const routes = permutations.map(p => {
      const route = [0, ...p];
      const cost = route.reduce((sum, city, i) => sum + distances[city][route[(i+1)%4]], 0);
      return {route, cost, index: encode(route)};
    });
    const optimum = Math.min(...routes.map(r => r.cost));
    const valid = new Set(routes.map(r => r.index));
    const optimal = new Set(routes.filter(r => Math.abs(r.cost-optimum) < 1e-12).map(r => r.index));
    const penalty = 2 * Math.max(...distances.flat());
    const energies = Array.from({length: 512}, (_, index) => {
      const x = Array.from({length: 3}, (_, i) => Array.from({length: 3}, (_, t) => +(!!(index & mask(i,t)))));
      let value = 0;
      for (let i=0; i<3; i++) {
        value += distances[0][i+1] * x[i][0] + distances[i+1][0] * x[i][2];
        value += penalty * (x[i].reduce((a,b) => a+b, 0)-1)**2;
        value += penalty * (x.reduce((sum, row) => sum+row[i], 0)-1)**2;
        for (let j=0; j<3; j++) for (let t=0; t<2; t++) value += distances[i+1][j+1]*x[i][t]*x[j][t+1];
      }
      return value;
    });
    return {distances, routes, optimum, valid, optimal, energies, penalty};
  }
  function initial(mixer, p) {
    const real = new Float64Array(512), imag = new Float64Array(512);
    if (mixer === 'Row-Swap') p.valid.forEach(i => {real[i] = 1/Math.sqrt(6);});
    else for (let a=0; a<3; a++) for (let b=0; b<3; b++) for (let c=0; c<3; c++) real[mask(0,a)|mask(1,b)|mask(2,c)] = 1/Math.sqrt(27);
    return {real, imag};
  }
  function phase(state, energies, gamma) {
    for (let i=0; i<512; i++) {
      const c = Math.cos(gamma*energies[i]), s = Math.sin(gamma*energies[i]);
      const a = state.real[i], b = state.imag[i];
      state.real[i] = a*c+b*s; state.imag[i] = b*c-a*s;
    }
  }
  function rotate(state, i, j, c, s) {
    const a=state.real[i], b=state.imag[i], d=state.real[j], e=state.imag[j];
    state.real[i]=c*a+s*e; state.imag[i]=c*b-s*d;
    state.real[j]=c*d+s*b; state.imag[j]=c*e-s*a;
  }
  function mix(state, mixer, beta) {
    const c=Math.cos(beta), s=Math.sin(beta);
    if (mixer === 'XY') {
      for (let row=0; row<3; row++) for (const [a,b] of pairs) {
        const left=mask(row,a), right=mask(row,b);
        for (let i=0; i<512; i++) if ((i & left) && !(i & right)) rotate(state,i,i^left^right,c,s);
      }
    } else {
      for (const [a,b] of pairs) for (let i=0; i<512; i++) {
        const sa=(2-a)*3, sb=(2-b)*3;
        const difference=((i>>sa)^(i>>sb))&7;
        const j=i^(difference<<sa)^(difference<<sb);
        if (i<j) rotate(state,i,j,c,s);
        else if (i===j) {
          const r=state.real[i], im=state.imag[i];
          state.real[i]=c*r+s*im; state.imag[i]=c*im-s*r;
        }
      }
    }
    return state;
  }
  function metrics(state, p) {
    let norm=0, energy=0, p_valid=0, p_opt=0, validCost=0;
    const probabilities=Array.from(state.real, (r,i) => r*r+state.imag[i]**2);
    probabilities.forEach((v,i) => {
      norm+=v; energy+=v*p.energies[i];
      if (p.valid.has(i)) {p_valid+=v; validCost+=v*p.energies[i];}
      if (p.optimal.has(i)) p_opt+=v;
    });
    return {norm, energy, p_valid, p_opt, valid_relative_gap: validCost/(p_valid*p.optimum)-1, probabilities};
  }
  function run(p, mixer, angles) {
    const state=initial(mixer,p);
    for (let k=0; k<angles.length; k+=2) {phase(state,p.energies,angles[k]); mix(state,mixer,angles[k+1]);}
    return metrics(state,p);
  }
  const api={problem,initial,phase,mix,metrics,run,encode};
  if (typeof module !== 'undefined' && module.exports) module.exports=api;
  else root.QaoaLab=api;
})(globalThis);
