/* ── Navbar scroll ───────────────────────────────────────────────────────── */
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('scrolled', window.scrollY > 50);
});

/* ── Mobile menu ─────────────────────────────────────────────────────────── */
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobile-menu');
hamburger.addEventListener('click', () => {
  hamburger.classList.toggle('open');
  mobileMenu.classList.toggle('open');
});
function closeMobileMenu() {
  hamburger.classList.remove('open');
  mobileMenu.classList.remove('open');
}

/* ── Service filter ──────────────────────────────────────────────────────── */
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const cat = btn.dataset.cat;
    document.querySelectorAll('.service-card').forEach(card => {
      card.classList.toggle('hidden', cat !== 'all' && card.dataset.category !== cat);
    });
  });
});

/* ── Pricing: tabs + currency ────────────────────────────────────────────── */
document.querySelectorAll('.tab-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.pricing-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('panel-' + btn.dataset.panel).classList.add('active');
  });
});

document.querySelectorAll('.cur-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.cur-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const cur = btn.dataset.currency;
    document.querySelectorAll('.pt-price').forEach(cell => {
      cell.textContent = Number(cell.dataset[cur]).toLocaleString('th-TH');
    });
    document.querySelectorAll('.pt-header .price-label').forEach(h => {
      const labels = { thb: 'ราคา (บาท ฿)', usd: 'ราคา (USD $)', eur: 'ราคา (EUR €)' };
      h.textContent = labels[cur];
    });
  });
});

/* ── Testimonials pagination ─────────────────────────────────────────────── */
const cards = Array.from(document.querySelectorAll('.testi-card'));
const dots  = Array.from(document.querySelectorAll('.dot'));
const perPage = window.innerWidth < 768 ? 1 : 3;
let page = 0;
const totalPages = Math.ceil(cards.length / perPage);

function showPage(p) {
  page = Math.max(0, Math.min(p, totalPages - 1));
  cards.forEach((c, i) => c.classList.toggle('hidden', i < page * perPage || i >= (page + 1) * perPage));
  dots.forEach((d, i) => d.classList.toggle('active', i === page));
  document.getElementById('btn-prev').disabled = page === 0;
  document.getElementById('btn-next').disabled = page >= totalPages - 1;
}

document.getElementById('btn-prev').addEventListener('click', () => showPage(page - 1));
document.getElementById('btn-next').addEventListener('click', () => showPage(page + 1));
dots.forEach((d, i) => d.addEventListener('click', () => showPage(i)));
showPage(0);

/* ── Contact: tab switching ──────────────────────────────────────────────── */
document.querySelectorAll('.form-tab').forEach(tab => {
  tab.addEventListener('click', () => {
    document.querySelectorAll('.form-tab').forEach(t => t.classList.remove('active'));
    tab.classList.add('active');
    const isAppt = tab.dataset.tab === 'appointment';
    document.getElementById('appt-fields').classList.toggle('show', isAppt);
    document.getElementById('msg-group').style.display = isAppt ? 'none' : '';
    document.getElementById('msg-label').textContent = isAppt ? 'หมายเหตุเพิ่มเติม' : 'ข้อความ *';
    document.getElementById('btn-submit').textContent = isAppt ? 'ขอนัดหมาย →' : 'ส่งข้อความ →';
    document.getElementById('current-tab').value = tab.dataset.tab;
    resetForm();
  });
});

/* ── Contact: form submission ────────────────────────────────────────────── */
document.getElementById('contact-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const btn = document.getElementById('btn-submit');
  const errorEl = document.getElementById('form-error');
  const tab = document.getElementById('current-tab').value;
  btn.textContent = 'กำลังส่ง…';
  btn.disabled = true;
  errorEl.classList.remove('show');

  const endpoint = tab === 'appointment' ? '/appointment' : '/contact';
  const body = tab === 'appointment' ? {
    name:           document.getElementById('f-name').value,
    email:          document.getElementById('f-email').value,
    phone:          document.getElementById('f-phone').value,
    service:        document.getElementById('f-service').value,
    preferred_date: document.getElementById('f-date').value,
    preferred_time: document.getElementById('f-time').value,
    notes:          document.getElementById('f-message').value,
  } : {
    name:    document.getElementById('f-name').value,
    email:   document.getElementById('f-email').value,
    phone:   document.getElementById('f-phone').value,
    service: document.getElementById('f-service').value,
    message: document.getElementById('f-message').value,
  };

  try {
    const res  = await fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    const data = await res.json();
    document.getElementById('success-msg').textContent = data.message ?? 'ขอบคุณค่ะ!';
    document.getElementById('success-ref').textContent = data.reference ? 'หมายเลขอ้างอิง: ' + data.reference : '';
    document.getElementById('contact-form').style.display = 'none';
    document.getElementById('form-success').classList.add('show');
  } catch {
    errorEl.classList.add('show');
    btn.textContent = tab === 'appointment' ? 'ขอนัดหมาย →' : 'ส่งข้อความ →';
    btn.disabled = false;
  }
});

function resetForm() {
  document.getElementById('contact-form').reset();
  document.getElementById('form-error').classList.remove('show');
  document.getElementById('contact-form').style.display = '';
  document.getElementById('form-success').classList.remove('show');
  document.getElementById('btn-submit').disabled = false;
}
document.getElementById('btn-reset').addEventListener('click', resetForm);
