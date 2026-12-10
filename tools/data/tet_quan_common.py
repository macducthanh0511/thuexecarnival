"""Phần dùng chung cho trang 'Thuê xe Carnival tự lái Tết theo quận' (giá Tết 2027 do chủ xe chốt).

Giá Tết: tự lái 3.000.000đ/ngày, combo 10 ngày; cọc sớm / thuê nhiều ngày giá tốt hơn.
Có tài xế dịp Tết: báo giá theo hành trình. Ngày thường: 1.800.000đ/ngày, 300km.
"""
import zlib

TET_CARDS = [
    ("/thue-xe-tet-2027.html", "🧧", "Giá Tết 2027", "3.000.000đ/ngày<br>combo 10 ngày"),
    ("/thue-xe-tu-lai.html", "🔑", "Ngày Thường", "1.800.000đ/ngày<br>300km cộng dồn"),
    ("/blog/dieu-kien-giay-to-thue-xe-tu-lai.html", "🪪", "Giấy Tờ", "CCCD gắn chip<br>+ GPLX hạng B"),
    ("/blog/kinh-nghiem-thue-xe-tu-lai-tranh-mat-coc.html", "💳", "Đặt Cọc", "15.000.000đ hoặc<br>thế chấp xe máy/sổ đỏ"),
]

TET_OFFER = {"@type": "Offer", "price": "3000000", "priceCurrency": "VND",
             "description": "Thuê xe Kia Carnival tự lái dịp Tết Nguyên Đán 2027: 3.000.000đ/ngày, combo 10 ngày"}

_PRICE = [
    """      <h2>Giá thuê Carnival tự lái Tết 2027 khu vực {area}</h2>
      <p>Dịp Tết Nguyên Đán Đinh Mùi 2027, gói tự lái giao xe tại {area} là <strong>3.000.000đ/ngày, combo 10 ngày (30.000.000đ)</strong>. Giá còn tốt hơn nếu bạn đặt cọc giữ xe sớm ngay từ hôm nay, hoặc thuê dài hơn 10 ngày. Ngoài đợt cao điểm, giá thường vẫn là 1.800.000đ/ngày với định mức 300km/ngày cộng dồn.</p>
      <ul>
        <li><strong>Ví dụ combo 10 ngày:</strong> nhận xe 23 tháng Chạp (thứ Bảy 30/1/2027), trả xe mùng 3 Tết (thứ Hai 8/2/2027) — đủ cho đưa ông Táo, sắm Tết, về quê và đi chúc Tết.</li>
        <li><strong>Đã gồm:</strong> xe Kia Carnival 7–8 chỗ được vệ sinh, kiểm tra kỹ thuật trước khi giao; hợp đồng ghi rõ ngày giờ nhận – trả.</li>
        <li><strong>Khách tự chi:</strong> nhiên liệu, phí cầu đường, phí gửi xe trong suốt thời gian thuê.</li>
        <li><strong>Cần người lái?</strong> Gói có tài xế dịp Tết báo giá theo hành trình cụ thể, gọi <a href="tel:0906868764">090.6868.764</a> để nhận báo giá.</li>
      </ul>
      <p>Xem toàn bộ lịch âm, khung giờ nên đi và các gói khác tại trang <a href="/thue-xe-tet-2027.html">thuê xe Tết 2027</a>.</p>
""",
    """      <h2>Bảng giá tự lái Tết cho khách {area}</h2>
      <p>Mùa Tết 2027, xe Carnival tự lái giao tận nơi ở {area} áp dụng <strong>combo 10 ngày, 3.000.000đ/ngày (tổng 30.000.000đ)</strong>. Hai cách để có giá tốt hơn: cọc sớm từ bây giờ khi lịch xe còn trống, hoặc thuê nhiều ngày hơn combo. Trước và sau đợt Tết, xe về lại giá thường 1.800.000đ/ngày, 300km/ngày cộng dồn.</p>
      <ul>
        <li><strong>Lịch tham khảo:</strong> nhận xe thứ Bảy 30/1/2027 (23 tháng Chạp), trả xe thứ Hai 8/2/2027 (mùng 3 Tết); muốn đi chơi đến mùng 6 thì báo thêm ngày ngay khi cọc.</li>
        <li><strong>Chi phí ngoài giá thuê:</strong> xăng dầu, phí đường bộ cao tốc, gửi xe — khách tự chi theo thực tế.</li>
        <li><strong>Có tài xế:</strong> báo giá riêng theo lộ trình vì mỗi chuyến Tết khác nhau về số ngày và điểm đến.</li>
      </ul>
      <p>Chi tiết các gói Tết và lịch âm dương xem tại <a href="/thue-xe-tet-2027.html">giá thuê xe Tết 2027</a>.</p>
""",
    """      <h2>Thuê xe tự lái Tết ở {area}: giá và cách giữ xe</h2>
      <p>Giá Tết 2027 cho xe Kia Carnival tự lái nhận tại {area}: <strong>3.000.000đ/ngày, đi theo combo 10 ngày (30.000.000đ)</strong>. Cọc càng sớm, giá càng tốt; thuê trên 10 ngày cũng được giảm thêm. Giá thường ngoài Tết: 1.800.000đ/ngày, định mức 300km/ngày cộng dồn theo số ngày thuê.</p>
      <ul>
        <li><strong>Giữ xe thế nào:</strong> chốt ngày nhận – trả, đặt cọc giữ lịch, ký hợp đồng ghi rõ giá Tết. Xe 7 chỗ tự lái thường kín lịch các ngày 25 tháng Chạp đến mùng 4.</li>
        <li><strong>Mốc gợi ý:</strong> nhận xe 23 tháng Chạp (30/1/2027), trả xe mùng 3 (8/2/2027).</li>
        <li><strong>Không gồm:</strong> nhiên liệu, phí cầu đường và gửi xe.</li>
        <li><strong>Có tài xế dịp Tết:</strong> liên hệ để báo giá theo hành trình.</li>
      </ul>
      <p>Bảng giá đầy đủ các gói Tết: <a href="/thue-xe-tet-2027.html">thuê xe Tết 2027</a>.</p>
""",
]


