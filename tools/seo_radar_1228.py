"""Tối ưu theo AI Radar 28/12/2026: H2/H3 từ khóa trang chủ, xoay anchor link nội bộ, bổ sung H2 cho bài đang hạng 4-10."""
import re, zlib, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def rd(p):
    b = Path(p).read_bytes(); return b.decode("utf-8").replace("\r\n", "\n"), b"\r\n" in b
def wr(p, t, c): Path(p).write_bytes((t.replace("\n", "\r\n") if c else t).encode("utf-8"))
def ins_before(t, marker, block, last=False):
    i = t.rfind(marker) if last else t.index(marker)
    assert i >= 0, marker
    return t[:i] + block + t[i:]

# ---------- 1. Trang chủ
p = ROOT / "index.html"; t, c = rd(p)
t = t.replace("<title>Thuê Xe Carnival TPHCM – Tự Lái 1,8Tr, Có Tài Xế Từ 2Tr</title>", "<title>Thuê Xe Kia Carnival TPHCM – Tự Lái 1,8Tr, Có Tài Xế 2Tr</title>")
if 'id="dich-vu-carnival"' not in t:
    cards = [
     ("/bang-gia.html", "Thuê Xe Carnival Có Tài Xế TPHCM", "Tài xế kinh nghiệm, giá rõ ràng: 2.000.000đ/5 giờ hoặc 2.500.000đ/ngày (10 giờ, 100km)."),
     ("/thue-xe-tu-lai.html", "Thuê Xe Kia Carnival Tự Lái", "Giá thuê xe Carnival tự lái 1.800.000đ/ngày, định mức 300km, cọc 15 triệu hoặc thế chấp."),
     ("/bang-gia-thue-xe-carnival-di-tinh.html", "Cho Thuê Xe Carnival Đi Tỉnh", "Thuê xe đi tỉnh, liên tỉnh từ TPHCM: Vũng Tàu, Mũi Né, Cần Thơ, Đà Lạt, Nha Trang."),
     ("/thue-xe-carnival-di-vung-tau.html", "Thuê Xe Carnival Vũng Tàu", "Một chiều 2.000.000đ, khứ hồi trong ngày 4.000.000đ, xe 7 chỗ rộng cho cả gia đình."),
     ("/thue-xe-carnival-di-da-lat.html", "Thuê Xe Carnival Đà Lạt", "Một chiều 4.500.000đ; gói 3 ngày 2 đêm 10.000.000đ, tài xế quen đèo Bảo Lộc."),
     ("/thue-xe-dai-han.html", "Thuê Xe Theo Tháng Tại TPHCM", "60.000.000đ/tháng, tối thiểu 3 tháng, 2.500km/tháng, tài xế riêng cho doanh nghiệp."),
     ("/blog/xe-du-lich-7-cho-tphcm.html", "Thuê Xe Du Lịch 7 Chỗ Cho Gia Đình", "Xe du lịch 7 chỗ cho gia đình, nhóm bạn, đoàn nhỏ: cách chọn xe và dự trù chi phí."),
     ("/thue-xe-tet-2027.html", "Thuê Xe Tự Lái Tết 2027", "Tự lái 3.000.000đ/ngày combo 10 ngày, cọc sớm giá tốt hơn. Có tài xế báo giá theo hành trình."),
     ("/dua-don-san-bay.html", "Thuê Xe Carnival Đón Sân Bay", "Đón sân bay Tân Sơn Nhất 1.200.000đ, tiễn 1.000.000đ, miễn phí chờ delay 1 giờ."),
    ]
    cs = "\n".join(f'      <a href="{h}" class="card">\n        <h3>{a}</h3>\n        <p>{b}</p>\n      </a>' for h, a, b in cards)
    block = f'''<section class="section" id="dich-vu-carnival">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow">Các gói thuê xe Carnival</span>
        <h2 class="h2">Thuê Xe Carnival HCM: Chọn Gói Theo Nhu Cầu</h2>
        <p class="lede" style="margin-top:12px;">Cho thuê xe Kia Carnival TPHCM theo giờ, theo ngày, theo tháng, đi tỉnh, có tài xế hoặc tự lái. Chọn gói phù hợp rồi gọi 090.6868.764 hoặc nhắn WhatsApp để chốt xe.</p>
      </div>
    </div>
    <div class="grid grid--3" style="margin-top:28px;">
{cs}
    </div>
  </div>
</section>

<section class="section section--tight section--panel" id="carnival-la-xe-gi">
  <div class="container" style="max-width:860px;">
    <h2 class="h2">Kia Carnival Là Xe Gì? Xe Hơi Carnival 7–8 Chỗ</h2>
    <p style="margin-top:14px;">Kia Carnival (xe hơi Carnival, ở Mỹ gọi là Sedona) là dòng minivan 7–8 chỗ của hãng Kia, nổi tiếng nhờ cửa trượt hai bên, hàng ghế 2 dạng captain seat bọc da và khoang hành lý rộng. Đội xe của chúng tôi là <a href="/doi-xe.html">Kia Carnival đời mới 2023–2024</a> màu đen và màu trắng, giá thuê xe Carnival từ 1.800.000đ/ngày (tự lái) hoặc 2.000.000đ (có tài xế, 5 giờ).</p>
    <h3 style="margin-top:22px;">Thuê Xe Carnival 7 Chỗ Và 8 Chỗ Tự Lái</h3>
    <p>Muốn <a href="/thue-xe-tu-lai.html">thuê xe Carnival 7 chỗ tự lái</a> hay 8 chỗ, bạn chỉ cần cho biết số người và lượng hành lý, chúng tôi xếp cấu hình phù hợp. Xem thêm <a href="/blog/so-sanh-kia-carnival-voi-cac-dong-xe-7-cho.html">so sánh Kia Carnival 8 chỗ với Innova, Fortuner, Xpander</a> và <a href="/blog/kia-carnival-cho-duoc-bao-nhieu-hanh-ly.html">Carnival chở được bao nhiêu hành lý</a>.</p>
  </div>
</section>

'''
    t = ins_before(t, '<section class="section">\n  <div class="container">\n    <div class="section-head">\n      <div>\n        <span class="eyebrow">', "", False) if False else t
    i = t.rfind("<section", 0, t.index("Câu Hỏi Về Thuê Xe Carnival</h2>"))
    t = t[:i] + block + t[i:]
