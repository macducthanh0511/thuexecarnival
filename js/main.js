document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  document.querySelectorAll('.faq-item').forEach(function (item) {
    var q = item.querySelector('.faq-q');
    if (!q) return;
    q.addEventListener('click', function () {
      var isOpen = item.classList.contains('is-open');
      item.parentElement.querySelectorAll('.faq-item').forEach(function (el) {
        el.classList.remove('is-open');
        var btn = el.querySelector('.faq-q');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      });
      if (!isOpen) {
        item.classList.add('is-open');
        q.setAttribute('aria-expanded', 'true');
      }
    });
  });

  // Gửi sự kiện GA4 khi khách bấm Gọi / Zalo, kèm vị trí nút được bấm
  document.addEventListener('click', function (e) {
    var link = e.target.closest('a[href^="tel:"], a[href*="zalo.me"]');
    if (!link || typeof gtag !== 'function') return;
    var zones = [
      ['.mobile-cta', 'nut_noi_mobile'], ['.site-header', 'header'], ['.hero', 'banner_dau_trang'],
      ['.cta-band', 'khung_dat_xe'], ['.site-footer', 'footer']
    ];
    var location = 'noi_dung';
    for (var i = 0; i < zones.length; i++) {
      if (link.closest(zones[i][0])) { location = zones[i][1]; break; }
    }
    gtag('event', link.href.indexOf('tel:') === 0 ? 'click_call' : 'click_zalo', {
      link_location: location,
      page_path: window.location.pathname,
      transport_type: 'beacon'
    });
  });

  var yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Hiệu ứng chỉ bật sau khi trang đã tải xong và trình duyệt rảnh,
  // để không chiếm CPU lúc trang đang hiển thị lần đầu.
  function startMotion() {
    var idle = window.requestIdleCallback || function (cb) { return setTimeout(cb, 200); };
    idle(initMotion, { timeout: 2000 });
  }
  if (document.readyState === 'complete') startMotion();
  else window.addEventListener('load', startMotion);
});

