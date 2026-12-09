DATE = "2026-12-09"
BASE = "https://www.thuexekiacarnival.vn"

NEEDS = [
    ("/blog/kinh-nghiem-thue-xe-ve-que-tet.html", "🏡", "Về quê ăn Tết", "Lịch cao điểm, 3 cách thuê, giờ đi né kẹt"),
    ("/blog/thue-xe-tu-lai-di-mien-tay.html", "🔑", "Tự lái về miền Tây", "Cần Thơ, Bến Tre, về quê dịp Tết"),
    ("/blog/thue-xe-ve-que-tet-mien-trung.html", "🛣️", "Về quê miền Trung", "Phan Rang, Nha Trang, Buôn Ma Thuột"),
    ("/blog/thue-xe-don-viet-kieu-ve-tet.html", "✈️", "Đón Việt kiều về Tết", "Ga quốc tế, nhiều vali, đi thẳng về quê"),
    ("/blog/thue-xe-di-chuc-tet-tham-ho-hang.html", "🧧", "Đi chúc Tết", "Thăm họ hàng, đối tác mùng 1–5"),
    ("/blog/thue-xe-di-chua-dau-nam-tphcm.html", "🙏", "Đi chùa đầu năm", "Du xuân mùng 1–3 trong thành phố"),
    ("/blog/thue-xe-di-da-lat-dip-tet.html", "🌸", "Đà Lạt dịp Tết", "Ngày nên đi, giờ né kẹt đèo"),
    ("/blog/di-choi-tet-gan-sai-gon.html", "🎋", "Du xuân gần Sài Gòn", "7 điểm đi về trong ngày"),
]
cards = "\n".join(
    f'      <a href="{u}" class="card">\n        <div class="card-icon">{i}</div>\n        <h3>{t}</h3>\n        <p>{d}</p>\n      </a>'
    for u, i, t, d in NEEDS)

