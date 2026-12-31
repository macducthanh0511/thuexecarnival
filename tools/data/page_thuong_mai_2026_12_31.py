"""Landing thương mại 31/12/2026: Rạch Giá / Bạc Liêu / Cà Mau."""
DATE = "2026-12-31"
import importlib.util, os
_p = os.path.join(os.path.dirname(__file__), "page_thuong_mai_2026_12_30.py")
_s = importlib.util.spec_from_file_location("ptm", _p); m = importlib.util.module_from_spec(_s); _s.loader.exec_module(m)
page, sections, G, PAY = m.page, m.sections, m.G, m.PAY

PAGES = [page(
    "thue-xe-carnival-di-ca-mau-rach-gia-bac-lieu",
    "Thuê Xe Đi Cà Mau, Rạch Giá, Bạc Liêu | Carnival Tài Xế 5Tr",
    "Thuê xe Kia Carnival 7-8 chỗ đi Rạch Giá, Bạc Liêu, Cà Mau từ TPHCM có tài xế: 1 chiều 5.000.000đ, khứ hồi 10.000.000đ. Gọi 090.6868.764.",
    "Thuê Xe Carnival<br>Đi Cà Mau, Rạch Giá, Bạc Liêu", "Thuê Xe Carnival Đi Cà Mau, Rạch Giá, Bạc Liêu", "Xe đi Cà Mau – Rạch Giá",
    "Có tài xế · TP.HCM ⇄ Miền Tây cực Nam",
    "Thuê xe Kia Carnival đi Rạch Giá, Bạc Liêu, Cà Mau từ TP.HCM: 250-350km đường dài, ghế thương gia, tài xế quen đường miền Tây, giá 1 chiều 5.000.000đ, khứ hồi 10.000.000đ.",
    "ngoai-that-trang-truoc-01", "Kia Carnival màu trắng cho chuyến đi đường dài từ TP.HCM xuống Rạch Giá, Bạc Liêu, Cà Mau",
    sections("Vì Sao Thuê Xe Carnival Đi Cà Mau, Rạch Giá",
             [("🛣️", "Tài Xế Quen Đường", "Tuyến cao tốc Trung Lương – Cần Thơ rồi quốc lộ 1A hoặc 80, tài xế chia chặng nghỉ hợp lý."),
              ("💺", "Ghế Thương Gia", "Ghế captain hàng 2 có tay vịn, bệ để chân, đỡ mệt trên chặng 5-7 giờ."),
              ("🧳", "Đủ Chỗ Hành Lý", "Khoang sau rộng cho vali, đặc sản và quà mang về."),
              ("🏠", "Đón Trả Tận Nơi", "Đón tận nhà ở TP.HCM, trả đến tận nhà hoặc khách sạn ở điểm đến.")],
             "Giá Thuê Xe Đi Cà Mau, Rạch Giá, Bạc Liêu",
             [("1 chiều · Rạch Giá", "TP.HCM ⇄ Rạch Giá (~250km)", "5.000.000đ"), ("1 chiều · Bạc Liêu / Cà Mau", "TP.HCM ⇄ Bạc Liêu, Cà Mau (~300-350km)", "5.000.000đ"),
              ("Khứ hồi", "Gấp đôi giá 1 chiều", "10.000.000đ")],
             "* Giá có tài xế, xe Kia Carnival 7-8 chỗ. Khứ hồi bằng 2 lần giá 1 chiều. Chuyến nhiều ngày (ở lại, đi Hòn Đất, Mũi Cà Mau) được báo giá theo lịch trình.",
             """      <h2>Đường đi và thời gian</h2>
      <p>Rạch Giá cách TP.HCM khoảng 250km, Bạc Liêu và Cà Mau khoảng 300-350km, thường mất 5-7 giờ tùy giao thông và điểm nghỉ. Nên xuất phát sớm, nghỉ chân ở <a href="/thue-xe-carnival-di-can-tho.html">Cần Thơ</a> để ăn trưa. Xem thêm <a href="/thue-xe-7-cho-di-mien-tay.html">thuê xe 7 chỗ đi miền Tây</a>.</p>
      <h2>Một chiều hay khứ hồi</h2>
      <ul>
        <li><strong>1 chiều 5.000.000đ:</strong> phù hợp khách về quê, hoặc tự về bằng phương tiện khác.</li>
        <li><strong>Khứ hồi 10.000.000đ:</strong> xe đưa đi và đón về theo ngày hẹn; chia 7 người khoảng 1.430.000đ/người cho cả hai chiều.</li>
      </ul>
      <p>Đọc <a href="/blog/kinh-nghiem-thue-xe-di-rach-gia.html">kinh nghiệm đi Rạch Giá</a> và <a href="/blog/kinh-nghiem-thue-xe-di-bac-lieu-ca-mau.html">kinh nghiệm đi Bạc Liêu, Cà Mau</a>.</p>"""),
    "Câu Hỏi Về Thuê Xe Đi Cà Mau, Rạch Giá",
    [("Thuê xe đi Cà Mau từ TPHCM giá bao nhiêu?", "Giá 1 chiều 5.000.000đ, khứ hồi 10.000.000đ, có tài xế, xe Kia Carnival 7-8 chỗ. Rạch Giá và Bạc Liêu cùng mức giá."),
     ("Đi Cà Mau mất bao lâu?", "Khoảng 350km, thường 6-7 giờ tùy giao thông và điểm nghỉ."),
     ("Có đi nhiều điểm trong chuyến được không?", "Được, gửi số ngày và điểm đến để nhận giá trọn gói."),
     ("Đặt xe thế nào?", "Gọi 090.6868.764 hoặc nhắn WhatsApp, gửi ngày đi, điểm đón và số người. " + PAY)],
    G(("/blog/kinh-nghiem-thue-xe-di-rach-gia.html", "Cẩm nang", "Kinh nghiệm thuê xe đi Rạch Giá"),
      ("/blog/kinh-nghiem-thue-xe-di-bac-lieu-ca-mau.html", "Cẩm nang", "Kinh nghiệm đi Bạc Liêu, Cà Mau"),
      ("/thue-xe-carnival-di-can-tho.html", "Tuyến", "Thuê xe Carnival đi Cần Thơ"),
      ("/bang-gia-thue-xe-carnival-di-tinh.html", "Bảng giá", "Bảng giá thuê xe đi tỉnh 2026")),
    "Đặt xe đi Cà Mau, Rạch Giá", "Gửi Lịch Trình, Nhận Giá Trong 5 Phút",
    offer=[("Thuê xe Carnival TP.HCM - Cà Mau/Rạch Giá/Bạc Liêu 1 chiều", 5000000), ("Thuê xe Carnival TP.HCM - Cà Mau/Rạch Giá/Bạc Liêu khứ hồi", 10000000)])]
