// Nhận form đặt lịch xe từ website và gửi về Telegram.
// Token bot và chat id đặt trong Vercel > Settings > Environment Variables:
//   TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID  (không bao giờ đưa vào mã phía trình duyệt)

const LIMIT = { name: 80, phone: 20, service: 60, date: 20, days: 10, pickup: 160, note: 600, page: 200 };

function clean(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max);
}
function esc(s) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ ok: false, error: 'method' });
  }
  const token = process.env.TELEGRAM_BOT_TOKEN;
  const chatId = process.env.TELEGRAM_CHAT_ID;
  if (!token || !chatId) return res.status(503).json({ ok: false, error: 'not_configured' });

  let body = req.body;
  if (typeof body === 'string') {
    try { body = JSON.parse(body); } catch (e) { body = {}; }
  }
  body = body || {};

  // Bẫy bot: ô ẩn "website" phải để trống; form gửi quá nhanh (<3 giây) cũng bỏ qua
  if (body.website) return res.status(200).json({ ok: true });
  if (Number(body.elapsed) > 0 && Number(body.elapsed) < 3000) return res.status(200).json({ ok: true });

  const d = {};
  for (const k of Object.keys(LIMIT)) d[k] = clean(body[k], LIMIT[k]);
  const digits = d.phone.replace(/\D/g, '');
  if (!d.name || digits.length < 8 || digits.length > 15) {
    return res.status(400).json({ ok: false, error: 'invalid' });
  }

  const time = new Date().toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' });
  const lines = [
    { en: '🌏 <b>KHÁCH NƯỚC NGOÀI (TIẾNG ANH) ĐẶT XE CARNIVAL</b>', ko: '🇰🇷 <b>KHÁCH HÀN QUỐC ĐẶT XE CARNIVAL</b>', zh: '🇨🇳 <b>KHÁCH TRUNG QUỐC ĐẶT XE CARNIVAL</b>' }[clean(body.lang, 2)] ||
      '🚐 <b>KHÁCH ĐẶT LỊCH XE CARNIVAL</b>',
    '',
    `👤 Tên: <b>${esc(d.name)}</b>`,
    `📞 SĐT: <b>${esc(d.phone)}</b>`,
    d.service && `🔑 Dịch vụ: ${esc(d.service)}`,
    d.date && `📅 Ngày nhận xe: ${esc(d.date)}`,
    d.days && `⏳ Số ngày: ${esc(d.days)}`,
    d.pickup && `📍 Nhận xe / lộ trình: ${esc(d.pickup)}`,
    d.note && `📝 Ghi chú: ${esc(d.note)}`,
    '',
    `🌐 Trang: ${esc(d.page || '-')}`,
    `🕒 ${time}`,
  ].filter(Boolean);

  try {
    const r = await fetch(`https://api.telegram.org/bot${token}/sendMessage`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ chat_id: chatId, text: lines.join('\n'), parse_mode: 'HTML', disable_web_page_preview: true }),
    });
    if (!r.ok) return res.status(502).json({ ok: false, error: 'telegram' });
    return res.status(200).json({ ok: true });
  } catch (e) {
    return res.status(502).json({ ok: false, error: 'network' });
  }
};