SECTIONS = f"""
<section class="section">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow">Giá Tết Đinh Mùi 2027</span>
        <h2 class="h2">Giá Thuê Xe Carnival Dịp Tết</h2>
      </div>
      <a href="/bang-gia.html" class="btn btn--outline">Giá Ngày Thường</a>
    </div>
    <div class="price-table">
      <div class="price-card price-card--feat">
        <span class="price-badge">Tự lái · Combo Tết</span>
        <div class="price-name">Tự Lái Combo 10 Ngày</div>
        <div class="price-value">3.000.000đ<span> /ngày</span></div>
        <ul class="price-list">
          <li>Combo 10 ngày: 30.000.000đ, trọn kỳ nghỉ Tết</li>
          <li><strong>Đặt cọc sớm từ hôm nay: giá tốt hơn</strong></li>
          <li>Thuê nhiều hơn 10 ngày: giá tốt hơn</li>
          <li>CCCD gắn chip + GPLX hạng B, đặt cọc hoặc thế chấp</li>
        </ul>
        <a href="https://zalo.me/0906868764" class="btn btn--ember btn--block" target="_blank" rel="noopener">Nhắn Zalo Giữ Xe Tết</a>
      </div>
      <div class="price-card">
        <span class="price-badge">Có tài xế</span>
        <div class="price-name">Xe Có Tài Xế Dịp Tết</div>
        <div class="price-value" style="font-size:1.6rem;">Báo giá theo hành trình</div>
        <ul class="price-list">
          <li>Về quê 1 chiều, 2 chiều hoặc trọn chuyến tài xế ở lại</li>
          <li>Đi chúc Tết, đi chùa, du xuân theo giờ hoặc theo ngày</li>
          <li>Đón tiễn sân bay, đón người thân Việt kiều</li>
          <li>Gửi ngày, điểm đón – điểm đến, số người: báo giá trong 5 phút</li>
        </ul>
        <a href="tel:0906868764" class="btn btn--ghost btn--block">Gọi 090.6868.764</a>
      </div>
      <div class="price-card">
        <span class="price-badge">Ngoài dịp Tết</span>
        <div class="price-name">Giá Ngày Thường</div>
        <div class="price-value">1.800.000đ<span> /ngày tự lái</span></div>
        <ul class="price-list">
          <li>Tự lái: 300km/ngày, cộng dồn theo số ngày</li>
          <li>Có tài xế theo ngày: 2.500.000đ, 10 giờ/100km</li>
          <li>Có tài xế theo giờ: 2.000.000đ cho block 5 giờ</li>
          <li>Giá Tết chốt bằng tin nhắn hoặc hợp đồng khi đặt cọc</li>
        </ul>
        <a href="/bang-gia.html" class="btn btn--ghost btn--block">Xem Bảng Giá</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="container">
    <div class="prose" style="max-width:820px;">
      <h2>Lịch cao điểm Tết Đinh Mùi 2027</h2>
      <div class="table-scroll"><table class="rate-table">
<thead><tr><th>Ngày âm lịch</th><th>Dương lịch</th><th>Nhu cầu xe</th></tr></thead>
<tbody>
<tr><td>23 tháng Chạp</td><td>Thứ Bảy 30/1/2027</td><td>Bắt đầu về quê sớm</td></tr>
<tr><td>25 – 28 tháng Chạp</td><td>1/2 – 4/2/2027</td><td>Cao điểm rời TP.HCM, kín xe sớm nhất</td></tr>
<tr><td>29 tháng Chạp</td><td>Thứ Sáu 5/2/2027</td><td>Đón người thân, mua sắm cuối năm</td></tr>
<tr><td>Mùng 1 – mùng 3</td><td>6/2 – 8/2/2027</td><td>Chúc Tết, đi chùa, du xuân</td></tr>
<tr><td>Mùng 4 – mùng 6</td><td>9/2 – 11/2/2027</td><td>Cao điểm quay lại TP.HCM, đi Đà Lạt, biển</td></tr>
<tr><td>Rằm tháng Giêng</td><td>Thứ Bảy 20/2/2027</td><td>Lễ chùa, hội xuân núi Bà Đen</td></tr>
</tbody>
      </table></div>
      <p>Combo tự lái 10 ngày phủ trọn kỳ nghỉ, ví dụ nhận xe 26 Tết (2/2) và trả xe mùng 6 (11/2). Ngày nhận – trả cụ thể thỏa thuận khi đặt cọc.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow">Thuê xe cho mọi việc ngày Tết</span>
        <h2 class="h2">Bạn Cần Xe Tết Để Làm Gì?</h2>
      </div>
    </div>
    <div class="grid grid--4">
{cards}
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="container">
    <div class="prose" style="max-width:820px;">
      <h2>Giữ xe Tết trong 4 bước</h2>
      <ol>
        <li><strong>Gửi lịch:</strong> ngày nhận – trả xe (tự lái) hoặc ngày giờ đón, điểm đến, số người, số vali (có tài xế) qua Zalo hoặc hotline <a href="tel:0906868764">090.6868.764</a>.</li>
        <li><strong>Nhận báo giá:</strong> tự lái theo combo Tết; có tài xế báo theo hành trình. Đặt càng sớm giá càng tốt.</li>
        <li><strong>Đặt cọc giữ xe:</strong> nhận tin nhắn xác nhận hoặc hợp đồng ghi đủ các điểm bên dưới.</li>
        <li><strong>Nhận xe / đón khách:</strong> tự lái kiểm tra xe cùng nhân viên, chụp ảnh bốn góc và đồng hồ nhiên liệu; có tài xế thì tài xế liên hệ trước giờ đón.</li>
      </ol>
      <h2>Xác nhận đặt xe Tết cần ghi rõ</h2>
      <ul>
        <li>Ngày giờ nhận – trả xe hoặc đón – trả khách, địa chỉ cụ thể.</li>
        <li>Giá đã chốt, số tiền cọc, phần còn lại thanh toán khi nào.</li>
        <li>Định mức km (tự lái) hoặc lộ trình, số giờ (có tài xế) và cách tính phần vượt.</li>
        <li>Chi phí lưu trú, ăn uống của tài xế nếu đi nhiều ngày.</li>
        <li>Chính sách khi đổi ngày hoặc hủy chuyến.</li>
      </ul>
      <p>Lần đầu thuê tự lái? Đọc <a href="/blog/lan-dau-thue-xe-tu-lai.html">quy trình 6 bước</a> và <a href="/blog/kinh-nghiem-thue-xe-tu-lai-tranh-mat-coc.html">5 lưu ý tránh mất cọc</a>. Phân vân giữa hai cách thuê, xem <a href="/blog/thue-xe-tu-lai-hay-co-tai-xe.html">nên thuê tự lái hay có tài xế</a>.</p>
    </div>
  </div>
</section>
"""

