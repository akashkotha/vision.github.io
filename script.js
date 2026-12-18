// Vision Industries — small site script (menu, reveal, WhatsApp enquiry form)
document.documentElement.classList.add('js');
const WA = '919117555888';

const btn = document.querySelector('.menu-btn');
const links = document.getElementById('nav-links');
if (btn && links) {
  btn.addEventListener('click', () => {
    const open = links.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });
}

if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));
} else {
  document.querySelectorAll('.reveal').forEach((el) => el.classList.add('in'));
}

document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

// Enquiry form: no server needed — opens WhatsApp with the details filled in.
const form = document.getElementById('enquiry');
if (form) {
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const d = new FormData(form);
    const msg = [
      'Hello Vision Industries,',
      `Name: ${d.get('name')}`,
      `Phone: ${d.get('phone')}`,
      `City: ${d.get('city')}`,
      `I am a: ${d.get('type')}`,
      `Interested in: ${d.get('product')}`,
      d.get('message') ? `Message: ${d.get('message')}` : ''
    ].filter(Boolean).join('\n');
    window.open(`https://wa.me/${WA}?text=${encodeURIComponent(msg)}`, '_blank', 'noopener');
  });
}
