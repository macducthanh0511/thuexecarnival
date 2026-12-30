"""Trang landing thương mại (30/12/2026): tuyến đi tỉnh có giá + trang theo nhóm khách. Chạy: python -X utf8 tools/page_tool.py tools/data/page_thuong_mai_2026_12_30.py"""
DATE = "2026-12-30"
BASE = "https://www.thuexekiacarnival.vn"
PAY = "Đặt cọc 30%, phần còn lại thanh toán sau chuyến."


def cards4(items):
    return "\n".join(f'      <div class="card">\n        <div class="card-icon">{i}</div>\n        <h3>{t}</h3>\n        <p>{d}</p>\n      </div>' for i, t, d in items)


def price_cards(items):
    return "\n".join(f'      <div class="card">\n        <span class="card-index">{k}</span>\n        <h3>{t}</h3>\n        <p style="color:var(--gold); font-family:\'Oswald\',sans-serif; font-size:20px; margin-top:6px;">{v}</p>\n      </div>' for k, t, v in items)


def sections(why_title, why, price_title, prices, price_note, prose):
    return f"""
<section class="section">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow">Cam kết</span>
        <h2 class="h2">{why_title}</h2>
      </div>
    </div>
    <div class="grid grid--4">
{cards4(why)}
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow">Bảng giá</span>
        <h2 class="h2">{price_title}</h2>
      </div>
    </div>
    <div class="grid grid--{2 if len(prices) % 2 == 0 else 3}">
{price_cards(prices)}
    </div>
    <p style="margin-top:22px; font-size:13.5px; color:#9AA3AF;">{price_note} {PAY} Xem thêm <a href="/bang-gia.html" style="color:var(--gold);">bảng giá đầy đủ</a> và <a href="/bang-gia-thue-xe-carnival-di-tinh.html" style="color:var(--gold);">bảng giá đi tỉnh</a>.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="prose">
{prose}
    </div>
  </div>
</section>
"""


def page(slug, seo, desc, h1, h1p, crumb, eyebrow, lede, image, alt, secs, faq_title, faqs, guides, cta_e, cta_t, offer=None):
    d = dict(slug=slug, seo_title=seo, desc=desc, h1=h1, h1_plain=h1p, crumb=crumb, eyebrow=eyebrow, lede=lede, image=image, alt=alt,
             sections=secs, faq_title=faq_title, faqs=faqs, guides=guides, cta_eyebrow=cta_e, cta_title=cta_t)
    ld = {"@context": "https://schema.org", "@type": "Service", "name": h1p, "serviceType": h1p, "url": f"{BASE}/{slug}.html",
          "provider": {"@type": "AutoRental", "@id": f"{BASE}/#business", "name": "Thuê Xe Kia Carnival VIP", "telephone": "+84906868764"},
          "areaServed": "TP. Hồ Chí Minh và các tỉnh lân cận"}
    if offer:
        ld["offers"] = [{"@type": "Offer", "name": n, "price": str(p), "priceCurrency": "VND"} for n, p in offer]
    d["extra_ld"] = [ld]
    return d


G = lambda *a: list(a)
PAGES = []

