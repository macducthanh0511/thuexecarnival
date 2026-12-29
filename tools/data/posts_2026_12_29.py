"""Bài mới 29/12/2026 theo nghiên cứu từ khóa: golf, Đồng Nai, 7 vs 8 chỗ, chụp ảnh cưới/quay phim, hợp đồng tự lái, so sánh Grab/taxi."""

C = dict(date="2026-12-29", read=5)
PAY = "Đặt cọc 30%, phần còn lại thanh toán sau chuyến."

POSTS = [
    dict(C, category="Hướng dẫn", intent="Mua ngay",
         slug="thue-xe-di-san-golf-tphcm", image="ngoai-that-trang-cop-sau-mo-01",
         seo_title="Thuê Xe 7 Chỗ Đi Sân Golf TPHCM Có Tài Xế, Chở Túi Gậy",
         title="Thuê Xe Đi Sân Golf TPHCM: Carnival Chở Túi Gậy, Tài Xế Chờ Đến Cuối Vòng",
         crumb="Thuê xe đi sân golf", keyword="thuê xe đi sân golf TPHCM",
         desc="Thuê xe 7 chỗ đi sân golf TPHCM, Bình Dương, Long Thành: Carnival chở túi gậy, tài xế chờ cả vòng, gói 5 giờ 2.000.000đ, gói ngày 2.500.000đ.",
         og_desc="Xe 7 chỗ có tài xế đưa đón nhóm golfer, chở túi gậy và hành lý.",
         card_desc="Chở túi gậy, tài xế chờ cả vòng, chọn gói giờ hay ngày cho nhóm golf.",
         alt="Cốp sau Kia Carnival mở rộng, chỗ để túi gậy golf cho nhóm đi sân golf",
         body="""
<p>Đi golf theo nhóm 3-4 người thường gặp ba việc phiền: túi gậy cồng kềnh, sân nằm xa trung tâm và phải gọi xe về sau khi đánh xong. <strong>Thuê xe đi sân golf</strong> có tài xế chờ sẵn giúp bạn đi và về trọn vẹn, không lo gửi xe hay uống bia rồi cầm lái.</p>
<h2>Carnival chở được mấy túi gậy?</h2>
<p>Kia Carnival có khoang sau rất rộng. Khi nhóm 3-4 người, gập hàng ghế 3 sẽ có chỗ cho 4 túi gậy cùng giày và túi đồ cá nhân. Nhóm đông hơn thì dùng một phần hàng 3 và để túi nằm ngang; hãy báo số túi và số người khi đặt để được tư vấn cấu hình phù hợp. Xem thêm <a href="/blog/kia-carnival-cho-duoc-bao-nhieu-hanh-ly.html">Carnival chở được bao nhiêu hành lý</a>.</p>
<h2>Các sân golf quanh TPHCM thường đi</h2>
<ul>
<li><strong>Trong nội thành và Thủ Đức:</strong> sân golf Tân Sơn Nhất, Thủ Đức, Vietnam Golf &amp; Country Club.</li>
<li><strong>Bình Dương:</strong> Song Be, Twin Doves; xem thêm <a href="/blog/thue-xe-7-cho-di-binh-duong.html">thuê xe 7 chỗ đi Bình Dương</a>.</li>
<li><strong>Đồng Nai:</strong> sân golf Long Thành, tiện nếu bạn kết hợp <a href="/blog/thue-xe-di-san-bay-long-thanh.html">đi sân bay Long Thành</a>.</li>
</ul>
<h2>Chọn gói theo giờ hay theo ngày</h2>
<ul>
<li><strong>Gói 5 giờ 2.000.000đ:</strong> hợp sân gần, đánh 9 hố hoặc tập sân tập.</li>
<li><strong>Gói ngày 2.500.000đ (10 giờ, 100km):</strong> hợp một vòng 18 hố, ăn trưa tại câu lạc bộ rồi về, cộng thời gian di chuyển hai chiều. Vượt giờ 100.000đ/giờ, vượt km 10.000đ/km.</li>
<li>Nhóm 4 người chia ra chỉ khoảng 625.000đ/người cho gói ngày.</li>
</ul>
<p>Giá chưa gồm phí sân golf, caddie, cầu đường và gửi xe theo thực tế. __PAY__</p>
<h2>Mẹo đặt xe đi golf</h2>
<ul>
<li>Gửi giờ tee-off, tên sân và địa chỉ đón từng người.</li>
<li>Đến sớm 30-45 phút trước giờ tee-off để lấy túi và khởi động.</li>
<li>Báo trước nếu có khách nước ngoài, xem trang <a href="/ko/">tiếng Hàn</a> hoặc <a href="/en/">tiếng Anh</a>.</li>
</ul>
""".replace("__PAY__", PAY),
         faqs=[("Thuê xe đi sân golf bao nhiêu tiền?", "Gói 5 giờ 2.000.000đ, gói ngày 2.500.000đ (10 giờ, 100km), có tài xế. Phí sân golf và cầu đường tính theo thực tế."),
               ("Tài xế có chờ đến khi đánh xong không?", "Có. Thời gian chờ nằm trong gói giờ hoặc gói ngày bạn chọn."),
               ("Xe chở được mấy túi gậy?", "Thường 4 túi khi gập hàng ghế 3. Hãy báo số túi và số người khi đặt.")],
         related=["kia-carnival-cho-duoc-bao-nhieu-hanh-ly", "thue-xe-7-cho-di-binh-duong", "thue-xe-di-san-bay-long-thanh"],
         services=["/thue-xe-theo-gio.html", "/thue-xe-theo-ngay.html", "/bang-gia.html"]),

    dict(C, category="Kinh nghiệm du lịch", intent="Mua ngay",
         slug="thue-xe-di-dong-nai-bien-hoa-long-khanh", image="ngoai-that-trang-goc-34-01",
         seo_title="Thuê Xe Đi Đồng Nai, Biên Hòa, Long Khánh Có Tài Xế",
         title="Thuê Xe 7 Chỗ Đi Đồng Nai: Biên Hòa, Long Khánh, Trị An, Núi Chứa Chan",
         crumb="Thuê xe đi Đồng Nai", keyword="thuê xe đi Đồng Nai",
         desc="Thuê xe 7 chỗ đi Đồng Nai từ TPHCM có tài xế: Biên Hòa, Long Khánh, hồ Trị An, núi Chứa Chan, lịch trình trong ngày và cách tính giá.",
         og_desc="Lịch trình đi Đồng Nai trong ngày bằng xe 7 chỗ có tài xế từ TPHCM.",
         card_desc="Biên Hòa, Long Khánh, Trị An: khoảng cách, lịch trình và cách báo giá.",
         alt="Kia Carnival màu trắng sẵn sàng cho chuyến đi Đồng Nai từ TP.HCM",
         body="""
<p>Đồng Nai giáp TPHCM, đi trong ngày rất tiện cho công tác, thăm thân hay du lịch ngắn. <strong>Thuê xe đi Đồng Nai</strong> có tài xế giúp bạn đi nhiều điểm mà không phải lo đường lạ hay chỗ đậu xe.</p>
<h2>Khoảng cách tham khảo từ trung tâm TPHCM</h2>
<ul>
<li><strong>Biên Hòa:</strong> khoảng 30km, đi theo xa lộ Hà Nội hoặc cao tốc, thường 45-75 phút tùy giờ.</li>
<li><strong>Hồ Trị An:</strong> khoảng 60-70km.</li>
<li><strong>Long Khánh, Xuân Lộc:</strong> khoảng 80km theo quốc lộ 1 hoặc cao tốc Long Thành - Dầu Giây.</li>
</ul>
<p>Thời gian thực tế phụ thuộc giờ cao điểm; nên đi sớm để tránh kẹt xe ở cửa ngõ TPHCM.</p>
<h2>Gợi ý lịch trình trong ngày</h2>
<ul>
<li><strong>Biên Hòa:</strong> Văn miếu Trấn Biên, khu du lịch Bửu Long, ăn trưa đặc sản rồi về.</li>
<li><strong>Trị An:</strong> hồ Trị An, nghỉ dưỡng nhẹ, ăn cá hồ.</li>
<li><strong>Long Khánh - Xuân Lộc:</strong> vườn trái cây theo mùa, núi Chứa Chan (Gia Ray) cho người thích đi bộ nhẹ.</li>
<li>Kết hợp đi xa hơn: <a href="/blog/thue-xe-di-nam-cat-tien.html">Nam Cát Tiên</a> hoặc <a href="/blog/thue-xe-di-san-bay-long-thanh.html">sân bay Long Thành</a>.</li>
</ul>
<h2>Cách tính giá</h2>
<p>Quãng đường trong ngày tới Biên Hòa thường nằm trong gói ngày 2.500.000đ (10 giờ, 100km); đi xa hơn như Long Khánh hoặc Trị An có thể vượt 100km, phần vượt tính 10.000đ/km. Tuyến một chiều hoặc nhiều điểm sẽ được báo giá trọn gói theo hành trình. __PAY__ Xem <a href="/bang-gia.html">bảng giá</a> và <a href="/bang-gia-thue-xe-carnival-di-tinh.html">bảng giá đi tỉnh</a>.</p>
<h2>Lưu ý</h2>
<ul>
<li>Đồng Nai có nhiều khu công nghiệp: tránh giờ tan ca 16:30-18:00 nếu đi về cùng chiều.</li>
<li>Báo trước số người, địa chỉ đón từng người và điểm đến để xếp lộ trình.</li>
<li>Đi công tác nhà máy, xem thêm <a href="/blog/xe-dua-don-chuyen-gia-nuoc-ngoai.html">xe đưa đón chuyên gia nước ngoài</a>.</li>
</ul>
""".replace("__PAY__", PAY),
         faqs=[("Thuê xe đi Biên Hòa trong ngày giá bao nhiêu?", "Thường nằm trong gói ngày 2.500.000đ (10 giờ, 100km). Gọi 090.6868.764 để báo giá theo lịch trình."),
               ("Có đi một chiều đến Long Khánh được không?", "Được. Tuyến một chiều được báo giá trọn gói theo hành trình."),
               ("Có đón sân bay rồi đi thẳng Đồng Nai không?", "Có. Gửi số hiệu chuyến bay và địa chỉ đến để được xếp xe.")],
         related=["thue-xe-di-san-bay-long-thanh", "thue-xe-di-nam-cat-tien", "thue-xe-7-cho-di-binh-duong"],
         services=["/bang-gia-thue-xe-carnival-di-tinh.html", "/thue-xe-theo-ngay.html", "/thue-xe-theo-gio.html"]),

    dict(C, category="Hướng dẫn", intent="So sánh",
         slug="kia-carnival-7-cho-hay-8-cho-khac-nhau-the-nao", image="noi-that-trang-ghe-hang2-01",
         seo_title="Kia Carnival 7 Chỗ Và 8 Chỗ Khác Nhau Thế Nào? Chọn Loại Nào",
         title="Kia Carnival Mấy Chỗ? 7 Chỗ Và 8 Chỗ Khác Nhau Thế Nào Khi Đi Xa",
         crumb="Carnival 7 chỗ và 8 chỗ", keyword="Kia Carnival mấy chỗ",
         desc="Kia Carnival mấy chỗ? So sánh bản 7 chỗ ghế captain và bản 8 chỗ: sự thoải mái, hành lý, cách chọn khi thuê xe đi xa cùng gia đình.",
         og_desc="Chọn Carnival 7 chỗ hay 8 chỗ theo số người và hành lý.",
         card_desc="Ghế captain hay ghế dài, bao nhiêu người thì chọn loại nào.",
         alt="Hai ghế captain hàng 2 Kia Carnival bọc da cam nhìn qua cửa trượt",
         body="""
<p>Nhiều khách hỏi <strong>Kia Carnival mấy chỗ</strong>: xe có cấu hình 7 chỗ và 8 chỗ tùy phiên bản. Cả hai đều là minivan cỡ lớn, cửa trượt hai bên, nhưng cách bố trí ghế khác nhau và ảnh hưởng đến độ thoải mái khi đi xa.</p>
<h2>Điểm khác nhau chính</h2>
<ul>
<li><strong>Bản 7 chỗ:</strong> hàng 2 là hai ghế captain riêng, có tay vịn, thường có bệ để chân và chỉnh điện, lối đi giữa để ra vào hàng 3 mà không cần gập ghế.</li>
<li><strong>Bản 8 chỗ:</strong> thêm một chỗ ngồi nên chở được nhiều người hơn, cấu hình hàng 2 thường là ghế liền thay vì hai ghế captain riêng.</li>
<li>Kích thước thân xe, động cơ và khoang hành lý gần như giống nhau; khác biệt nằm ở số chỗ và trang bị ghế theo từng phiên bản.</li>
</ul>
<p>Chi tiết trang bị có thể khác theo đời xe và phiên bản, nên hãy báo cho chúng tôi nhu cầu thay vì chọn theo tên gọi. Xem <a href="/blog/xe-kia-carnival-thong-so-may-cho.html">thông số Kia Carnival</a>.</p>
<h2>Nên chọn loại nào?</h2>
<ul>
<li><strong>Gia đình 4-5 người, đi xa, có người lớn tuổi:</strong> chọn ghế captain cho thoải mái.</li>
<li><strong>Nhóm 7-8 người:</strong> cần đủ chỗ; hành lý nhiều thì cân nhắc thêm một xe, xem <a href="/blog/nen-thue-1-xe-carnival-hay-2-xe-nho.html">nên thuê 1 xe Carnival hay 2 xe nhỏ</a>.</li>
<li><strong>Chở hành lý lớn hoặc túi golf:</strong> ít người hơn sẽ rộng cốp hơn, xem <a href="/blog/kia-carnival-cho-duoc-bao-nhieu-hanh-ly.html">hành lý trên Carnival</a>.</li>
</ul>
<h2>Giá thuê</h2>
<p>Giá thuê có tài xế không phụ thuộc số chỗ: 2.000.000đ/5 giờ hoặc 2.500.000đ/ngày (10 giờ, 100km). Tự lái 1.800.000đ/ngày. Xem <a href="/bang-gia.html">bảng giá</a>, <a href="/thue-xe-tu-lai.html">thuê xe Carnival tự lái</a> và <a href="/doi-xe.html">đội xe thực tế</a> với ảnh nội thất.</p>
""",
         faqs=[("Kia Carnival có 7 chỗ hay 8 chỗ?", "Cả hai cấu hình đều có, tùy phiên bản. Báo số người để chúng tôi xếp xe phù hợp."),
               ("Bản 7 chỗ có thoải mái hơn bản 8 chỗ không?", "Thường là có, nhờ hai ghế captain riêng ở hàng 2. Bản 8 chỗ ưu tiên chở thêm người."),
               ("Giá thuê 7 chỗ và 8 chỗ có khác nhau không?", "Giá có tài xế theo gói giờ hoặc ngày, không đổi theo số chỗ.")],
         related=["xe-kia-carnival-thong-so-may-cho", "so-sanh-kia-carnival-voi-cac-dong-xe-7-cho", "nen-thue-1-xe-carnival-hay-2-xe-nho"],
         services=["/doi-xe.html", "/bang-gia.html", "/thue-xe-tu-lai.html"]),

    dict(C, category="Hướng dẫn", intent="Mua ngay",
         slug="thue-xe-7-cho-chup-anh-cuoi-quay-phim", image="ngoai-that-trang-showroom-01",
         seo_title="Thuê Xe 7 Chỗ Chụp Ảnh Cưới, Quay Phim, Chụp Ảnh TPHCM",
         title="Thuê Xe 7 Chỗ Chụp Ảnh Cưới, Quay Phim, Sản Xuất Hình Ảnh Tại TPHCM",
         crumb="Thuê xe chụp ảnh cưới, quay phim", keyword="thuê xe chụp ảnh cưới",
         desc="Thuê xe 7 chỗ có tài xế chở ekip chụp ảnh cưới, quay phim, MV, TVC ở TPHCM: chở người và thiết bị, chờ theo giờ, nhiều địa điểm trong ngày.",
         og_desc="Xe 7 chỗ cho ekip chụp ảnh cưới và quay phim, tài xế chờ theo giờ.",
         card_desc="Chở ekip, thiết bị và cô dâu chú rể, nhiều địa điểm trong một ngày.",
         alt="Kia Carnival màu trắng đỗ trước toà nhà kính, phù hợp xe đưa ekip chụp ảnh",
         body="""
<p>Một buổi chụp ảnh cưới hay quay phim thường kéo dài cả buổi, đi qua nhiều địa điểm và mang theo nhiều đồ: váy, vest, đèn, máy, tripod, hộp trang điểm. <strong>Thuê xe 7 chỗ có tài xế</strong> giúp cả ekip đi cùng một xe, không phải chia nhau nhiều xe cá nhân.</p>
<h2>Phù hợp với những công việc nào</h2>
<ul>
<li>Chụp ảnh cưới ngoại cảnh tại TPHCM, Vũng Tàu, Đà Lạt.</li>
<li>Quay phim quảng cáo, MV, video giới thiệu sản phẩm.</li>
<li>Đưa đón người mẫu, diễn viên, khách mời của đoàn làm phim.</li>
<li>Chở thiết bị nhẹ như máy, đèn, tripod, thùng đồ hóa trang.</li>
</ul>
<h2>Vì sao dùng xe 7 chỗ</h2>
<ul>
<li>Ngồi được cô dâu chú rể, thợ trang điểm, thợ ảnh và phụ tá trong một xe.</li>
<li>Cửa trượt rộng, khoang hành lý lớn, phù hợp đồ nhiều và cồng kềnh; xem <a href="/blog/kia-carnival-cho-duoc-bao-nhieu-hanh-ly.html">hành lý trên Carnival</a>.</li>
<li>Tài xế chờ theo giờ giữa các cảnh quay, không phải tìm chỗ đậu xe.</li>
</ul>
<h2>Giá và gói</h2>
<ul>
<li><strong>Gói 5 giờ 2.000.000đ</strong> cho buổi sáng hoặc buổi chiều.</li>
<li><strong>Gói ngày 2.500.000đ</strong> (10 giờ, 100km) cho một ngày quay, vượt giờ 100.000đ/giờ, vượt km 10.000đ/km.</li>
</ul>
<p>__PAY__ Cần xe hoa hoặc trang trí xe cưới thì chúng tôi sẽ báo rõ có làm được hay không khi bạn liên hệ. Xem thêm <a href="/blog/thue-xe-carnival-dam-cuoi-su-kien.html">thuê xe Carnival cho đám cưới, sự kiện</a>.</p>
<h2>Mẹo cho buổi quay</h2>
<ul>
<li>Gửi lịch quay theo giờ, địa điểm từng cảnh và số người trước một ngày.</li>
<li>Chuẩn bị khu vực thay đồ riêng tại địa điểm, không dùng xe thay váy vì không gian hạn chế.</li>
<li>Đi sớm để tận dụng ánh sáng đẹp và tránh kẹt xe.</li>
</ul>
""".replace("__PAY__", PAY),
         faqs=[("Giá thuê xe 7 chỗ chụp ảnh cưới bao nhiêu?", "Gói 5 giờ 2.000.000đ hoặc gói ngày 2.500.000đ, có tài xế. Địa điểm xa có thể phát sinh km."),
               ("Tài xế có chờ giữa các cảnh quay không?", "Có. Thời gian chờ tính trong gói giờ hoặc ngày."),
               ("Có làm xe hoa, trang trí xe cưới không?", "Hãy hỏi khi liên hệ, chúng tôi sẽ xác nhận khả năng đáp ứng cho ngày bạn cần.")],
         related=["thue-xe-carnival-dam-cuoi-su-kien", "kia-carnival-cho-duoc-bao-nhieu-hanh-ly", "thue-xe-su-kien-doanh-nghiep"],
         services=["/thue-xe-theo-gio.html", "/thue-xe-theo-ngay.html", "/bang-gia.html"]),

    dict(C, category="Hướng dẫn", intent="Hướng dẫn",
         slug="hop-dong-thue-xe-tu-lai-can-co-gi", image="ngoai-that-trang-truoc-02",
         seo_title="Hợp Đồng Thuê Xe Tự Lái Cần Có Những Điều Khoản Gì?",
         title="Hợp Đồng Thuê Xe Tự Lái: Những Điều Khoản Bạn Cần Đọc Kỹ Trước Khi Ký",
         crumb="Hợp đồng thuê xe tự lái", keyword="hợp đồng thuê xe tự lái",
         desc="Hợp đồng thuê xe tự lái cần có gì: giá, km, đặt cọc, bảo hiểm, phạt, bàn giao và trả xe. Checklist điều khoản để tránh tranh chấp khi thuê Carnival.",
         og_desc="Checklist điều khoản hợp đồng thuê xe tự lái để tránh mất cọc, phát sinh phí.",
         card_desc="Các mục cần đọc kỹ: cọc, km, bảo hiểm, phạt và biên bản bàn giao.",
         alt="Kia Carnival màu trắng nhìn chính diện, xe sẵn sàng bàn giao cho khách tự lái",
         body="""
<p>Hầu hết tranh chấp khi thuê xe tự lái đều xuất phát từ việc hai bên không ghi rõ ngay từ đầu. Một <strong>hợp đồng thuê xe tự lái</strong> rõ ràng bảo vệ cả người thuê lẫn bên cho thuê. Dưới đây là các mục bạn nên kiểm tra trước khi ký, không phải mẫu pháp lý thay thế tư vấn luật.</p>
<h2>1. Thông tin hai bên và xe</h2>
<ul>
<li>Họ tên, CCCD, GPLX của người thuê và người lái được phép lái.</li>
<li>Biển số, loại xe, màu, số km đồng hồ, mức nhiên liệu lúc nhận.</li>
</ul>
<h2>2. Thời hạn và giá</h2>
<ul>
<li>Ngày giờ nhận, ngày giờ trả. Quy định trả muộn tính thế nào.</li>
<li>Giá theo ngày và định mức km. Bên mình: 1.800.000đ/ngày, định mức 300km.</li>
<li>Phí vượt km và phí vận chuyển xe, nếu có.</li>
</ul>
<h2>3. Tiền cọc</h2>
<ul>
<li>Số tiền hoặc tài sản đặt cọc, bên mình: cọc 15.000.000đ hoặc thế chấp xe máy, sổ đỏ theo thỏa thuận.</li>
<li>Khi nào hoàn cọc và trường hợp bị trừ cọc. Đọc thêm <a href="/blog/kinh-nghiem-thue-xe-tu-lai-tranh-mat-coc.html">cách tránh mất cọc</a>.</li>
</ul>
<h2>4. Bảo hiểm và trách nhiệm</h2>
<ul>
<li>Bảo hiểm gồm những gì, mức miễn thường người thuê phải chịu.</li>
<li>Xử lý khi xảy ra va chạm, mất phụ kiện, hư hỏng nội thất. Xem <a href="/blog/bao-hiem-khi-thue-xe-tu-lai.html">bảo hiểm khi thuê xe tự lái</a>.</li>
</ul>
<h2>5. Quy định sử dụng</h2>
<ul>
<li>Phạm vi di chuyển được phép, có ra ngoài tỉnh hay không.</li>
<li>Cấm hút thuốc, chở hàng cấm, cho người khác thuê lại.</li>
<li>Phạt nguội, phí cầu đường, phí gửi xe do ai chịu.</li>
</ul>
<h2>6. Biên bản bàn giao</h2>
<p>Chụp ảnh và quay video toàn bộ xe, đồng hồ, nhiên liệu cùng nhân viên khi nhận và khi trả. Ghi các vết xước có sẵn vào biên bản. Đây là bằng chứng quan trọng nhất nếu có tranh cãi. Xem thêm <a href="/blog/dieu-kien-giay-to-thue-xe-tu-lai.html">giấy tờ cần có khi thuê xe tự lái</a>.</p>
""",
         faqs=[("Hợp đồng thuê xe tự lái có bắt buộc không?", "Nên có bằng văn bản hoặc bản điện tử xác nhận rõ giá, cọc, bảo hiểm và trách nhiệm để tránh tranh chấp."),
               ("Tiền cọc thuê xe tự lái bao nhiêu?", "Cọc 15.000.000đ hoặc thế chấp xe máy, sổ đỏ theo thỏa thuận."),
               ("Cần làm gì khi nhận xe?", "Chụp ảnh, quay video xe và ghi biên bản các vết xước, mức xăng, số km cùng nhân viên.")],
         related=["kinh-nghiem-thue-xe-tu-lai-tranh-mat-coc", "bao-hiem-khi-thue-xe-tu-lai", "dieu-kien-giay-to-thue-xe-tu-lai"],
         services=["/thue-xe-tu-lai.html", "/bang-gia.html", "/lien-he.html"]),

    dict(C, category="Kinh nghiệm thuê xe", intent="So sánh",
         slug="thue-xe-carnival-hay-grab-taxi-7-cho", image="ngoai-that-trang-nghieng-01",
         seo_title="Thuê Xe Carnival Có Tài Xế Hay Grab, Taxi 7 Chỗ: Chọn Gì?",
         title="Thuê Xe Carnival Có Tài Xế Hay Đi Grab, Taxi 7 Chỗ: Nên Chọn Cách Nào?",
         crumb="Thuê xe Carnival hay Grab, taxi 7 chỗ", keyword="taxi 7 chỗ",
         desc="So sánh thuê xe Carnival có tài xế với Grab và taxi 7 chỗ: đi đoàn 5-7 người, sân bay nhiều vali, đi nhiều điểm, đi tỉnh. Khi nào xe riêng đáng hơn.",
         og_desc="Khi nào nên chọn xe riêng có tài xế thay cho Grab hoặc taxi 7 chỗ.",
         card_desc="Bảng so sánh theo 6 tình huống: nhóm đông, sân bay, nhiều điểm, đường dài.",
         alt="Kia Carnival màu trắng nhìn ngang, mở cửa trước và cửa trượt",
         body="""
<p>Ra sân bay, đi chơi cuối tuần hay đi họp, bạn thường cân nhắc giữa <strong>taxi 7 chỗ, Grab</strong> và thuê xe riêng có tài xế. Mỗi cách hợp một tình huống khác nhau, đây là cách chọn nhanh.</p>
<h2>Bảng so sánh nhanh</h2>
<div class="table-scroll"><table class="rate-table"><thead><tr><th>Tình huống</th><th>Grab, taxi 7 chỗ</th><th>Thuê xe Carnival có tài xế</th></tr></thead><tbody>
<tr><td>Đoàn 5-7 người</td><td>Dễ phải gọi 2 xe nếu không có xe 7 chỗ gần</td><td>1 xe 7 chỗ, đặt trước</td></tr>
<tr><td>Sân bay, nhiều vali</td><td>Phụ thuộc xe đến, cần chờ</td><td>Báo trước số vali, tài xế chờ, miễn phí chờ delay 1 giờ</td></tr>
<tr><td>Đi nhiều điểm trong ngày</td><td>Gọi lại ở mỗi điểm</td><td>Một tài xế chờ suốt buổi theo gói giờ hoặc ngày</td></tr>
<tr><td>Đi tỉnh, đường dài</td><td>Tài xế có thể từ chối chuyến</td><td>Đặt trước, giá niêm yết theo tuyến</td></tr>
<tr><td>Giá</td><td>Thay đổi theo giờ cao điểm và nhu cầu</td><td>Giá công bố: đón sân bay 1.200.000đ, 5 giờ 2.000.000đ, ngày 2.500.000đ</td></tr>
<tr><td>Chuyến ngắn 1-2 người</td><td>Thường rẻ hơn</td><td>Không cần thiết</td></tr>
</tbody></table></div>
<h2>Khi nào Grab, taxi là đủ</h2>
<p>Chuyến ngắn một hai người, ít hành lý, không cần chờ. Trong trường hợp này xe công nghệ gần như luôn nhanh và rẻ.</p>
<h2>Khi nào thuê xe riêng đáng hơn</h2>
<ul>
<li>Nhóm 5-7 người hoặc gia đình có trẻ nhỏ, người lớn tuổi. Xem <a href="/blog/thue-xe-carnival-dua-don-nguoi-gia-di-kham-benh.html">đưa người lớn tuổi đi khám bệnh</a>.</li>
<li>Đón <a href="/dua-don-san-bay.html">sân bay Tân Sơn Nhất</a> khi nhiều vali.</li>
<li>Cả ngày đi nhiều nơi hoặc <a href="/bang-gia-thue-xe-carnival-di-tinh.html">đi tỉnh</a>.</li>
<li>Khách công ty, khách nước ngoài cần đúng giờ và xe sạch đẹp.</li>
</ul>
<h2>Cách đặt</h2>
<p>Gọi 090.6868.764 hoặc nhắn WhatsApp, gửi giờ đón, điểm đến, số người và số vali. __PAY__</p>
""".replace("__PAY__", PAY),
         faqs=[("Thuê xe Carnival đắt hơn Grab bao nhiêu?", "Chuyến ngắn 1-2 người Grab thường rẻ hơn. Nhóm 5-7 người hoặc đi cả ngày, một xe riêng có thể kinh tế hơn gọi hai xe."),
               ("Taxi 7 chỗ có đặt trước giờ được không?", "Tùy hãng. Xe riêng có tài xế luôn đặt trước để bảo đảm có xe đúng giờ."),
               ("Đón sân bay bằng xe riêng có chờ khi delay không?", "Có, miễn phí chờ delay tối đa 1 giờ.")],
         related=["thue-xe-dua-don-san-bay-tan-son-nhat", "kinh-nghiem-thue-xe-7-cho-co-tai-xe-lan-dau", "xe-du-lich-7-cho-tphcm"],
         services=["/dua-don-san-bay.html", "/bang-gia.html", "/thue-xe-theo-gio.html"]),
]

