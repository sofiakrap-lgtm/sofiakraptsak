{
  const knife = document.getElementById('knife');
  const toast = document.getElementById('toast');
  const text = document.getElementById('toastText');
  if (knife && toast) {
    const hero = knife.parentElement;
    const API = 'https://abacus.jasoncameron.dev';
    const KEY = 'sofiakraptsak.fi/toast';
    const fmt = n => Number(n).toLocaleString('en-US');
    fetch(`${API}/get/${KEY}`).then(r => r.ok ? r.json() : null).then(d => {
      if (d && d.value > 0 && !done) text.textContent = `Butter the toast for a snack. It’s so good, ${fmt(d.value)} people have already done it!`;
    }).catch(() => {});
    let sx = 0, sy = 0, dx = 0, dy = 0, dragging = false, done = false;
    const z = () => parseFloat(getComputedStyle(document.documentElement).zoom) || 1;

    const place = () => { knife.style.translate = `${dx}px ${dy}px`; };
    const butterPoint = () => {
      const a = knife.getBoundingClientRect(), w = knife.offsetWidth, h = knife.offsetHeight;
      const m = new DOMMatrix(getComputedStyle(knife).transform);
      const sc = Math.hypot(m.a, m.b) || 1, c = m.a / sc, s = m.b / sc;
      const k = a.width / (w * Math.abs(c) + h * Math.abs(s)) || 1;
      const off = -0.35 * w * sc * k; // butter end of the knife, 35% left of its centre
      return [a.left + a.width / 2 + off * c, a.top + a.height / 2 + off * s];
    };
    const overlap = () => {
      const [ax, ay] = butterPoint(), b = toast.getBoundingClientRect();
      return ax > b.left && ax < b.right && ay > b.top && ay < b.bottom;
    };
    window.__butterPoint = butterPoint;

    knife.addEventListener('pointerdown', e => {
      dragging = true; knife.setPointerCapture(e.pointerId);
      sx = e.clientX / z() - dx; sy = e.clientY / z() - dy; knife.classList.add('drag');
    });
    knife.addEventListener('pointermove', e => {
      if (!dragging) return;
      dx = e.clientX / z() - sx; dy = e.clientY / z() - sy; place();
      toast.classList.toggle('hit', overlap());
    });
    const end = () => {
      if (!dragging) return;
      dragging = false; knife.classList.remove('drag'); toast.classList.remove('hit');
      if (overlap() && !done) {
        done = true;
        const k = z(), r = toast.getBoundingClientRect(), h = hero.getBoundingClientRect();
        const b = new Image(); b.src = 'img/butter.png'; b.alt = ''; b.className = 'butter';
        const bw = toast.offsetWidth * .42;
        const bh = bw * 487 / 500, tw = toast.offsetWidth, th = toast.offsetHeight;
        b.style.cssText = `width:${bw}px;left:${toast.offsetLeft + tw * .493 - bw * .517}px;top:${toast.offsetTop + th * .513 - bh * .507}px`;
        hero.appendChild(b);
        text.textContent = 'Perfect. Snack time while you have a look around.';
        fetch(`${API}/hit/${KEY}`).catch(() => {});
      }
      dx = 0; dy = 0; knife.style.transition = 'translate .4s'; place();
      setTimeout(() => { knife.style.transition = ''; }, 400);
    };
    knife.addEventListener('pointerup', end);
    knife.addEventListener('pointercancel', end);
  }

  const promo = document.getElementById('promo'), snd = document.getElementById('sound');
  if (promo && snd) {
    snd.addEventListener('click', () => {
      promo.muted = !promo.muted;
      if (!promo.muted) { promo.currentTime = 0; promo.play().catch(() => {}); }
      snd.setAttribute('aria-pressed', String(!promo.muted));
      snd.querySelector('span').textContent = promo.muted ? 'Sound off' : 'Sound on';
    });
  }

  // play videos only when visible
  const vids = document.querySelectorAll('.videos video');
  if (vids.length && 'IntersectionObserver' in window) {
    let started = false;
    const io = new IntersectionObserver(es => es.forEach(e => {
      const v = e.target;
      if (!e.isIntersecting) { v.pause(); return; }
      if (v.id === 'promo' && !started) { started = true; setTimeout(() => v.play().catch(() => {}), 2000); }
      else v.play().catch(() => {});
    }), { threshold: .2 });
    vids.forEach(v => io.observe(v));
  }
}

(() => {
  const top = document.querySelector('.top'), btn = top && top.querySelector('.burger');
  if (!btn) return;
  btn.addEventListener('click', () => { const o = top.classList.toggle('open'); btn.setAttribute('aria-expanded', o); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { top.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
})();
