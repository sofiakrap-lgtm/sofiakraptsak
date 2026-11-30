{
  const knife = document.getElementById('knife');
  const toast = document.getElementById('toast');
  const text = document.getElementById('toastText');
  if (knife && toast) {
    const hero = knife.parentElement;
    let sx = 0, sy = 0, dx = 0, dy = 0, dragging = false, done = false;

    const place = () => { knife.style.translate = `${dx}px ${dy}px`; };
    const overlap = () => {
      const a = knife.getBoundingClientRect(), b = toast.getBoundingClientRect();
      const ax = a.left + a.width * 0.25, ay = a.top + a.height / 2; // butter end of the knife
      return ax > b.left && ax < b.right && ay > b.top && ay < b.bottom;
    };

    knife.addEventListener('pointerdown', e => {
      dragging = true; knife.setPointerCapture(e.pointerId);
      sx = e.clientX - dx; sy = e.clientY - dy; knife.classList.add('drag');
    });
    knife.addEventListener('pointermove', e => {
      if (!dragging) return;
      dx = e.clientX - sx; dy = e.clientY - sy; place();
      toast.classList.toggle('hit', overlap());
    });
    const end = () => {
      if (!dragging) return;
      dragging = false; knife.classList.remove('drag'); toast.classList.remove('hit');
      if (overlap() && !done) {
        done = true;
        const r = toast.getBoundingClientRect(), h = hero.getBoundingClientRect();
        const b = document.createElement('div');
        b.className = 'butter';
        b.style.cssText = `left:${r.left - h.left + r.width * .3}px;top:${r.top - h.top + r.height * .32}px;width:${r.width * .4}px;height:${r.height * .26}px`;
        hero.appendChild(b);
        text.textContent = 'Perfect. Snack time, then have a look around.';
      }
      dx = 0; dy = 0; knife.style.transition = 'translate .4s'; place();
      setTimeout(() => { knife.style.transition = ''; }, 400);
    };
    knife.addEventListener('pointerup', end);
    knife.addEventListener('pointercancel', end);
  }

  // play videos only when visible
  const vids = document.querySelectorAll('.videos video');
  if (vids.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? e.target.play().catch(() => {}) : e.target.pause()), { threshold: .2 });
    vids.forEach(v => io.observe(v));
  }
}