INBOUND = [
    ("blog/kia-carnival-cho-duoc-bao-nhieu-hanh-ly.html", "thue-xe-di-san-golf-tphcm"),
    ("blog/thue-xe-7-cho-di-binh-duong.html", "thue-xe-di-san-golf-tphcm"),
    ("blog/thue-xe-di-san-bay-long-thanh.html", "thue-xe-di-dong-nai-bien-hoa-long-khanh"),
    ("blog/thue-xe-di-nam-cat-tien.html", "thue-xe-di-dong-nai-bien-hoa-long-khanh"),
    ("blog/xe-kia-carnival-thong-so-may-cho.html", "kia-carnival-7-cho-hay-8-cho-khac-nhau-the-nao"),
    ("blog/so-sanh-kia-carnival-voi-cac-dong-xe-7-cho.html", "kia-carnival-7-cho-hay-8-cho-khac-nhau-the-nao"),
    ("blog/thue-xe-carnival-dam-cuoi-su-kien.html", "thue-xe-7-cho-chup-anh-cuoi-quay-phim"),
    ("blog/dieu-kien-giay-to-thue-xe-tu-lai.html", "hop-dong-thue-xe-tu-lai-can-co-gi"),
    ("blog/kinh-nghiem-thue-xe-tu-lai-tranh-mat-coc.html", "hop-dong-thue-xe-tu-lai-can-co-gi"),
    ("blog/thue-xe-dua-don-san-bay-tan-son-nhat.html", "thue-xe-carnival-hay-grab-taxi-7-cho"),
    ("blog/kinh-nghiem-thue-xe-7-cho-co-tai-xe-lan-dau.html", "thue-xe-carnival-hay-grab-taxi-7-cho"),
]