wr(p, t, c)

# ---------- 2. Xoay anchor link nội bộ
V_HOME = ["Thuê xe Kia Carnival TPHCM", "Thuê xe Carnival có tài xế", "Giá thuê xe Kia Carnival", "Cho thuê xe Carnival TPHCM", "Thuê xe Carnival 7 chỗ",
          "Thuê xe Carnival HCM", "Cho thuê xe Kia Carnival", "Thuê xe Kia Carnival có tài xế", "Thuê xe Carnival SG"]
V_TULAI = ["Thuê xe Carnival tự lái", "Giá thuê xe Carnival tự lái", "Thuê xe Kia Carnival tự lái", "Thuê Carnival tự lái TPHCM", "Thuê xe Carnival 8 chỗ tự lái"]
OLD_HOME = {"Dịch vụ thuê xe 7 chỗ có tài xế", "Thuê xe Kia Carnival TPHCM", "Thuê xe Kia Carnival TP.HCM", "Thuê xe 7 chỗ có tài xế TP.HCM",
            "Cho thuê xe 7 chỗ tại TP.HCM", "thuê xe 7 chỗ có tài xế TP.HCM"}
OLD_TL = {"Thuê xe tự lái 7 chỗ TP.HCM", "Thuê Carnival tự lái", "Thuê xe tự lái TP.HCM"}
n = 0
for f in sorted(glob.glob(str(ROOT / "blog" / "*.html")) + glob.glob(str(ROOT / "*.html"))):
    name = Path(f).name
    if name in ("index.html", "thue-xe-tu-lai.html"):
        continue
    t, c = rd(f); orig = t
    k = zlib.crc32(name.encode())
    def sub(m, href, olds, V, salt):
        global n
        if m.group(2).strip() not in olds:
            return m.group(0)
        n += 1
        return f'<a href="{href}"{m.group(1)}>{V[(k // salt) % len(V)]}</a>'
    t = re.sub(r'<a href="/"([^>]*)>([^<]*)</a>', lambda m: sub(m, "/", OLD_HOME, V_HOME, 3), t)
    t = re.sub(r'<a href="/thue-xe-tu-lai\.html"([^>]*)>([^<]*)</a>', lambda m: sub(m, "/thue-xe-tu-lai.html", OLD_TL, V_TULAI, 5), t)
    if t != orig:
        wr(f, t, c)
print("anchors rotated:", n)

# ---------- 3. Bổ sung H2 cho bài/trang đang hạng cao
def add_before_faq(page, html_block, marker="<h2>Câu hỏi thường gặp</h2>"):
    p = ROOT / page; t, c = rd(p)
    if html_block[:60] in t:
        return
    t = ins_before(t, marker, html_block)
    wr(p, t, c)