# ------------------------------------------------ Nha Trang
PAGES.append(page(
    "thue-xe-carnival-di-nha-trang",
    "Thuê Xe Đi Nha Trang Từ TPHCM | Carnival Có Tài Xế 5,5Tr",
    "Thuê xe Kia Carnival 7-8 chỗ đi Nha Trang từ TPHCM có tài xế: 1 chiều 5.500.000đ, khứ hồi 11.000.000đ, 440-450km, ghế thương gia. Gọi 090.6868.764.",
    "Thuê Xe Carnival<br>Đi Nha Trang", "Thuê Xe Carnival Đi Nha Trang", "Xe đi Nha Trang", "Có tài xế · TP.HCM ⇄ Nha Trang",
    "Thuê xe Kia Carnival đi Nha Trang từ TP.HCM: 440-450km đường dài, tài xế kinh nghiệm, ghế thương gia, giá 1 chiều 5.500.000đ, khứ hồi 11.000.000đ. Cả nhà đi cùng một xe, không phải đổi chuyến.",
    "ngoai-that-trang-goc-34-01", "Kia Carnival màu trắng sẵn sàng cho chuyến đi đường dài từ TP.HCM ra Nha Trang",
    sections("Vì Sao Thuê Xe Carnival Đi Nha Trang",
             [("🛣️", "Tài Xế Quen Đường Dài", "Tuyến cao tốc Long Thành – Dầu Giây – Phan Thiết rồi QL1A, tài xế chia chặng nghỉ hợp lý, không chạy một mạch."),
              ("💺", "Ghế Thương Gia", "Ghế captain hàng 2 có tay vịn, bệ để chân, đỡ mệt hơn nhiều so với xe khách trên chặng 7-8 giờ."),
              ("🧳", "Đủ Chỗ Hành Lý", "Khoang sau rộng cho vali cả nhà, đồ biển, xe đẩy trẻ em."),
              ("🏨", "Đón Trả Tận Nơi", "Đón tận nhà tại TP.HCM, trả đến khách sạn ở Nha Trang, không phải chuyển tuyến.")],
             "Giá Thuê Xe Đi Nha Trang",
             [("Liên tỉnh · 1 chiều", "TP.HCM ⇄ Nha Trang", "5.500.000đ"), ("Liên tỉnh · Khứ hồi", "TP.HCM ⇄ Nha Trang", "11.000.000đ")],
             "* Giá có tài xế, xe Kia Carnival 7-8 chỗ. Khứ hồi bằng 2 lần giá 1 chiều. Chuyến nhiều ngày (ở lại Nha Trang, đi tour đảo) được báo giá trọn gói theo lịch trình.",
             """      <h2>Đường đi TP.HCM – Nha Trang bao lâu</h2>
      <p>Nha Trang cách TP.HCM khoảng 440-450km, đi theo cao tốc Long Thành – Dầu Giây, cao tốc Dầu Giây – Phan Thiết, quốc lộ 1A qua Cam Ranh, tổng thời gian khoảng 7-8 giờ tùy giao thông. Nên xuất phát lúc 5h-5h30, nghỉ ăn sáng ở khu vực Phan Thiết và dừng chân ở Cam Ranh. Nhiều đoàn ghé Phan Thiết hoặc <a href="/thue-xe-carnival-di-mui-ne.html">Mũi Né</a> một đêm để đỡ mệt.</p>
      <h2>Nên đi một chiều hay khứ hồi</h2>
      <ul>
        <li><strong>1 chiều 5.500.000đ:</strong> bạn tự về bằng máy bay hoặc xe khác, hoặc đi tiếp lên <a href="/thue-xe-carnival-di-da-lat.html">Đà Lạt</a>.</li>
        <li><strong>Khứ hồi 11.000.000đ:</strong> xe đưa đi và đón về theo ngày hẹn; chia cho 7 người khoảng 1.570.000đ/người cho cả hai chiều.</li>
      </ul>
      <p>Đọc <a href="/blog/kinh-nghiem-thue-xe-di-nha-trang.html">kinh nghiệm thuê xe đi Nha Trang đường dài</a> với lịch trình 3 ngày 2 đêm. Muốn đi nhiều hơn một điểm trong chuyến, gửi lịch trình để được báo giá trọn gói.</p>"""),
    "Câu Hỏi Về Thuê Xe Đi Nha Trang",
    [("Thuê xe đi Nha Trang từ TPHCM giá bao nhiêu?", "Giá 1 chiều 5.500.000đ, khứ hồi 11.000.000đ, có tài xế, xe Kia Carnival 7-8 chỗ."),
     ("Từ TPHCM đến Nha Trang bao nhiêu km, mất bao lâu?", "Khoảng 440-450km, thường 7-8 giờ tùy giao thông và điểm nghỉ."),
     ("Có đi Nha Trang rồi lên Đà Lạt được không?", "Được. Chuyến nhiều điểm được báo giá trọn gói theo lịch trình, gửi số ngày và điểm đến để nhận giá."),
     ("Đặt xe thế nào?", "Gọi 090.6868.764 hoặc nhắn WhatsApp, gửi ngày đi, điểm đón và số người. " + PAY)],
    G(("/blog/kinh-nghiem-thue-xe-di-nha-trang.html", "Cẩm nang", "Kinh nghiệm thuê xe Carnival đi Nha Trang"),
      ("/thue-xe-carnival-di-mui-ne.html", "Tuyến", "Thuê xe Carnival đi Mũi Né"), ("/thue-xe-carnival-di-da-lat.html", "Tuyến", "Thuê xe Carnival đi Đà Lạt"),
      ("/bang-gia-thue-xe-carnival-di-tinh.html", "Bảng giá", "Bảng giá thuê xe đi tỉnh 2026")),
    "Đặt xe đi Nha Trang", "Gửi Lịch Trình, Nhận Giá Trong 5 Phút",
    offer=[("Thuê xe Carnival TP.HCM - Nha Trang 1 chiều", 5500000), ("Thuê xe Carnival TP.HCM - Nha Trang khứ hồi", 11000000)]))