/* ===== Hiệu ứng cuộn trang ===== */
function initMotion() {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || !('IntersectionObserver' in window)) return;
  var root = document.documentElement;

  // Gom phần tử cần hiệu ứng; bỏ qua banner và mọi thứ đang nằm trên màn hình
  // (đọc vị trí một lượt rồi mới ghi, tránh tính lại bố cục nhiều lần)
  var groups = [
    ['.section-head', ''], ['.card', ''], ['.price-card', ''], ['.step', ''], ['.testi', ''],
    ['.faq-item', ''], ['.info-line', 'left'], ['.badge-list span', ''],
    ['.photo-frame', 'photo'], ['.post-gallery figure', 'photo'], ['.related-guide', ''],
    ['.prose h2', 'left'], ['.prose table', ''], ['.cta-band .container', '']
  ];
  var vh = window.innerHeight, picked = [];
  groups.forEach(function (g) {
    document.querySelectorAll(g[0]).forEach(function (el) {
      if (el.closest('.hero') || el.closest('.site-header') || el.closest('.showcase')) return;
      picked.push([el, g[1]]);
    });
  });
  var below = picked.filter(function (x) { return x[0].getBoundingClientRect().top > vh; });

  root.classList.add('js-motion');
  // Thanh tiến độ đọc
  var bar = document.createElement('div');
  bar.className = 'scroll-progress';
  bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  below.forEach(function (x) { x[0].setAttribute('data-reveal', x[1]); });
  // Lệch nhịp cho các phần tử cùng hàng
  document.querySelectorAll('[data-reveal]').forEach(function (el) {
    var sib = el.parentElement ? Array.prototype.filter.call(el.parentElement.children, function (c) { return c.hasAttribute('data-reveal'); }) : [];
    var idx = sib.indexOf(el);
    if (idx > 0) el.style.setProperty('--d', Math.min(idx, 6) * 0.08 + 's');
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    });
  }, { rootMargin: '0px 0px 12% 0px', threshold: 0 });
  document.querySelectorAll('[data-reveal]').forEach(function (el) { io.observe(el); });

  // Số đếm tăng dần
  var counters = Array.prototype.filter.call(document.querySelectorAll('.stat-num'), function (c) {
    return c.getBoundingClientRect().top > vh;
  });
  var cio = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      cio.unobserve(en.target);
      var el = en.target, txt = el.textContent.trim();
      var m = txt.match(/^([\d.]+)(\+?)$/);
      if (!m) return;
      var target = parseInt(m[1].replace(/\./g, ''), 10), start = null;
      function step(ts) {
        if (!start) start = ts;
        var p = Math.min((ts - start) / 1400, 1), e = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(target * e).toLocaleString('vi-VN') + m[2];
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    });
  }, { threshold: 0.6 });
  counters.forEach(function (c) { cio.observe(c); });

  // Parallax ảnh và showcase cuộn ngang
  var layers = Array.prototype.slice.call(document.querySelectorAll('.photo-frame[data-reveal] picture, [data-parallax]'));
  var showcase = document.querySelector('.showcase');
  var track = showcase && showcase.querySelector('.showcase__track');
  var ghost = showcase && showcase.querySelector('.showcase__ghost');
  var items = track ? Array.prototype.slice.call(track.children) : [];
  var desktop = window.matchMedia('(min-width: 981px)');
  var supportsScrollTimeline = window.CSS && CSS.supports && CSS.supports('animation-timeline: scroll()');
  var travel = 0, ticking = false, headerH = 0;
  var siteHeader = document.querySelector('.site-header');
  var sticky = showcase && showcase.querySelector('.showcase__sticky');

  function measure() {
    if (!showcase) return;
    if (desktop.matches) {
      var pos = siteHeader ? getComputedStyle(siteHeader).position : '';
      headerH = (pos === 'sticky' || pos === 'fixed') ? siteHeader.offsetHeight : 0;
      travel = Math.max(0, track.scrollWidth - window.innerWidth + 64);
      sticky.style.top = headerH + 'px';
      sticky.style.height = (window.innerHeight - headerH) + 'px';
      showcase.style.height = (window.innerHeight - headerH + travel) + 'px';
      showcase.classList.add('is-pinned');
    } else {
      showcase.style.height = '';
      sticky.style.top = '';
      sticky.style.height = '';
      showcase.classList.remove('is-pinned');
      track.style.transform = '';
    }
  }

  function frame() {
    ticking = false;
    var vh = window.innerHeight;
    if (!supportsScrollTimeline) {
      var max = document.documentElement.scrollHeight - vh;
      bar.style.transform = 'scaleX(' + (max > 0 ? window.scrollY / max : 0) + ')';
    }
    for (var i = 0; i < layers.length; i++) {
      var r = layers[i].getBoundingClientRect();
      if (r.bottom < -100 || r.top > vh + 100) continue;
      var speed = parseFloat(layers[i].getAttribute('data-parallax')) || 0.08;
      var off = (r.top + r.height / 2 - vh / 2) * -speed;
      layers[i].style.transform = 'translate3d(0,' + off.toFixed(1) + 'px,0)';
    }
    if (showcase && desktop.matches) {
      var sr = showcase.getBoundingClientRect();
      var p = Math.min(Math.max((headerH - sr.top) / Math.max(travel, 1), 0), 1);
      track.style.transform = 'translate3d(' + (-p * travel).toFixed(1) + 'px,0,0)';
      if (ghost) ghost.style.transform = 'translate3d(' + (-p * travel * 0.35).toFixed(1) + 'px,0,0)';
      var cx = window.innerWidth / 2;
      items.forEach(function (it) {
        var ir = it.getBoundingClientRect();
        var d = Math.min(Math.abs(ir.left + ir.width / 2 - cx) / cx, 1);
        it.style.setProperty('--depth', d.toFixed(3));
      });
    }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }

  measure();
  frame();
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', function () { measure(); onScroll(); });
  window.addEventListener('load', function () { measure(); onScroll(); });

  // Thẻ ảnh banner nghiêng nhẹ theo con trỏ (chỉ máy tính)
  var tilt = document.querySelector('.hero .gauge-card');
  if (tilt && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    var hero = document.querySelector('.hero');
    hero.addEventListener('mousemove', function (e) {
      var r = tilt.getBoundingClientRect();
      var x = (e.clientX - (r.left + r.width / 2)) / r.width;
      var y = (e.clientY - (r.top + r.height / 2)) / r.height;
      tilt.style.transform = 'perspective(1000px) rotateY(' + (x * 7).toFixed(2) + 'deg) rotateX(' + (-y * 7).toFixed(2) + 'deg)';
    });
    hero.addEventListener('mouseleave', function () { tilt.style.transform = ''; });
  }
}