def price_block(area, slug):
    return _PRICE[zlib.crc32(slug.encode()) % len(_PRICE)].format(area=area)


def tet_faqs(area):
    return [
        (f"Thuê xe Carnival tự lái Tết ở {area} giá bao nhiêu?",
         f"Dịp Tết Nguyên Đán 2027, xe Kia Carnival tự lái giao tại {area} giá 3.000.000đ/ngày theo combo 10 ngày (30.000.000đ). "
         "Đặt cọc sớm hoặc thuê nhiều ngày hơn sẽ được giá tốt hơn. Ngày thường giá 1.800.000đ/ngày, 300km/ngày cộng dồn."),
        ("Thuê xe có tài xế dịp Tết giá thế nào?",
         "Gói có tài xế dịp Tết báo giá theo hành trình (số ngày, điểm đến, giờ đi). Gọi hoặc nhắn Zalo 090.6868.764 để nhận báo giá."),
        ("Cần giấy tờ gì để thuê xe tự lái?",
         "CCCD gắn chip và GPLX hạng B trở lên bản gốc, còn hiệu lực, đúng tên người thuê; kèm đặt cọc 15.000.000đ hoặc thế chấp xe máy chính chủ/sổ đỏ."),
    ]


G_TET = [
    ("thue-xe-tu-lai-tet-2027", "Thuê xe tự lái Tết 2027: đặt sớm khi nào"),
    ("kinh-nghiem-thue-xe-ve-que-tet", "Kinh nghiệm thuê xe về quê ăn Tết"),
    ("lan-dau-thue-xe-tu-lai", "Lần đầu thuê xe tự lái 7 chỗ: quy trình 6 bước"),
]