# ------------------------------------------------ Bến Tre
PAGES.append(page(
    "thue-xe-carnival-di-ben-tre",
    "Thuê Xe Đi Bến Tre Từ TPHCM | Carnival 7 Chỗ Có Tài Xế 2,4Tr",
    "Thuê xe 7 chỗ đi Bến Tre từ TPHCM có tài xế: Carnival 1 chiều 2.400.000đ, khứ hồi trong ngày 4.800.000đ, 85-90km, lịch trình xứ dừa. Gọi 090.6868.764.",
    "Thuê Xe Carnival<br>Đi Bến Tre", "Thuê Xe Carnival Đi Bến Tre", "Xe đi Bến Tre", "Có tài xế · TP.HCM ⇄ Bến Tre",
    "Thuê xe 7 chỗ đi Bến Tre từ TP.HCM trong ngày: Kia Carnival có tài xế, khứ hồi 4.800.000đ, chia cho 7 người chỉ khoảng 690.000đ/người. Đi cồn Phụng, vườn dừa, chèo xuồng ba lá thoải mái.",
    "ngoai-that-trang-truoc-02", "Kia Carnival màu trắng đưa gia đình đi Bến Tre trong ngày từ TP.HCM",
    sections("Vì Sao Thuê Xe Carnival Đi Bến Tre",
             [("🧒", "Hợp Gia Đình", "Cửa trượt, ghế rộng cho trẻ nhỏ và ông bà, lên xuống dễ ở các bến tàu."),
              ("⏰", "Đón Sớm Tránh Kẹt", "Khuyến nghị xuất phát 6h30 để qua cửa ngõ An Lạc – Bình Chánh trước giờ cao điểm."),
              ("🛶", "Linh Hoạt Điểm Dừng", "Cồn Phụng, lò kẹo dừa, xe ngựa, chợ Bến Tre: đổi thứ tự tùy ý, tài xế chờ."),
              ("💰", "Giá Cố Định", "Không tăng giá cuối tuần theo ứng dụng, khứ hồi bằng 2 lần giá 1 chiều.")],
             "Giá Thuê Xe Đi Bến Tre",
             [("Liên tỉnh · 1 chiều", "TP.HCM ⇄ Bến Tre", "2.400.000đ"), ("Liên tỉnh · Khứ hồi trong ngày", "TP.HCM ⇄ Bến Tre", "4.800.000đ")],
             "* Giá có tài xế, xe 7-8 chỗ. Khứ hồi trong ngày 4.800.000đ chia cho đoàn 7 người khoảng 690.000đ/người.",
             """      <h2>Đường đi và thời gian</h2>
      <p>Bến Tre cách TP.HCM khoảng 85-90km, đi qua cao tốc TP.HCM – Trung Lương, nút giao Thân Cửu Nghĩa, QL60 và cầu Rạch Miễu. Thời gian khoảng 1 giờ 45 phút đến 2 giờ 15 phút ngày thường, cuối tuần cộng thêm 30-45 phút. Sau đợt sắp xếp đơn vị hành chính năm 2025, Bến Tre thuộc tỉnh Vĩnh Long nhưng vẫn là tên gọi quen thuộc của điểm đến xứ dừa.</p>
      <h2>Lịch trình 1 ngày gợi ý</h2>
      <ul>
        <li>6h30 đón tại nhà, khởi hành sớm.</li>
        <li>8h30 đi thuyền sang cồn Phụng hoặc cồn Quy, xem lò kẹo dừa, nghe đờn ca tài tử.</li>
        <li>10h30 đi xe ngựa, chèo xuồng ba lá trong rạch dừa nước.</li>
        <li>12h ăn trưa đặc sản, 14h ghé chợ mua kẹo dừa, 15h30 về TP.HCM.</li>
      </ul>
      <p>Chi tiết xem <a href="/blog/kinh-nghiem-thue-xe-di-ben-tre.html">kinh nghiệm thuê xe 7 chỗ đi Bến Tre</a>. Muốn kết hợp thêm <a href="/blog/thue-xe-di-my-tho.html">Mỹ Tho</a> hoặc đi tiếp <a href="/thue-xe-carnival-di-can-tho.html">Cần Thơ</a>, gửi lịch trình để được báo giá trọn gói.</p>"""),
    "Câu Hỏi Về Thuê Xe Đi Bến Tre",
    [("Thuê xe đi Bến Tre trong ngày giá bao nhiêu?", "Khứ hồi trong ngày 4.800.000đ, 1 chiều 2.400.000đ, có tài xế, xe Kia Carnival 7-8 chỗ."),
     ("Đi Bến Tre mất bao lâu?", "Khoảng 85-90km, 1 giờ 45 phút đến 2 giờ 15 phút ngày thường."),
     ("Có đi Bến Tre kết hợp Mỹ Tho được không?", "Được. Gửi lịch trình để được báo giá trọn gói."),
     ("Đặt xe thế nào?", "Gọi 090.6868.764 hoặc nhắn WhatsApp. " + PAY)],
    G(("/blog/kinh-nghiem-thue-xe-di-ben-tre.html", "Cẩm nang", "Kinh nghiệm thuê xe 7 chỗ đi Bến Tre"), ("/blog/thue-xe-di-my-tho.html", "Tuyến", "Thuê xe đi Mỹ Tho"),
      ("/thue-xe-7-cho-di-mien-tay.html", "Tuyến", "Thuê xe 7 chỗ đi miền Tây"), ("/bang-gia-thue-xe-carnival-di-tinh.html", "Bảng giá", "Bảng giá thuê xe đi tỉnh 2026")),
    "Đặt xe đi Bến Tre", "Gửi Ngày Đi, Nhận Giá Trong 5 Phút",
    offer=[("Thuê xe Carnival TP.HCM - Bến Tre 1 chiều", 2400000), ("Thuê xe Carnival TP.HCM - Bến Tre khứ hồi", 4800000)]))