/* ===== Popup đặt lịch xe -> /api/lead -> Telegram ===== */
(function () {
  var HOT = '0906868764', HOT_TXT = '090.6868.764';
  var path = location.pathname;
  var guess = /viet-kieu/.test(path) ? 'Đưa đón sân bay' : /chuc-tet|da-lat-dip-tet|noel/.test(path) ? 'Có tài xế theo ngày / đi tỉnh' :
    /tet/.test(path) ? 'Tự lái Tết (combo 10 ngày)' : /tu-lai/.test(path) ? 'Thuê xe tự lái' :
    /san-bay/.test(path) ? 'Đưa đón sân bay' : /theo-gio/.test(path) ? 'Có tài xế theo giờ' :
    /dai-han/.test(path) ? 'Thuê dài hạn' : 'Có tài xế theo ngày / đi tỉnh';
  var services = ['Tự lái Tết (combo 10 ngày)', 'Thuê xe tự lái', 'Có tài xế theo ngày / đi tỉnh',
    'Có tài xế theo giờ', 'Đưa đón sân bay', 'Thuê dài hạn'];
  var LANG = (document.documentElement.lang || 'vi').slice(0, 2);
  var I18N = {
    en: { eyebrow: 'Free reservation · We reply quickly', title: 'Book a Kia Carnival', sub: 'Leave your details and we will send you an exact quote for your dates and route.',
      name: 'Name', namePh: 'John Smith', phone: 'Contact (phone / WhatsApp / Telegram)', phonePh: '+1 555 000 0000', service: 'Service', date: 'Pickup date', days: 'Number of days', daysPh: 'e.g. 3',
      pickup: 'Pickup point / route', pickupPh: 'e.g. SGN airport → District 1 hotel', note: 'Notes', notePh: 'Passengers, time, flight number...', submit: 'Send booking request', sending: 'Sending...',
      alt: 'Or call now', err: 'Please enter your name and a valid contact number.', fail: 'Could not send. Please call or message us on WhatsApp.',
      done: 'Request received!', thanks: 'Thank you, we will contact you soon. Urgent? Call ', close: 'Close',
      services: ['Airport pickup / drop-off (SGN)', 'With driver, 5 hours', 'With driver, full day / out of town', 'Long-term rental'] },
    ko: { eyebrow: '무료 예약 확인 · 곧바로 연락드립니다', title: '기아 카니발 예약', sub: '연락처를 남겨주시면 일정에 맞는 정확한 견적을 바로 안내해 드립니다.',
      name: '성함', namePh: '홍길동', phone: '연락처 (전화 / 카카오톡 / WhatsApp)', phonePh: '+82 10 1234 5678', service: '서비스', date: '탑승 날짜', days: '이용 일수', daysPh: '예: 3',
      pickup: '탑승 장소 / 여정', pickupPh: '예: 호치민 공항 → 1군 호텔', note: '메모', notePh: '인원, 시간, 요청사항 (항공편명 등)', submit: '예약 요청 보내기', sending: '전송 중...',
      alt: '또는 지금 전화', zalo: 'Zalo 메시지', err: '성함과 올바른 연락처를 입력해 주세요.', fail: '전송에 실패했습니다. 전화 또는 Zalo로 연락 주시면 바로 차량을 확보해 드립니다.',
      done: '요청이 접수되었습니다!', thanks: '감사합니다. 곧 연락드리겠습니다. 급하시면 전화: ', close: '닫기',
      services: ['공항 픽업/샌딩 (탄손낫)', '기사 포함 시간제 (5시간)', '기사 포함 일일 대절 / 지방 이동', '장기 렌트'] },
    zh: { eyebrow: '免费预留车辆 · 马上回电报价', title: '预订起亚嘉华 (Carnival)', sub: '留下联系方式，客服将根据您的日期和行程尽快回电报价。',
      name: '姓名', namePh: '张伟', phone: '联系方式 (电话 / 微信 / WhatsApp)', phonePh: '+86 138 0000 0000', service: '服务类型', date: '用车日期', days: '用车天数', daysPh: '例如: 3',
      pickup: '上车地点 / 行程', pickupPh: '例如: 新山一机场 → 第1郡酒店', note: '备注', notePh: '人数、时间、其他要求 (航班号等)', submit: '提交预订请求', sending: '发送中...',
      alt: '或立即致电', zalo: 'Zalo 留言', err: '请填写姓名和正确的联系方式。', fail: '发送失败，请直接致电或 Zalo 联系我们，我们将立即为您保留车辆。',
      done: '已收到您的请求！', thanks: '谢谢，我们会尽快联系您。如需加急请致电: ', close: '关闭',
      services: ['机场接送 (新山一)', '包车 按小时 (5小时)', '包车 按天 / 跨省行程', '长期包车'] }
  };
  var T = I18N[LANG] || null;
  var modal, form, opened = false, openedAt = 0;

  function track(name, extra) {
    if (typeof gtag === 'function') {
      var p = { page_path: path, transport_type: 'beacon' };
      for (var k in extra || {}) p[k] = extra[k];
      gtag('event', name, p);
    }
  }

  function build() {
    if (modal) return;
    var today = new Date(); today.setMinutes(today.getMinutes() - today.getTimezoneOffset());
    modal = document.createElement('div');
    modal.className = 'bk-modal';
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-modal', 'true');
    modal.setAttribute('aria-labelledby', 'bk-title');
    modal.hidden = true;
    if (T) {
      modal.innerHTML =
        '<div class="bk-backdrop" data-bk-close></div>' +
        '<div class="bk-box">' +
        '<button type="button" class="bk-x" data-bk-close aria-label="' + T.close + '">×</button>' +
        '<p class="bk-eyebrow">' + T.eyebrow + '</p>' +
        '<h2 id="bk-title" class="bk-title">' + T.title + '</h2>' +
        '<p class="bk-sub">' + T.sub + '</p>' +
        '<form class="bk-form" novalidate>' +
        '<label>' + T.name + '<input name="name" autocomplete="name" required maxlength="80" placeholder="' + T.namePh + '"></label>' +
        '<label>' + T.phone + '<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required maxlength="20" placeholder="' + T.phonePh + '"></label>' +
        '<label>' + T.service + '<select name="service">' + T.services.map(function (s) {
          return '<option>[' + LANG.toUpperCase() + '] ' + s + '</option>';
        }).join('') + '</select></label>' +
        '<div class="bk-row"><label>' + T.date + '<input name="date" type="date" min="' + today.toISOString().slice(0, 10) + '"></label>' +
        '<label>' + T.days + '<input name="days" type="number" min="1" max="60" inputmode="numeric" placeholder="' + T.daysPh + '"></label></div>' +
        '<label>' + T.pickup + '<input name="pickup" maxlength="160" placeholder="' + T.pickupPh + '"></label>' +
        '<label>' + T.note + '<textarea name="note" rows="2" maxlength="600" placeholder="' + T.notePh + '"></textarea></label>' +
        '<input name="website" tabindex="-1" autocomplete="off" class="bk-hp" aria-hidden="true">' +
        '<p class="bk-msg" role="status" aria-live="polite"></p>' +
        '<button type="submit" class="btn btn--ember bk-submit">' + T.submit + '</button>' +
        '<p class="bk-alt">' + T.alt + ' <a href="tel:' + HOT + '">' + HOT_TXT + '</a> · <a href="https://wa.me/84906868764" target="_blank" rel="noopener">WhatsApp</a> · <a href="https://t.me/+84906868764" target="_blank" rel="noopener">Telegram</a></p>' +
        '</form></div>';
    } else
    modal.innerHTML =
      '<div class="bk-backdrop" data-bk-close></div>' +
      '<div class="bk-box">' +
      '<button type="button" class="bk-x" data-bk-close aria-label="Đóng">×</button>' +
      '<p class="bk-eyebrow">Giữ xe miễn phí · Gọi lại báo giá ngay</p>' +
      '<h2 id="bk-title" class="bk-title">Đặt Lịch Xe Kia Carnival</h2>' +
      '<p class="bk-sub">Để lại thông tin, nhân viên gọi lại báo giá chính xác theo ngày và hành trình của bạn.</p>' +
      '<form class="bk-form" novalidate>' +
      '<label>Họ tên<input name="name" autocomplete="name" required maxlength="80" placeholder="Nguyễn Văn A"></label>' +
      '<label>Số điện thoại / Zalo<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required maxlength="20" placeholder="09xx xxx xxx"></label>' +
      '<label>Dịch vụ<select name="service">' + services.map(function (s) {
        return '<option' + (s === guess ? ' selected' : '') + '>' + s + '</option>';
      }).join('') + '</select></label>' +
      '<div class="bk-row"><label>Ngày nhận xe<input name="date" type="date" min="' + today.toISOString().slice(0, 10) + '"></label>' +
      '<label>Số ngày<input name="days" type="number" min="1" max="60" inputmode="numeric" placeholder="VD: 10"></label></div>' +
      '<label>Nơi nhận xe / lộ trình<input name="pickup" maxlength="160" placeholder="VD: Quận 7 → về quê Cần Thơ"></label>' +
      '<label>Ghi chú<textarea name="note" rows="2" maxlength="600" placeholder="Số người, giờ đi, yêu cầu thêm..."></textarea></label>' +
      '<input name="website" tabindex="-1" autocomplete="off" class="bk-hp" aria-hidden="true">' +
      '<p class="bk-msg" role="status" aria-live="polite"></p>' +
      '<button type="submit" class="btn btn--ember bk-submit">Gửi Yêu Cầu Đặt Xe</button>' +
      '<p class="bk-alt">Hoặc gọi ngay <a href="tel:' + HOT + '">' + HOT_TXT + '</a> · <a href="https://zalo.me/' + HOT + '" target="_blank" rel="noopener">Nhắn Zalo</a></p>' +
      '</form></div>';
    document.body.appendChild(modal);
    form = modal.querySelector('form');
    modal.addEventListener('click', function (e) { if (e.target.hasAttribute('data-bk-close')) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !modal.hidden) close(); });
    form.addEventListener('submit', submit);
  }

  function open(source) {
    build();
    if (!modal.hidden) return;
    modal.hidden = false;
    document.documentElement.classList.add('bk-lock');
    openedAt = Date.now();
    opened = true;
    try { localStorage.setItem('bk_seen', String(Date.now())); } catch (e) {}
    setTimeout(function () { var f = form.querySelector('input[name=name]'); if (f) f.focus(); }, 60);
    track('booking_open', { source: source || 'button' });
  }
  function close() {
    modal.hidden = true;
    document.documentElement.classList.remove('bk-lock');
  }

  function submit(e) {
    e.preventDefault();
    var msg = form.querySelector('.bk-msg'), btn = form.querySelector('.bk-submit');
    var data = {};
    Array.prototype.forEach.call(form.elements, function (el) { if (el.name) data[el.name] = el.value.trim(); });
    var digits = data.phone.replace(/\D/g, '');
    if (!data.name || digits.length < 8 || digits.length > 15) {
      msg.className = 'bk-msg is-err';
      msg.textContent = T ? T.err : 'Vui lòng nhập họ tên và số điện thoại đúng.';
      return;
    }
    data.page = path;
    data.lang = LANG;
    data.elapsed = Date.now() - openedAt;
    btn.disabled = true; btn.textContent = T ? T.sending : 'Đang gửi...';
    fetch('/api/lead', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (j) {
        if (!j.ok) throw new Error('fail');
        form.innerHTML = T
          ? '<div class="bk-done"><p class="bk-title">' + T.done + '</p><p>' + T.thanks + '<a href="tel:' + HOT + '">' + HOT_TXT + '</a></p></div>'
          : '<div class="bk-done"><p class="bk-title">Đã nhận yêu cầu!</p>' +
          '<p>Cảm ơn ' + data.name.replace(/[<>&]/g, '') + '. Nhân viên sẽ gọi lại số ' + data.phone.replace(/[<>&]/g, '') +
          ' trong ít phút. Cần gấp? Gọi <a href="tel:' + HOT + '">' + HOT_TXT + '</a>.</p></div>';
        track('generate_lead', { service: data.service });
      })
      .catch(function () {
        btn.disabled = false; btn.textContent = T ? T.submit : 'Gửi Yêu Cầu Đặt Xe';
        msg.className = 'bk-msg is-err';
        if (T) { msg.textContent = T.fail; return; }
        msg.innerHTML = 'Chưa gửi được. Vui lòng gọi <a href="tel:' + HOT + '">' + HOT_TXT + '</a> hoặc nhắn Zalo, chúng tôi giữ xe ngay.';
      });
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-booking], a[href="#dat-xe"]');
    if (!t) return;
    e.preventDefault();
    open(t.getAttribute('data-booking') || 'link');
  });

  document.addEventListener('DOMContentLoaded', function () {
    // Nút nổi: máy tính góc phải; điện thoại thêm vào cụm nút gọi/Zalo
    var fab = document.createElement('button');
    fab.type = 'button';
    fab.className = 'bk-fab';
    fab.setAttribute('data-booking', 'nut_noi');
    fab.innerHTML = '<span aria-hidden="true">📅</span> ' + (LANG === 'en' ? 'Book now' : LANG === 'ko' ? '예약하기' : LANG === 'zh' ? '立即预订' : 'Đặt lịch xe');
    document.body.appendChild(fab);
    var mc = document.querySelector('.mobile-cta');
    if (mc) {
      var mb = document.createElement('button');
      mb.type = 'button';
      mb.className = 'mobile-cta__btn mobile-cta__btn--book';
      mb.setAttribute('data-booking', 'nut_noi_mobile');
      mb.setAttribute('aria-label', LANG === 'en' ? 'Book now' : LANG === 'ko' ? '예약하기' : LANG === 'zh' ? '立即预订' : 'Đặt lịch xe');
      mb.textContent = '📅';
      mc.insertBefore(mb, mc.firstChild);
    }
    if (/lien-he|chinh-sach|dieu-khoan/.test(path)) return;
    // Tự mở 1 lần / 3 ngày khi khách đã đọc quá nửa trang và ở lại trên 25 giây
    var seen = 0;
    try { seen = Number(localStorage.getItem('bk_seen')) || 0; } catch (e) {}
    if (Date.now() - seen < 3 * 864e5) return;
    var start = Date.now();
    function check() {
      if (opened) return window.removeEventListener('scroll', check);
      var max = document.documentElement.scrollHeight - innerHeight;
      if (max > 0 && scrollY / max > 0.5 && Date.now() - start > 25000) {
        window.removeEventListener('scroll', check);
        open('tu_dong');
      }
    }
    window.addEventListener('scroll', check, { passive: true });
  });
})();

