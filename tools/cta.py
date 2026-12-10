"""Khối CTA dùng chung: chèn giữa bài blog và nút đặt lịch trong khung cta-band.

apply_blog(html, slug)  -> chèn CTA giữa bài + CTA trước FAQ (idempotent, có marker)
apply_band(html)        -> thêm nút "Đặt Lịch Online" vào khung cta-band cuối trang
"""
import re

HOT = '<a href="tel:0906868764" class="btn btn--ember">Gọi 090.6868.764</a>'
BOOK = '<a href="#dat-xe" class="btn btn--ghost" data-booking="{src}">Đặt Lịch Online</a>'
ZALO = '<a href="https://zalo.me/0906868764" class="btn btn--ghost" target="_blank" rel="noopener">Nhắn Zalo</a>'

TU_LAI_WORDS = ("tu-lai", "tet", "ve-que", "chuc-tet", "noel", "duong-lich")


# Slug có chữ "tet"/"noel" nhưng nội dung là dịch vụ có tài xế
TAI_XE_SLUGS = {"thue-xe-di-chuc-tet-tham-ho-hang", "thue-xe-don-viet-kieu-ve-tet",
                "thue-xe-di-da-lat-dip-tet", "thue-xe-di-choi-noel-sai-gon"}


def kind_of(slug):
    if slug in TAI_XE_SLUGS:
        return "tai-xe"
    return "tu-lai" if any(w in slug for w in TU_LAI_WORDS) else "tai-xe"


def box(title, text, src):
    return (f'<!-- cta:{src}:start -->\n<div class="inline-cta">\n'
            f'  <p class="inline-cta__t">{title}</p>\n  <p>{text}</p>\n'
            f'  <div class="inline-cta__btns">{HOT} {BOOK.format(src=src)} {ZALO}</div>\n'
            f'</div>\n<!-- cta:{src}:end -->\n')


def mid_box(slug):
    if kind_of(slug) == "tu-lai":
        return box("Giữ xe Carnival tự lái Tết 2027",
                   "Tết Nguyên Đán: <strong>3.000.000đ/ngày, combo 10 ngày</strong>. Cọc sớm hoặc thuê nhiều ngày giá tốt hơn. "
                   "Ngày thường 1.800.000đ/ngày, 300km. Xe 7 chỗ thường kín lịch từ giữa tháng 12.",
                   "giua_bai")
    return box("Cần xe Carnival có tài xế cho chuyến này?",
               "Theo ngày <strong>2.500.000đ</strong> (10 giờ/100km), theo giờ 2.000.000đ/5 giờ, đi tỉnh báo giá trọn gói "
               "theo hành trình. Dịp Tết có tài xế: báo giá theo lộ trình cụ thể.",
               "giua_bai")


def end_box(slug):
    return box("Chốt lịch xe trong 5 phút",
               "Gửi ngày đi, điểm đón và số người: nhân viên gọi lại báo giá chính xác, giữ xe ngay khi bạn đồng ý. "
               "Xe đậu tại 2B Bàu Bàng, P. Tân Bình; giao xe tận nơi khắp TP.HCM.",
               "cuoi_bai")


def _strip(html, src):
    return re.sub(rf"<!-- cta:{src}:start -->.*?<!-- cta:{src}:end -->\n+", "", html, flags=re.S)


def apply_blog(html, slug):
    html = _strip(_strip(html, "giua_bai"), "cuoi_bai")
    a = html.index('<article')
    b = html.index('</article>', a)
    art = html[a:b]
    hs = [m.start() for m in re.finditer(r"<h2[ >]", art)]
    faq = art.find("<h2>Câu hỏi thường gặp</h2>")
    body_hs = [h for h in hs if faq < 0 or h < faq]
    # Giữa bài: trước h2 ở khoảng giữa thân bài (bỏ qua h2 đầu tiên)
    if len(body_hs) >= 3:
        pos = body_hs[max(2, len(body_hs) // 2)] if len(body_hs) > 3 else body_hs[2]
        art = art[:pos] + mid_box(slug) + art[pos:]
    # Cuối bài: trước FAQ, nếu không có FAQ thì trước khối bài liên quan / cuối article
    faq = art.find("<h2>Câu hỏi thường gặp</h2>")
    if faq < 0:
        faq = art.find("<!-- internal-links:start -->")
    if faq < 0:
        faq = len(art)
    art = art[:faq] + end_box(slug) + "\n" + art[faq:]
    return html[:a] + art + html[b:]


def apply_band(html):
    if 'data-booking="khung_dat_xe"' in html:
        return html
    i = html.find('<section class="cta-band">')
    if i < 0:
        return html
    j = html.find("</section>", i)
    seg = html[i:j]
    m = re.search(r'<a href="tel:0906868764" class="btn btn--ember">[^<]*</a>', seg)
    if not m:
        return html
    seg = seg[:m.end()] + '\n    ' + BOOK.format(src="khung_dat_xe") + seg[m.end():]
    return html[:i] + seg + html[j:]