# ------------------------------------------------ Tây Ninh
PAGES.append(page(
    "thue-xe-carnival-di-tay-ninh",
    "Thuê Xe Đi Tây Ninh, Núi Bà Đen Từ TPHCM | Có Tài Xế",
    "Thuê xe 7 chỗ đi Tây Ninh, núi Bà Đen, Mộc Bài từ TPHCM có tài xế: Mộc Bài 2.000.000đ, Xa Mát 3.000.000đ, đi trong ngày theo gói 2.500.000đ. 090.6868.764.",
    "Thuê Xe Carnival<br>Đi Tây Ninh", "Thuê Xe Carnival Đi Tây Ninh", "Xe đi Tây Ninh", "Có tài xế · TP.HCM ⇄ Tây Ninh",
    "Thuê xe 7 chỗ đi Tây Ninh, núi Bà Đen, Tòa Thánh Cao Đài, cửa khẩu Mộc Bài: Kia Carnival có tài xế, đón tận nhà, đi trong ngày hoặc một chiều. Mộc Bài 2.000.000đ, Xa Mát 3.000.000đ.",
    "ngoai-that-trang-truoc-01", "Kia Carnival màu trắng đưa đoàn đi Tây Ninh, núi Bà Đen từ TP.HCM",
    sections("Vì Sao Thuê Xe Carnival Đi Tây Ninh",
             [("🙏", "Hợp Đi Hành Hương", "Đưa gia đình, người lớn tuổi lên núi Bà Đen, tài xế chờ ở bãi đỗ khu cáp treo."),
              ("🌅", "Xuất Phát Sớm", "Đi 6h-6h30 để tới trước khi đông khách, về trước giờ tan tầm."),
              ("🛂", "Có Tuyến Cửa Khẩu", "Đi Mộc Bài, Xa Mát một chiều hoặc khứ hồi, giá niêm yết rõ."),
              ("🚐", "Đoàn Đông Đi Chung", "7-8 chỗ cho cả nhóm, dễ gửi xe hơn nhiều xe con.")],
             "Giá Thuê Xe Đi Tây Ninh",
             [("Một chiều", "TP.HCM ⇄ Mộc Bài", "2.000.000đ"), ("Một chiều", "TP.HCM ⇄ Xa Mát", "3.000.000đ"), ("Trong ngày", "Tây Ninh, núi Bà Đen (ví dụ)", "khoảng 3.700.000đ")],
             "* Ví dụ núi Bà Đen: khoảng 220km khứ hồi, gói ngày 2.500.000đ (10 giờ, 100km) cộng 120km vượt × 10.000đ = 3.700.000đ. Giá chốt theo lịch trình thực tế.",
             """      <h2>Đường đi và thời gian</h2>
      <p>Tây Ninh cách TP.HCM khoảng 99-110km, đi quốc lộ 22 qua Trảng Bàng, Tòa Thánh Cao Đài rồi tới núi Bà Đen, khoảng 2-2,5 giờ. Nên tránh các ngày rằm lớn và lễ hội đầu năm vì cáp treo và bãi đỗ rất đông.</p>
      <h2>Lịch trình trong ngày</h2>
      <p>Sáng tham quan Tòa Thánh Cao Đài (lưu ý giờ lễ), trưa ăn bánh tráng phơi sương, chiều đi cáp treo lên chùa Bà rồi về trước giờ tan tầm. Đọc <a href="/blog/kinh-nghiem-thue-xe-di-tay-ninh.html">kinh nghiệm thuê xe đi Tây Ninh trong ngày</a> và <a href="/blog/thue-xe-carnival-di-cua-khau-moc-bai.html">thuê xe đi Mộc Bài</a>.</p>
      <p>Muốn tự cầm lái? Xem <a href="/blog/thue-xe-tu-lai-di-tay-ninh-nui-ba-den.html">thuê xe tự lái đi Tây Ninh</a> với giá 1.800.000đ/ngày.</p>"""),
    "Câu Hỏi Về Thuê Xe Đi Tây Ninh",
    [("Thuê xe đi núi Bà Đen trong ngày giá bao nhiêu?", "Gói ngày 2.500.000đ (10 giờ/100km); đi khoảng 220km khứ hồi cộng phần vượt km, ví dụ khoảng 3.700.000đ."),
     ("Đi Mộc Bài giá bao nhiêu?", "Một chiều 2.000.000đ, khứ hồi trong ngày 4.000.000đ."),
     ("Từ TPHCM đến Tây Ninh bao xa?", "Khoảng 99-110km, 2-2,5 giờ."),
     ("Đặt xe thế nào?", "Gọi 090.6868.764 hoặc nhắn WhatsApp. " + PAY)],
    G(("/blog/kinh-nghiem-thue-xe-di-tay-ninh.html", "Cẩm nang", "Kinh nghiệm thuê xe đi Tây Ninh trong ngày"), ("/blog/thue-xe-carnival-di-cua-khau-moc-bai.html", "Tuyến", "Thuê xe đi cửa khẩu Mộc Bài"),
      ("/blog/thue-xe-tu-lai-di-tay-ninh-nui-ba-den.html", "Tự lái", "Tự lái đi Tây Ninh núi Bà Đen"), ("/bang-gia-thue-xe-carnival-di-tinh.html", "Bảng giá", "Bảng giá thuê xe đi tỉnh 2026")),
    "Đặt xe đi Tây Ninh", "Gửi Ngày Đi, Nhận Giá Trong 5 Phút",
    offer=[("Thuê xe Carnival TP.HCM - Mộc Bài 1 chiều", 2000000), ("Thuê xe Carnival TP.HCM - Xa Mát 1 chiều", 3000000)]))