/* Lightbox cho thư viện ảnh đội xe */
(function () {
  var box, img, cap, list, idx;
  function show(i) {
    idx = (i + list.length) % list.length;
    var a = list[idx], im = a.querySelector('img');
    img.src = a.getAttribute('href');
    img.alt = im ? im.alt : '';
    cap.textContent = a.getAttribute('data-cap') || (im ? im.alt : '');
  }
  function close() {
    if (!box) return;
    box.classList.remove('is-open');
    setTimeout(function () { if (box) { box.remove(); box = null; } }, 250);
    document.removeEventListener('keydown', onKey);
  }
  function onKey(e) {
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowRight') show(idx + 1);
    else if (e.key === 'ArrowLeft') show(idx - 1);
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('.fleet-gallery a');
    if (!a) return;
    e.preventDefault();
    list = Array.prototype.slice.call(a.parentNode.querySelectorAll('a'));
    box = document.createElement('div');
    box.className = 'lb';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.innerHTML = '<button type="button" class="lb__x" aria-label="Close">×</button><button type="button" class="lb__p" aria-label="Previous">‹</button><img alt=""><p></p><button type="button" class="lb__n" aria-label="Next">›</button>';
    img = box.querySelector('img'); cap = box.querySelector('p');
    box.addEventListener('click', function (ev) {
      if (ev.target.classList.contains('lb__p')) show(idx - 1);
      else if (ev.target.classList.contains('lb__n')) show(idx + 1);
      else if (ev.target !== img) close();
    });
    document.body.appendChild(box);
    show(list.indexOf(a));
    requestAnimationFrame(function () { box.classList.add('is-open'); });
    document.addEventListener('keydown', onKey);
  });
})();
