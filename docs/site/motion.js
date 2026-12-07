(function () {
  'use strict';
  // Motion is an enhancement: the underlying DOM always contains the final state.
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const active = new Set();
  const pending = new Map();
  const ease = 'cubic-bezier(.22, 1, .36, 1)';
  const visible = node => {
    const rect = node.getBoundingClientRect();
    return rect.bottom > 0 && rect.top < window.innerHeight && rect.width > 0;
  };

  function animate(node, frames, options = {}) {
    if (!node || reduced.matches || document.hidden || !node.animate) return;
    const animation = node.animate(frames, {duration: 650, easing: ease, ...options});
    active.add(animation);
    const forget = () => active.delete(animation);
    animation.addEventListener('finish', forget, {once: true});
    animation.addEventListener('cancel', forget, {once: true});
  }

  const observer = 'IntersectionObserver' in window ? new IntersectionObserver(entries => {
    entries.forEach(({target, isIntersecting}) => {
      if (!isIntersecting) return;
      const play = pending.get(target);
      pending.delete(target);
      observer.unobserve(target);
      if (!reduced.matches && !document.hidden) play?.();
    });
  }, {threshold: 0.12}) : null;

  function onView(node, play) {
    if (!node || reduced.matches) return;
    if (visible(node)) {
      pending.delete(node);
      observer?.unobserve(node);
      play();
    } else if (observer) {
      pending.set(node, play);
      observer.observe(node);
    }
  }

  function cancelWithin(node) {
    active.forEach(animation => {
      if (node.contains(animation.effect?.target)) animation.cancel();
    });
  }

  function rise(node, delay = 0) {
    animate(node, [{opacity: 0, transform: 'translateY(14px)'}, {opacity: 1, transform: 'none'}], {delay, fill: 'backwards'});
  }

  function route(host) {
    cancelWithin(host);
    onView(host, () => {
      const line = host.querySelector('polyline');
      if (!line) return;
      const length = line.getTotalLength();
      animate(line, [{strokeDasharray: `${length} ${length}`, strokeDashoffset: length}, {strokeDasharray: `${length} ${length}`, strokeDashoffset: 0}], {duration: 1200});
      host.querySelectorAll('circle').forEach((node, i) => {
        animate(node, [{opacity: .3}, {opacity: 1}], {duration: 450, delay: i * 100});
      });
    });
  }

  function captureMatrix(host, key = 'row') {
    const positions = new Map();
    host.querySelectorAll('tbody tr').forEach((row, i) => {
      row.querySelectorAll('td').forEach((cell, j) => {
        if (cell.classList.contains('on')) positions.set(key === 'row' ? i : j, cell.getBoundingClientRect());
      });
    });
    cancelWithin(host);
    return positions;
  }

  function matrix(host, previous, key = 'row') {
    onView(host, () => {
      host.querySelectorAll('tbody tr').forEach((row, i) => {
        row.querySelectorAll('td').forEach((cell, j) => {
          if (!cell.classList.contains('on')) return;
          const before = previous.get(key === 'row' ? i : j);
          const after = cell.getBoundingClientRect();
          if (before) {
            animate(cell, [{transform: `translate(${before.left - after.left}px, ${before.top - after.top}px)`}, {transform: 'none'}], {duration: 550});
          } else {
            animate(cell, [{opacity: .25}, {opacity: 1}], {delay: i * 90});
          }
        });
      });
    });
  }

  function captureBars(host) {
    const widths = [...host.querySelectorAll('.lab-prob-track > span')].map(bar =>
      bar.getBoundingClientRect().width / (bar.parentElement.getBoundingClientRect().width || 1) * 100);
    cancelWithin(host);
    return widths;
  }

  function bars(host, previous) {
    onView(host, () => {
      host.querySelectorAll('.lab-prob-track > span').forEach((bar, i) => {
        animate(bar, [{width: `${previous[i] ?? 0}%`}, {width: bar.style.width}], {duration: previous.length ? 300 : 800});
      });
    });
  }

  function chart(host) {
    cancelWithin(host);
    onView(host, () => {
      host.querySelectorAll('.chart-point').forEach((point, i) => {
        animate(point, [{opacity: 0, transform: 'translateY(8px)'}, {opacity: 1, transform: 'none'}], {duration: 450, delay: i * 25, fill: 'backwards'});
      });
      // Reveal a series without changing its dashed/solid encoding.
      host.querySelectorAll('polyline').forEach(line => {
        animate(line, [{clipPath: 'inset(0 100% 0 0)'}, {clipPath: 'inset(0 0% 0 0)'}], {duration: 900});
      });
    });
  }

  function settle() {
    active.forEach(animation => animation.cancel());
    pending.clear();
    observer?.disconnect();
  }
  reduced.addEventListener('change', () => {if (reduced.matches) settle();});
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) active.forEach(animation => animation.cancel());
  });
  window.addEventListener('beforeprint', settle);
  // Keyboard navigation should never land on a temporarily transparent element.
  document.addEventListener('focusin', event => {
    active.forEach(animation => {
      if (animation.effect?.target?.contains(event.target)) animation.cancel();
    });
  });
  document.addEventListener('toggle', event => {
    if (event.target.matches('details[open]')) {
      rise(event.target.querySelector('.detail-body, .table-scroll'));
    }
  }, true);

  window.QaoaMotion = {route, captureMatrix, matrix, captureBars, bars, chart};

  document.querySelectorAll('.masthead > .column:first-child > *').forEach((node, i) => {
    onView(node, () => rise(node, i * 65));
  });
  document.querySelectorAll('.section > .column:first-child, .figure').forEach(node => {
    onView(node, () => rise(node));
  });
  document.querySelectorAll('.probability-track').forEach((track, i) => {
    onView(track, () => {
      animate(track, [{clipPath: 'inset(0 100% 0 0)'}, {clipPath: 'inset(0 0% 0 0)'}], {duration: 1100, delay: i * 180, fill: 'backwards'});
    });
  });
  const circuit = document.querySelector('.circuit-flow');
  onView(circuit, () => {
    circuit.querySelectorAll('.flow-block').forEach((block, i) => {
      rise(block, i * 220);
      animate(block, [{boxShadow: '0 0 0 0 transparent'}, {boxShadow: '0 0 0 4px #1f5fae22', offset: .45}, {boxShadow: '0 0 0 0 transparent'}], {duration: 1000, delay: i * 360});
    });
    rise(document.querySelector('.optimizer-loop'), 1350);
  });
})();