# ------------------------------------------------ Củ Chi
PAGES.append(page(
    "thue-xe-carnival-di-cu-chi",
    "Thuê Xe Đi Địa Đạo Củ Chi Từ TPHCM | Carnival Có Tài Xế",
    "Thuê xe 7 chỗ đi địa đạo Củ Chi có tài xế: gói ngày 2.500.000đ, ví dụ khứ hồi 150km khoảng 3.000.000đ, đón tận khách sạn. Gọi 090.6868.764.",
    "Thuê Xe Carnival<br>Đi Địa Đạo Củ Chi", "Thuê Xe Carnival Đi Địa Đạo Củ Chi", "Xe đi Củ Chi", "Có tài xế · TP.HCM ⇄ Củ Chi",
    "Thuê xe 7 chỗ đi địa đạo Củ Chi trong ngày: Kia Carnival có tài xế đón tại khách sạn, đi Bến Dược hoặc Bến Đình, kết hợp city tour buổi chiều. Ví dụ chi phí khoảng 3.000.000đ cho cả đoàn 7 người.",
    "ngoai-that-trang-showroom-01", "Kia Carnival màu trắng đón khách đi địa đạo Củ Chi từ khách sạn ở TP.HCM",
    sections("Vì Sao Thuê Xe Riêng Đi Củ Chi",
             [("⏱️", "Không Chờ Ghép Khách", "Tour ghép đón nhiều khách sạn, bạn đi đúng giờ mình chọn."),
              ("🏨", "Đón Tại Khách Sạn", "Tài xế đón và trả đúng địa chỉ, hợp khách quốc tế và gia đình."),
              ("🍜", "Ăn Nghỉ Tùy Ý", "Dừng ăn trưa, cà phê, đổi lịch theo sức khỏe cả đoàn."),
              ("🌐", "Có Trang Ngoại Ngữ", "Khách Hàn, Trung, Anh có hướng dẫn riêng trên website.")],
             "Chi Phí Thuê Xe Đi Củ Chi",
             [("Gói ngày", "10 giờ / 100km", "2.500.000đ"), ("Ví dụ khứ hồi 150km", "Bến Dược cả ngày", "khoảng 3.000.000đ")],
             "* Vượt giờ 100.000đ/giờ, vượt km 10.000đ/km. Ví dụ: 2.500.000đ + 50km × 10.000đ = 3.000.000đ, chia 7 người chưa tới 430.000đ/người. Có thể dùng gói 5 giờ 2.000.000đ nếu quãng đường nằm trong định mức.",
             """      <h2>Bến Đình hay Bến Dược</h2>
      <ul>
        <li><strong>Bến Đình:</strong> khoảng 60km, gần hơn, thường đông tour quốc tế.</li>
        <li><strong>Bến Dược:</strong> khoảng 70km, rộng hơn, có đền tưởng niệm, thường vắng hơn.</li>
      </ul>
      <p>Đi mất khoảng 1,5-2 giờ theo QL22 rồi rẽ Tỉnh lộ 15. Lịch trình nửa ngày: 7h30 đón, 9h15 tới địa đạo, tham quan khoảng 2 giờ, 11h30 về, 13h ăn trưa trong thành phố. Cả ngày có thể kết hợp <a href="/blog/thue-xe-carnival-city-tour-sai-gon.html">city tour Sài Gòn</a>.</p>
      <p>Chi tiết xem <a href="/blog/thue-xe-di-dia-dao-cu-chi.html">thuê xe 7 chỗ đi địa đạo Củ Chi: lịch trình và chi phí</a>. Khách nước ngoài xem <a href="/en/cu-chi-tunnels.html">English</a>, <a href="/ko/cu-chi-tunnels.html">한국어</a>, <a href="/zh/cu-chi-tunnels.html">中文</a>.</p>"""),
    "Câu Hỏi Về Thuê Xe Đi Củ Chi",
    [("Thuê xe đi địa đạo Củ Chi giá bao nhiêu?", "Gói ngày 2.500.000đ (10 giờ/100km); ví dụ khứ hồi khoảng 150km là khoảng 3.000.000đ."),
     ("Đi Củ Chi mất bao lâu?", "Khoảng 60-70km, 1,5-2 giờ mỗi chiều."),
     ("Có đón ở khách sạn được không?", "Có, tài xế đón đúng địa chỉ bạn gửi."),
     ("Đặt xe thế nào?", "Gọi 090.6868.764 hoặc nhắn WhatsApp. " + PAY)],
    G(("/blog/thue-xe-di-dia-dao-cu-chi.html", "Cẩm nang", "Thuê xe 7 chỗ đi địa đạo Củ Chi"), ("/blog/thue-xe-carnival-city-tour-sai-gon.html", "Cẩm nang", "Thuê xe Carnival city tour Sài Gòn"),
      ("/thue-xe-theo-ngay.html", "Dịch vụ", "Thuê xe theo ngày"), ("/bang-gia.html", "Bảng giá", "Bảng giá thuê xe Carnival")),
    "Đặt xe đi Củ Chi", "Gửi Ngày Đi, Nhận Giá Trong 5 Phút"))