add_before_faq("blog/khi-nao-nen-thue-xe-carnival-theo-gio.html", '''<h2>Thuê Xe Carnival Giá Rẻ: Chọn Đúng Gói Để Không Trả Dư</h2>
<p>Muốn <a href="/bang-gia.html">thuê xe Carnival giá rẻ</a>, cách tiết kiệm nhất không phải là tìm giá thấp nhất mà là chọn đúng gói. Đi 2–3 điểm trong buổi thì gói 5 giờ 2.000.000đ rẻ hơn gói ngày 2.500.000đ. Đi 7 người thì chia ra chỉ khoảng 285.000đ/người cho 5 giờ. Tự cầm lái thì <a href="/thue-xe-tu-lai.html">giá 1.800.000đ/ngày</a>. Báo trước lịch trình để tránh phát sinh giờ và km.</p>
<h2>Thuê Xe Tháng Kia Carnival Cho Doanh Nghiệp, Gia Đình</h2>
<p>Nếu cần xe mỗi ngày, <a href="/thue-xe-dai-han.html">thuê xe tháng Kia Carnival</a> giá 60.000.000đ/tháng (tối thiểu 3 tháng, 2.500km/tháng), tài xế riêng, giá cố định. Thuê theo giờ phù hợp việc lẻ; từ khoảng 24 giờ dùng mỗi tháng trở lên nên so sánh với gói tháng.</p>
''')
add_before_faq("blog/so-sanh-kia-carnival-voi-cac-dong-xe-7-cho.html", '''<h2>So Sánh Kia Carnival 8 Seater (8 Chỗ) Với Xe 7 Chỗ Khác</h2>
<p>Khi so sánh Kia Carnival 8 seater với Innova, Fortuner hay Xpander, điểm khác biệt lớn là kích thước và sự thoải mái ở các hàng ghế sau: Carnival là minivan lớn, có cửa trượt hai bên, trần cao, đi người lớn ở hàng 3 vẫn thoáng. Cấu hình 7 chỗ có hai ghế captain riêng ở hàng 2; cấu hình 8 chỗ chở được thêm một người. Báo số người cho chúng tôi, bạn sẽ được xếp cấu hình phù hợp. Xem <a href="/doi-xe.html">đội xe Carnival</a> hoặc <a href="/">thuê xe Kia Carnival TPHCM</a>.</p>
''')
p = ROOT / "blog/thue-xe-carnival-di-cua-khau-moc-bai.html"; t, c = rd(p)
t = t.replace("<h2>Lộ trình và thời gian di chuyển</h2>", "<h2>Thuê Xe Đi Mộc Bài: Lộ Trình Và Thời Gian Di Chuyển</h2>").replace("<h2>Giá thuê xe Carnival đi Mộc Bài</h2>", "<h2>Giá Thuê Xe Đi Mộc Bài Bằng Carnival</h2>")
wr(p, t, c)

# bản mới nhất: ve-chung-toi + doi-xe
newest = '''<section class="section section--tight">
  <div class="container" style="max-width:860px;">
    <h2 class="h2">Thuê Xe Carnival Bản Mới Nhất</h2>
    <p style="margin-top:14px;">Muốn <a href="/doi-xe.html">thuê xe Carnival bản mới nhất</a>, bạn có thể chọn Kia Carnival đời 2023–2024 trong đội xe của chúng tôi, gồm xe màu đen và màu trắng, ghế captain bọc da cam đất, cửa trượt hai bên và khoang hành lý rộng. Xe được vệ sinh trước mỗi chuyến, giao xe tận nơi tại TP.HCM. Xem <a href="/bang-gia.html">bảng giá</a> hoặc <a href="/">thuê xe Kia Carnival TPHCM</a>.</p>
  </div>
</section>

'''
for page, marker in (("ve-chung-toi.html", '<section class="section section--tight related-guides">'), ("doi-xe.html", '<section class="section section--tight related-guides">')):
    p = ROOT / page; t, c = rd(p)
    if "Thuê Xe Carnival Bản Mới Nhất" not in t:
        wr(p, ins_before(t, marker, newest), c)

# Tết: thêm liên kết tới bài tự lái Tết 2027
tet = '<p>Xem thêm: <a href="/blog/thue-xe-tu-lai-tet-2027.html">thuê xe tự lái Tết 2027</a> – combo 10 ngày 3.000.000đ/ngày, đặt cọc sớm giá tốt hơn.</p>\n      '
for f in glob.glob(str(ROOT / "blog" / "*tet*.html")) + [str(ROOT / "thue-xe-tet-2027.html")]:
    if f.endswith("thue-xe-tu-lai-tet-2027.html"):
        continue
    t, c = rd(f)
    if "thue-xe-tu-lai-tet-2027.html\">thuê xe tự lái Tết 2027" in t or "<!-- internal-links:start -->" not in t:
        continue
    wr(f, ins_before(t, "<!-- internal-links:start -->", tet), c)
print("done")