FAQS = [
    ("Giá thuê xe tự lái dịp Tết 2027 bao nhiêu?", "Gói tự lái Kia Carnival dịp Tết Nguyên Đán là 3.000.000đ/ngày theo combo 10 ngày (30.000.000đ). Đặt cọc sớm hoặc thuê nhiều ngày hơn sẽ được giá tốt hơn."),
    ("Thuê xe có tài xế dịp Tết giá bao nhiêu?", "Xe có tài xế dịp Tết được báo giá theo hành trình (ngày đi, điểm đến, đi một chiều hay trọn chuyến). Gửi lịch qua Zalo hoặc gọi 090.6868.764 để nhận giá trong 5 phút."),
    ("Có thuê tự lái dịp Tết ít hơn 10 ngày được không?", "Dịp Tết xe tự lái cho thuê theo combo 10 ngày. Thuê nhiều hơn 10 ngày được giá tốt hơn; ngày nhận – trả cụ thể thỏa thuận khi đặt cọc."),
    ("Nên đặt xe Tết từ khi nào?", "Nên đặt ngay từ tháng 12: xe 7 chỗ dịp Tết kín lịch sớm, và đặt cọc sớm được giá tốt hơn. Cao điểm là 25–28 tháng Chạp (1/2 – 4/2/2027) và mùng 4–6 Tết (9/2 – 11/2/2027)."),
    ("Mùng 1 Tết 2027 là ngày nào?", "Mùng 1 Tết Đinh Mùi 2027 là thứ Bảy, ngày 6/2/2027."),
]

PAGES = [{
    "slug": "thue-xe-tet-2027",
    "seo_title": "Thuê Xe Tết 2027 | Carnival Tự Lái 3tr/Ngày, Có Tài Xế",
    "desc": "Thuê xe Kia Carnival 7 chỗ Tết 2027: tự lái 3.000.000đ/ngày combo 10 ngày, cọc sớm giá tốt hơn; có tài xế báo giá theo hành trình. Gọi 090.6868.764.",
    "h1": "Thuê Xe Tết 2027<br>Kia Carnival 7 Chỗ", "h1_plain": "Thuê Xe Tết 2027 Kia Carnival 7 Chỗ",
    "crumb": "Thuê xe Tết 2027", "eyebrow": "Tết Đinh Mùi 2027",
    "lede": "Về quê, đón người thân, đi chúc Tết hay du xuân: giữ xe Kia Carnival ngay từ bây giờ. Tự lái 3.000.000đ/ngày combo 10 ngày — đặt cọc sớm hôm nay được giá tốt hơn. Xe có tài xế báo giá theo hành trình.",
    "image": "ngoai-that-goc-34-05", "alt": "Kia Carnival 7 chỗ cho thuê dịp Tết Đinh Mùi 2027 tại TP.HCM",
    "sections": SECTIONS,
    "faq_title": "Câu Hỏi Về Thuê Xe Tết 2027",
    "faqs": FAQS,
    "extra_ld": [{
        "@context": "https://schema.org", "@type": "Service",
        "name": "Thuê xe Kia Carnival dịp Tết 2027", "serviceType": "Cho thuê xe 7 chỗ dịp Tết",
        "url": f"{BASE}/thue-xe-tet-2027.html",
        "provider": {"@type": "AutoRental", "@id": f"{BASE}/#business", "name": "Thuê Xe Kia Carnival VIP", "telephone": "+84906868764"},
        "areaServed": "TP. Hồ Chí Minh",
        "offers": {"@type": "Offer", "name": "Thuê xe Kia Carnival tự lái combo Tết 10 ngày",
                   "price": "30000000", "priceCurrency": "VND",
                   "description": "3.000.000đ/ngày, combo 10 ngày dịp Tết Nguyên Đán 2027"},
    }],
    "guides": [
        ("/blog/kinh-nghiem-thue-xe-ve-que-tet.html", "Cẩm nang", "Kinh nghiệm thuê xe về quê ăn Tết 2027"),
        ("/blog/thue-xe-tu-lai-tet-2027.html", "Tự lái", "Thuê xe tự lái Tết 2027: đặt sớm khi nào"),
        ("/blog/thue-xe-di-lang-hoa-sa-dec.html", "Du xuân", "Thuê xe đi làng hoa Sa Đéc dịp Tết"),
        ("/blog/thue-xe-dua-don-tiec-tat-nien-cong-ty.html", "Doanh nghiệp", "Thuê xe đưa đón tiệc tất niên"),
    ],
    "cta_eyebrow": "Cọc sớm – giá tốt hơn", "cta_title": "Giữ Xe Tết 2027 Ngay Hôm Nay",
}]