# ------------------------------------------------ Long Thành
PAGES.append(page(
    "thue-xe-carnival-di-san-bay-long-thanh",
    "Thuê Xe Đưa Đón Sân Bay Long Thành Từ TPHCM | 7 Chỗ",
    "Thuê xe 7 chỗ đưa đón sân bay Long Thành từ TPHCM: Carnival có tài xế, đón nửa đêm, nhiều vali, theo dõi chuyến bay. Báo giá theo điểm đón. 090.6868.764.",
    "Thuê Xe 7 Chỗ<br>Đi Sân Bay Long Thành", "Thuê Xe 7 Chỗ Đi Sân Bay Long Thành", "Xe đi sân bay Long Thành", "Có tài xế · TP.HCM ⇄ Long Thành",
    "Đưa đón sân bay Long Thành bằng Kia Carnival có tài xế: đón tận nhà ở TP.HCM, nhiều vali, đi chung cả gia đình, đi giờ khuya hoặc sáng sớm. Giá báo theo điểm đón và khung giờ.",
    "ngoai-that-trang-cop-sau-mo-01", "Cốp sau Kia Carnival mở rộng, đủ chỗ vali cho chuyến đưa đón sân bay Long Thành",
    sections("Vì Sao Đặt Xe Riêng Ra Long Thành",
             [("🌙", "Đi Giờ Khuya", "Nhiều chuyến quốc tế bay đêm, khó gọi xe dọc đường: xe riêng đón đúng giờ bạn hẹn."),
              ("🧳", "Nhiều Vali", "Đi nước ngoài thường nhiều hành lý: Carnival chứa được cả nhà và vali."),
              ("👨‍👩‍👧", "Cả Nhà Đi Chung", "Tiễn người thân một xe thay vì gọi 2-3 xe công nghệ."),
              ("🛫", "Gửi Số Chuyến Bay", "Báo số hiệu và tên sân bay để tài xế theo dõi giờ bay, miễn phí chờ delay tối đa 1 giờ với tuyến sân bay Tân Sơn Nhất.")],
             "Chi Phí Đi Sân Bay Long Thành",
             [("Tham khảo", "Đón sân bay Tân Sơn Nhất", "1.200.000đ"), ("Tham khảo", "Tiễn sân bay Tân Sơn Nhất", "1.000.000đ"), ("Long Thành", "Báo giá theo điểm đón, khung giờ", "Gọi để báo giá")],
             "* Long Thành xa hơn Tân Sơn Nhất (khoảng 40-50km từ trung tâm) nên giá cao hơn tương ứng và được báo theo điểm đón, khung giờ. Gửi số hiệu chuyến bay để nhận giá chính xác.",
             """      <h2>Quãng đường và thời gian</h2>
      <p>Từ trung tâm TP.HCM ra sân bay Long Thành khoảng 40-50km qua cao tốc TP.HCM – Long Thành – Dầu Giây, thường 50-70 phút giờ thấp điểm, lâu hơn nhiều vào giờ cao điểm. Khách khu Đông (Thủ Đức, Quận 2) đi nhanh hơn khu Tây. Chuyến quốc tế nên có mặt trước 3 giờ.</p>
      <h2>Lưu ý</h2>
      <ul>
        <li>Kiểm tra tên sân bay trên vé: kế hoạch khai thác Long Thành và Tân Sơn Nhất có thể thay đổi.</li>
        <li>Đặt trước ít nhất 1 ngày, chuyến khuya và sáng sớm cần giữ xe sớm.</li>
        <li>Đón sân bay Tân Sơn Nhất xem <a href="/dua-don-san-bay.html">trang đưa đón sân bay</a>.</li>
      </ul>
      <p>Chi tiết xem <a href="/blog/thue-xe-di-san-bay-long-thanh.html">thuê xe 7 chỗ đi sân bay Long Thành</a>.</p>"""),
    "Câu Hỏi Về Xe Đi Sân Bay Long Thành",
    [("Thuê xe ra sân bay Long Thành giá bao nhiêu?", "Giá báo theo điểm đón và khung giờ, cao hơn tuyến Tân Sơn Nhất. Gọi 090.6868.764 kèm số hiệu chuyến bay để nhận giá."),
     ("Từ TPHCM ra Long Thành mất bao lâu?", "Khoảng 40-50km, thường 50-70 phút giờ thấp điểm."),
     ("Có đón chuyến bay đêm không?", "Có, hãy đặt trước ít nhất 1 ngày."),
     ("Đặt xe thế nào?", "Gọi 090.6868.764 hoặc nhắn WhatsApp. " + PAY)],
    G(("/blog/thue-xe-di-san-bay-long-thanh.html", "Cẩm nang", "Thuê xe 7 chỗ đi sân bay Long Thành"), ("/dua-don-san-bay.html", "Dịch vụ", "Đưa đón sân bay Tân Sơn Nhất"),
      ("/blog/diem-don-xe-san-bay-tan-son-nhat.html", "Cẩm nang", "Điểm đón xe sân bay Tân Sơn Nhất"), ("/bang-gia.html", "Bảng giá", "Bảng giá thuê xe Carnival")),
    "Đặt xe ra sân bay", "Gửi Số Chuyến Bay, Nhận Giá Trong 5 Phút"))

# ------------------------------------------------ VIP
PAGES.append(page(
    "thue-xe-7-cho-vip-tphcm",
    "Thuê Xe 7 Chỗ VIP TPHCM | Ghế Thương Gia, Có Tài Xế",
    "Thuê xe 7 chỗ VIP TPHCM: Kia Carnival ghế thương gia da cam, cửa trượt, tài xế lịch sự. Đón sân bay 1,2Tr, 5 giờ 2Tr, ngày 2,5Tr. Gọi 090.6868.764.",
    "Thuê Xe 7 Chỗ VIP<br>Tại TP.HCM", "Thuê Xe 7 Chỗ VIP Tại TP.HCM", "Xe 7 chỗ VIP", "Có tài xế · Xe 7 chỗ cao cấp",
    "Cần xe 7 chỗ cao cấp đón đối tác, khách VIP, gia đình khách sộp? Kia Carnival ghế thương gia (captain seat) bọc da, cửa trượt, không gian rộng như phòng khách di động, tài xế mặc lịch sự, đúng giờ.",
    "noi-that-trang-ghe-hang2-02", "Ghế captain hàng 2 Kia Carnival ngả lưng, có bệ đỡ chân, xe 7 chỗ VIP tại TP.HCM",
    sections("Điều Làm Nên Xe 7 Chỗ VIP",
             [("💺", "Ghế Thương Gia", "Hàng 2 hai ghế captain bọc da, có tay vịn, bệ để chân và nút chỉnh điện."),
              ("🚪", "Cửa Trượt Rộng", "Lên xuống thoải mái trong trang phục lịch sự, không cúi người."),
              ("🧼", "Xe Sạch Mỗi Chuyến", "Xe được vệ sinh trước mỗi chuyến; có sẵn chai nước cho khách."),
              ("🤝", "Đúng Giờ, Lịch Sự", "Tài xế đón đúng điểm, theo dõi giờ bay, sẵn sàng cho đối tác, khách nước ngoài.")],
             "Giá Thuê Xe 7 Chỗ VIP",
             [("Sân bay", "Đón Tân Sơn Nhất", "1.200.000đ"), ("Sân bay", "Tiễn Tân Sơn Nhất", "1.000.000đ"), ("Theo giờ", "Block 5 giờ", "2.000.000đ"), ("Theo ngày", "10 giờ / 100km", "2.500.000đ")],
             "* Vượt giờ 100.000đ/giờ, vượt km 10.000đ/km. Giá gồm tài xế và nhiên liệu trong định mức.",
             """      <h2>Khi nào nên chọn xe 7 chỗ VIP</h2>
      <ul>
        <li><strong>Đón đối tác, khách nước ngoài:</strong> ấn tượng đầu tiên từ sân bay. Xem <a href="/blog/thue-xe-carnival-don-doi-tac-vip-san-bay.html">đón đối tác VIP tại sân bay</a>.</li>
        <li><strong>Sự kiện, tiệc, đám cưới:</strong> xem <a href="/blog/thue-xe-carnival-lam-xe-doan-dam-cuoi.html">xe đoàn đám cưới</a> và <a href="/blog/thue-xe-su-kien-doanh-nghiep.html">xe sự kiện doanh nghiệp</a>.</li>
        <li><strong>Công tác tỉnh, họp nhiều điểm:</strong> làm việc ngay trên xe, tài xế chờ.</li>
        <li><strong>Gia đình đi xa:</strong> ghế rộng, ít mệt, nhiều hành lý.</li>
      </ul>
      <h2>Carnival so với các xe 7 chỗ khác</h2>
      <p>Carnival là minivan cỡ lớn hơn các dòng phổ thông, hàng 2 ghế captain riêng và khoang hành lý rộng. Xem <a href="/blog/so-sanh-kia-carnival-va-limousine.html">so sánh Carnival và Limousine</a> và <a href="/doi-xe.html">đội xe thực tế</a>.</p>"""),
    "Câu Hỏi Về Thuê Xe 7 Chỗ VIP",
    [("Thuê xe 7 chỗ VIP ở TPHCM giá bao nhiêu?", "Đón sân bay 1.200.000đ, tiễn 1.000.000đ, 5 giờ 2.000.000đ, ngày 2.500.000đ (10 giờ/100km), có tài xế."),
     ("Xe có ghế thương gia không?", "Có, hàng 2 là ghế captain bọc da, có bệ để chân."),
     ("Đặt cho khách nước ngoài được không?", "Được, có hướng dẫn tiếng Anh, Hàn, Trung và nhận đặt qua WhatsApp."),
     ("Đặt xe thế nào?", "Gọi 090.6868.764 hoặc nhắn WhatsApp. " + PAY)],
    G(("/doi-xe.html", "Đội xe", "Đội xe Kia Carnival VIP"), ("/blog/thue-xe-carnival-don-doi-tac-vip-san-bay.html", "Cẩm nang", "Đón đối tác VIP tại sân bay"),
      ("/blog/xe-du-lich-7-cho-tphcm.html", "Cẩm nang", "Xe du lịch 7 chỗ tại TPHCM"), ("/bang-gia.html", "Bảng giá", "Bảng giá thuê xe Carnival")),
    "Đặt xe 7 chỗ VIP", "Báo Lịch Trình, Nhận Giá Trong 5 Phút",
    offer=[("Đón sân bay Tân Sơn Nhất", 1200000), ("Tiễn sân bay Tân Sơn Nhất", 1000000), ("Thuê theo giờ 5 giờ", 2000000), ("Thuê theo ngày 10 giờ", 2500000)]))

# ------------------------------------------------ Đại lý du lịch
PAGES.append(page(
    "cho-thue-xe-cho-cong-ty-du-lich-dai-ly",
    "Thuê Xe 7 Chỗ Cho Công Ty Du Lịch, Đại Lý, Hướng Dẫn Viên",
    "Xe Kia Carnival 7 chỗ có tài xế cho công ty du lịch, đại lý, hướng dẫn viên tại TPHCM: tour trong ngày, đón sân bay, giữ lịch xe. 090.6868.764.",
    "Cho Thuê Xe 7 Chỗ<br>Cho Công Ty Du Lịch, Đại Lý", "Cho Thuê Xe 7 Chỗ Cho Công Ty Du Lịch, Đại Lý", "Xe cho công ty du lịch", "Hợp tác · Công ty du lịch, đại lý, HDV",
    "Nhận xe 7 chỗ có tài xế cho công ty lữ hành, đại lý, hướng dẫn viên: đón sân bay khách lẻ, tour Củ Chi, Mekong, Vũng Tàu, Đà Lạt trong ngày, đoàn nhỏ 4-7 người. Giữ lịch xe theo tuần, báo giá riêng cho khối lượng chuyến.",
    "ngoai-that-trang-sau-01", "Kia Carnival màu trắng phía sau, xe 7 chỗ phục vụ khách của công ty du lịch tại TP.HCM",
    sections("Điều Công Ty Du Lịch Cần Ở Một Nhà Xe",
             [("📅", "Giữ Lịch Theo Tuần", "Báo lịch tour sớm để giữ xe, hạn chế hụt xe sát ngày."),
              ("🌏", "Quen Khách Nước Ngoài", "Có trang tiếng Anh, Hàn, Trung; nhận trao đổi qua WhatsApp, Telegram."),
              ("🧳", "Nhiều Hành Lý", "Khoang sau rộng cho vali, túi golf, xe đẩy trẻ em."),
              ("📞", "Một Đầu Mối Liên Hệ", "Gọi 090.6868.764 để điều xe, đổi lịch, báo delay chuyến bay.")],
             "Giá Tham Khảo Cho Tour Trong Ngày",
             [("Sân bay", "Đón Tân Sơn Nhất", "1.200.000đ"), ("Theo giờ", "Block 5 giờ", "2.000.000đ"), ("Theo ngày", "10 giờ / 100km", "2.500.000đ"), ("Đi tỉnh", "Vũng Tàu 1 chiều", "2.000.000đ")],
             "* Giá niêm yết cho khách lẻ. Công ty du lịch, đại lý có khối lượng chuyến đều đặn vui lòng liên hệ để trao đổi báo giá riêng.",
             """      <h2>Các tuyến tour thường chạy</h2>
      <ul>
        <li><a href="/thue-xe-carnival-di-cu-chi.html">Địa đạo Củ Chi</a> và <a href="/blog/thue-xe-carnival-city-tour-sai-gon.html">city tour Sài Gòn</a>.</li>
        <li><a href="/blog/thue-xe-di-my-tho.html">Mỹ Tho</a>, <a href="/thue-xe-carnival-di-ben-tre.html">Bến Tre</a>, <a href="/thue-xe-carnival-di-can-tho.html">Cần Thơ</a>, miền Tây.</li>
        <li><a href="/thue-xe-carnival-di-vung-tau.html">Vũng Tàu</a>, <a href="/thue-xe-carnival-di-mui-ne.html">Mũi Né</a>, <a href="/thue-xe-carnival-di-da-lat.html">Đà Lạt</a>.</li>
        <li>Khách Hàn, Trung: xem trang <a href="/ko/">한국어</a>, <a href="/zh/">中文</a>, <a href="/en/">English</a>.</li>
      </ul>
      <h2>Quy trình làm việc</h2>
      <p>Gửi lịch tour (ngày, giờ, điểm đón, số khách, số vali), chúng tôi xác nhận xe và tài xế; ngày chạy tài xế nhắn khách biển số và điểm gặp. Khi hợp tác thường xuyên, hai bên thống nhất cách đặt lịch và thanh toán. Chi tiết gói tháng xem <a href="/thue-xe-dai-han.html">thuê xe dài hạn</a>.</p>"""),
    "Câu Hỏi Dành Cho Công Ty Du Lịch, Đại Lý",
    [("Có báo giá riêng cho đại lý du lịch không?", "Giá niêm yết áp dụng cho khách lẻ. Công ty có khối lượng chuyến đều đặn vui lòng gọi 090.6868.764 để trao đổi."),
     ("Có phục vụ khách nước ngoài không?", "Có, website có hướng dẫn tiếng Anh, Hàn, Trung và nhận đặt qua WhatsApp."),
     ("Giữ xe trước bao lâu?", "Nên báo lịch tour sớm; mùa cao điểm và dịp Tết nên giữ xe trước vài tuần."),
     ("Thanh toán thế nào?", PAY + " Hợp tác thường xuyên có thể thỏa thuận riêng.")],
    G(("/thue-xe-dai-han.html", "Dịch vụ", "Thuê xe dài hạn, theo tháng"), ("/blog/xe-dua-don-chuyen-gia-nuoc-ngoai.html", "Cẩm nang", "Xe đưa đón chuyên gia nước ngoài"),
      ("/blog/thue-xe-carnival-di-cong-tac-tinh.html", "Cẩm nang", "Thuê xe Carnival đi công tác tỉnh"), ("/bang-gia-thue-xe-carnival-di-tinh.html", "Bảng giá", "Bảng giá thuê xe đi tỉnh 2026")),
    "Hợp tác chạy tour", "Gửi Lịch Tour, Nhận Xe Và Giá"))
