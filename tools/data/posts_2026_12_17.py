"""4 tuyến còn trống (ít cạnh tranh): Trà Vinh, Phan Rang - Vĩnh Hy, Nam Cát Tiên, Bình Phước. Giá: báo trọn gói."""

COMMON = dict(date="2026-12-17", category="Kinh nghiệm du lịch", read=5, intent="Mua ngay")

POSTS = [
    dict(COMMON,
         slug="thue-xe-di-tra-vinh", image="ngoai-that-goc-34-01",
         seo_title="Thuê Xe 7 Chỗ Đi Trà Vinh Có Tài Xế Từ TP.HCM",
         title="Thuê Xe 7 Chỗ Đi Trà Vinh: Ao Bà Om, Chùa Khmer Và Biển Ba Động",
         crumb="Đi Trà Vinh", keyword="thuê xe đi Trà Vinh",
         desc="Thuê xe 7 chỗ Kia Carnival đi Trà Vinh có tài xế: lộ trình qua Bến Tre, Ao Bà Om, chùa Âng, biển Ba Động, lịch trình gợi ý và cách báo giá.",
         og_desc="Lộ trình, điểm đến và lịch trình đi Trà Vinh bằng xe 7 chỗ có tài xế.",
         card_desc="Lộ trình qua Bến Tre, Ao Bà Om, chùa Khmer, biển Ba Động và lịch trình 2 ngày 1 đêm.",
         alt="Xe Kia Carnival VIP có tài xế cho chuyến đi Trà Vinh từ TP.HCM",
         body="""
<p>Trà Vinh (sau sáp nhập năm 2025 thuộc tỉnh Vĩnh Long mới) nổi tiếng với hàng cây cổ thụ rợp bóng, những ngôi chùa Khmer và nhịp sống chậm rất miền Tây. Đường không quá xa nhưng phải đi qua nhiều cầu và đoạn tỉnh lộ, nên <strong>thuê xe đi Trà Vinh</strong> có tài xế giúp cả nhà đỡ mệt, nhất là khi đi cùng người lớn tuổi hoặc về thăm quê.</p>
<h2>Lộ trình và thời gian</h2>
<p>Đường thường đi: TP.HCM → cao tốc TP.HCM - Trung Lương → Mỹ Tho → cầu Rạch Miễu → Bến Tre → cầu Cổ Chiên → Trà Vinh. Quãng đường khoảng 130-140km, thời gian khoảng 3-3,5 giờ tùy điểm đón. Cuối tuần và dịp lễ khu vực cầu Rạch Miễu có thể đông, nên xuất phát trước 6h30.</p>
<h2>Điểm nên ghé</h2>
<ul>
<li><strong>Ao Bà Om và chùa Âng:</strong> hai điểm nằm cạnh nhau, rợp bóng cây sao, cây dầu cổ thụ.</li>
<li><strong>Chùa Hang:</strong> chùa Khmer có khuôn viên rộng, là nơi nhiều đàn cò về trú.</li>
<li><strong>Biển Ba Động:</strong> cách trung tâm thêm khoảng 50km, hợp với đoàn ở lại qua đêm.</li>
<li><strong>Đặc sản:</strong> bún nước lèo, dừa sáp Cầu Kè, bánh tét Trà Cuôn.</li>
</ul>
<h2>Lịch trình 2 ngày 1 đêm gợi ý</h2>
<p><strong>Ngày 1:</strong> đón tại nhà lúc 6h, ăn sáng ở Mỹ Tho, tới Trà Vinh trước trưa, chiều thăm Ao Bà Om, chùa Âng. <strong>Ngày 2:</strong> đi chùa Hang hoặc biển Ba Động, mua đặc sản rồi về TP.HCM trước giờ tan tầm.</p>
<h2>Chi phí thuê xe</h2>
<p>Tuyến Trà Vinh được báo giá trọn gói theo hành trình: số ngày, điểm đón và các điểm ghé. Để hình dung, tuyến gần nhất có giá niêm yết là Bến Tre (2.400.000đ một chiều, 4.800.000đ khứ hồi trong ngày); Trà Vinh xa hơn nên giá cao hơn. Xem <a href="/bang-gia-thue-xe-carnival-di-tinh.html">bảng giá đi tỉnh</a>.</p>
<h2>Lưu ý trước khi đi</h2>
<ul>
<li>Vào chùa mặc trang phục kín đáo, bỏ giày dép trước chánh điện.</li>
<li>Lễ hội Ok Om Bok (rằm tháng 10 âm lịch) rất đông, nên đặt xe và phòng sớm.</li>
<li>Muốn ghép thêm Bến Tre, xem <a href="/blog/kinh-nghiem-thue-xe-di-ben-tre.html">kinh nghiệm đi Bến Tre</a>.</li>
</ul>
""",
         faqs=[("Từ TP.HCM đi Trà Vinh bao xa?", "Khoảng 130-140km nếu đi qua Bến Tre và cầu Cổ Chiên, mất khoảng 3-3,5 giờ tùy điểm đón và giao thông."),
               ("Đi Trà Vinh trong ngày được không?", "Được nếu chỉ thăm Ao Bà Om, chùa Âng rồi về. Muốn ra biển Ba Động nên đi 2 ngày 1 đêm."),
               ("Giá thuê xe 7 chỗ đi Trà Vinh tính thế nào?", "Báo giá trọn gói theo số ngày, điểm đón và lịch trình. Gọi 090.6868.764 để nhận giá chính xác.")],
         related=["kinh-nghiem-thue-xe-di-ben-tre", "kinh-nghiem-thue-xe-di-vinh-long", "kinh-nghiem-thue-xe-di-soc-trang", "thue-xe-di-my-tho"],
         services=["/thue-xe-7-cho-di-mien-tay.html", "/bang-gia-thue-xe-carnival-di-tinh.html", "/thue-xe-theo-ngay.html"]),

    dict(COMMON,
         slug="thue-xe-di-phan-rang-vinh-hy", image="ngoai-that-goc-34-03",
         seo_title="Thuê Xe Carnival Đi Phan Rang, Vĩnh Hy Từ TP.HCM",
         title="Thuê Xe Carnival Đi Phan Rang - Vĩnh Hy: Cao Tốc, Lịch Trình 3N2Đ",
         crumb="Đi Phan Rang - Vĩnh Hy", keyword="thuê xe đi Phan Rang Vĩnh Hy",
         desc="Thuê xe Carnival đi Phan Rang, Vĩnh Hy có tài xế: đi cao tốc khoảng 5-6 giờ, lịch trình 3 ngày 2 đêm, Hang Rái, tháp Chăm và lưu ý.",
         og_desc="Cao tốc đi Phan Rang - Vĩnh Hy và lịch trình 3 ngày 2 đêm cho gia đình.",
         card_desc="Đi cao tốc ra Phan Rang, vịnh Vĩnh Hy, Hang Rái, vườn nho trong 3 ngày 2 đêm.",
         alt="Xe Kia Carnival VIP đưa gia đình đi Phan Rang, vịnh Vĩnh Hy",
         body="""
<p>Phan Rang - Vĩnh Hy (Ninh Thuận cũ, nay thuộc tỉnh Khánh Hòa) có vịnh nước trong, ghềnh đá san hô cổ, tháp Chăm và những vườn nho. Từ khi các đoạn cao tốc hướng Phan Thiết - Vĩnh Hảo - Cam Lâm thông xe, đường ra đây nhanh hơn nhiều, và <strong>thuê xe đi Phan Rang - Vĩnh Hy</strong> có tài xế trở thành lựa chọn dễ chịu cho gia đình.</p>
<h2>Lộ trình và thời gian</h2>
<p>TP.HCM → cao tốc Long Thành - Dầu Giây → Dầu Giây - Phan Thiết → Phan Thiết - Vĩnh Hảo → Phan Rang. Quãng đường khoảng 320-350km, thời gian khoảng 5-6 giờ kể cả nghỉ. Đi thêm ra Vĩnh Hy khoảng 40km đường ven biển. Quãng đường này không nên đi về trong ngày.</p>
<h2>Điểm nên ghé</h2>
<ul>
<li><strong>Tháp Po Klong Garai:</strong> cụm tháp Chăm trên đồi, ngay cửa ngõ thành phố.</li>
<li><strong>Vịnh Vĩnh Hy:</strong> đi tàu đáy kính ngắm san hô, tắm biển.</li>
<li><strong>Hang Rái:</strong> bãi đá san hô cổ, đẹp nhất lúc bình minh.</li>
<li><strong>Vườn nho, đồng cừu, đồi cát Nam Cương:</strong> hợp với gia đình có trẻ nhỏ.</li>
</ul>
<h2>Lịch trình 3 ngày 2 đêm gợi ý</h2>
<p><strong>Ngày 1:</strong> khởi hành 6h, ăn trưa tại Phan Rang, chiều thăm tháp Chăm và vườn nho. <strong>Ngày 2:</strong> sáng ra Hang Rái, vịnh Vĩnh Hy, chiều tắm biển. <strong>Ngày 3:</strong> ghé đồi cát Nam Cương, mua nho, táo làm quà rồi về TP.HCM.</p>
<h2>Chi phí thuê xe</h2>
<p>Tuyến này được báo giá trọn gói theo số ngày và lịch trình. Để hình dung theo giá niêm yết một chiều: Mũi Né 2.500.000đ, Nha Trang 5.500.000đ; Phan Rang nằm giữa hai điểm này. Xem <a href="/bang-gia-thue-xe-carnival-di-tinh.html">bảng giá đi tỉnh</a>.</p>
<h2>Lưu ý trước khi đi</h2>
<ul>
<li>Thời tiết thuận lợi thường từ khoảng tháng 1 đến tháng 8; nắng gắt, cần kem chống nắng và nón.</li>
<li>Báo trước nếu muốn ghép <a href="/blog/kinh-nghiem-thue-xe-di-nha-trang.html">Nha Trang</a> hoặc nghỉ một đêm ở <a href="/blog/kinh-nghiem-thue-xe-di-mui-ne.html">Mũi Né</a>.</li>
<li>Đi dịp lễ, Tết nên đặt xe và phòng sớm vài tuần.</li>
</ul>
""",
         faqs=[("Từ TP.HCM đi Phan Rang mất bao lâu?", "Đi cao tốc, quãng đường khoảng 320-350km mất chừng 5-6 giờ kể cả nghỉ chân."),
               ("Đi Vĩnh Hy nên đi mấy ngày?", "Nên đi 3 ngày 2 đêm để có trọn một ngày cho Vĩnh Hy, Hang Rái mà không phải chạy vội."),
               ("Giá thuê xe Carnival đi Phan Rang - Vĩnh Hy bao nhiêu?", "Báo giá trọn gói theo số ngày và lịch trình. Gọi 090.6868.764 để nhận giá chính xác.")],
         related=["kinh-nghiem-thue-xe-di-nha-trang", "kinh-nghiem-thue-xe-di-mui-ne", "kinh-nghiem-thue-xe-di-phan-thiet", "cach-tinh-phi-phat-sinh-thue-xe-co-tai-xe"],
         services=["/thue-xe-carnival-di-mui-ne.html", "/bang-gia-thue-xe-carnival-di-tinh.html", "/thue-xe-theo-ngay.html"]),

    dict(COMMON,
         slug="thue-xe-di-nam-cat-tien", image="ngoai-that-goc-34-04",
         seo_title="Thuê Xe 7 Chỗ Đi Nam Cát Tiên Từ TP.HCM",
         title="Thuê Xe 7 Chỗ Đi Nam Cát Tiên: Đường Đi, Qua Phà Và Lịch Trình",
         crumb="Đi Nam Cát Tiên", keyword="thuê xe đi Nam Cát Tiên",
         desc="Thuê xe 7 chỗ đi Vườn quốc gia Nam Cát Tiên có tài xế: khoảng 150km, qua phà vào rừng, lịch trình 2 ngày 1 đêm và lưu ý mùa vắt.",
         og_desc="Đường đi, lịch trình và lưu ý khi đi Vườn quốc gia Nam Cát Tiên.",
         card_desc="Đường đi, bến phà, Bàu Sấu, xem thú đêm và lịch trình 2 ngày 1 đêm ở Nam Cát Tiên.",
         alt="Xe Kia Carnival VIP đưa đoàn đi Vườn quốc gia Nam Cát Tiên",
         body="""
<p>Vườn quốc gia Nam Cát Tiên (Đồng Nai) là khu rừng lớn gần TP.HCM, hợp cho gia đình muốn con trẻ được thấy rừng thật, nhóm bạn mê trekking hoặc công ty đi team building. Xe khách thường chỉ tới ngã ba ngoài quốc lộ, nên <strong>thuê xe đi Nam Cát Tiên</strong> giúp đoàn đi thẳng từ nhà tới bến vào rừng.</p>
<h2>Lộ trình và thời gian</h2>
<p>TP.HCM → Biên Hòa/Dầu Giây → Quốc lộ 20 → rẽ đường Tà Lài → trung tâm Vườn quốc gia. Quãng đường khoảng 150km, mất khoảng 3,5-4 giờ. Khu trung tâm nằm bên kia sông Đồng Nai, khách qua phà để vào; xe cá nhân thường gửi tại bến, trong rừng di chuyển bằng xe của vườn, xe đạp hoặc đi bộ. Hãy xác nhận quy định hiện hành với vườn trước khi đi.</p>
<h2>Trải nghiệm nên đặt trước</h2>
<ul>
<li><strong>Bàu Sấu:</strong> đi xe một đoạn rồi trekking xuyên rừng.</li>
<li><strong>Cây cổ thụ:</strong> cây tung, cây bằng lăng nhiều trăm tuổi.</li>
<li><strong>Xem thú đêm:</strong> đi xe soi đèn buổi tối, cần ở lại qua đêm.</li>
<li><strong>Đạp xe</strong> trên các tuyến đường rừng bằng phẳng.</li>
</ul>
<h2>Lịch trình 2 ngày 1 đêm gợi ý</h2>
<p><strong>Ngày 1:</strong> khởi hành 6h, tới nơi khoảng 10h, nhận phòng, chiều đạp xe và thăm cây cổ thụ, tối xem thú đêm. <strong>Ngày 2:</strong> sáng trekking Bàu Sấu, ăn trưa rồi về TP.HCM.</p>
<h2>Chi phí thuê xe</h2>
<p>Tuyến Nam Cát Tiên được báo giá trọn gói theo số ngày, điểm đón và thời gian xe chờ. Phí vào vườn, phà và các tour trong rừng thanh toán riêng. Xem cách tính các khoản tại <a href="/blog/cach-tinh-phi-phat-sinh-thue-xe-co-tai-xe.html">phí phát sinh khi thuê xe có tài xế</a>.</p>
<h2>Lưu ý trước khi đi</h2>
<ul>
<li>Mùa mưa nhiều vắt, nên mang tất chống vắt; mùa khô (khoảng tháng 12 đến tháng 5) dễ đi hơn.</li>
<li>Đặt phòng và tour trong vườn trước, nhất là cuối tuần.</li>
<li>Mang giày bám tốt, quần dài, thuốc chống côn trùng.</li>
</ul>
""",
         faqs=[("Từ TP.HCM đi Nam Cát Tiên bao xa?", "Khoảng 150km theo Quốc lộ 20 và đường Tà Lài, mất khoảng 3,5-4 giờ."),
               ("Xe có chạy vào tận trong rừng không?", "Khu trung tâm phải qua phà, xe cá nhân thường gửi tại bến. Nên xác nhận quy định hiện hành với Vườn quốc gia."),
               ("Thuê xe đi Nam Cát Tiên giá bao nhiêu?", "Báo giá trọn gói theo số ngày và lịch trình. Gọi 090.6868.764 để nhận giá chính xác.")],
         related=["thue-xe-di-can-gio", "thue-xe-di-bao-loc", "cach-tinh-phi-phat-sinh-thue-xe-co-tai-xe", "nen-thue-1-xe-carnival-hay-2-xe-nho"],
         services=["/thue-xe-theo-ngay.html", "/bang-gia.html", "/doi-xe.html"]),

    dict(COMMON,
         slug="thue-xe-di-binh-phuoc", image="ngoai-that-nghieng-01",
         seo_title="Thuê Xe 7 Chỗ Đi Bình Phước, Đồng Xoài Từ TP.HCM",
         title="Thuê Xe 7 Chỗ Đi Bình Phước: Đồng Xoài, Phước Long, Bù Gia Mập",
         crumb="Đi Bình Phước", keyword="thuê xe đi Bình Phước",
         desc="Thuê xe 7 chỗ đi Đồng Xoài, Phước Long, Bù Gia Mập có tài xế: quãng đường, thời gian, điểm đến, đi công tác hoặc về quê và cách báo giá.",
         og_desc="Quãng đường, thời gian và điểm đến khi đi Bình Phước bằng xe 7 chỗ.",
         card_desc="Đi công tác, về quê hay dã ngoại Đồng Xoài, Phước Long, Bù Gia Mập.",
         alt="Xe Kia Carnival VIP có tài xế đi Đồng Xoài, Bình Phước",
         body="""
<p>Bình Phước (từ năm 2025 thuộc tỉnh Đồng Nai mới) là vùng đất của điều, cao su, có nhiều khu công nghiệp đang phát triển và những cánh rừng còn hoang sơ. Nhu cầu <strong>thuê xe đi Bình Phước</strong> thường là đi công tác, về quê, dự đám tiệc hoặc dã ngoại cuối tuần.</p>
<h2>Quãng đường và thời gian</h2>
<ul>
<li><strong>Chơn Thành:</strong> khoảng 90km, 2 giờ.</li>
<li><strong>Đồng Xoài:</strong> khoảng 100-120km, 2-2,5 giờ.</li>
<li><strong>Phước Long:</strong> khoảng 150km, 3-3,5 giờ.</li>
<li><strong>Bù Gia Mập:</strong> khoảng 180-200km, 4 giờ trở lên.</li>
</ul>
<p>Đường thường đi là Quốc lộ 13 rồi Quốc lộ 14 hoặc đường ĐT741. Giờ cao điểm đoạn ra khỏi thành phố hay chậm, nên đi trước 6h30.</p>
<h2>Đi công tác, thăm nhà máy</h2>
<p>Đoàn chuyên gia, khách của doanh nghiệp đi khu công nghiệp có thể đón tại sân bay Tân Sơn Nhất, đi thẳng Chơn Thành hoặc Đồng Xoài rồi về trong ngày. Xe Carnival 7-8 chỗ đủ cho đoàn nhỏ kèm hành lý. Đi thường xuyên có thể tham khảo <a href="/thue-xe-dai-han.html">thuê xe theo tháng</a>.</p>
<h2>Điểm dã ngoại</h2>
<ul>
<li><strong>Núi Bà Rá (Phước Long):</strong> leo núi, ngắm hồ Thác Mơ.</li>
<li><strong>Trảng cỏ Bù Lạch:</strong> cắm trại, chụp ảnh.</li>
<li><strong>Vườn quốc gia Bù Gia Mập:</strong> rừng nguyên sinh, cần liên hệ vườn trước.</li>
</ul>
<h2>Chi phí thuê xe</h2>
<p>Tuyến Bình Phước được báo giá trọn gói theo điểm đến, số ngày và điểm đón. Gửi địa chỉ cụ thể để được báo đúng, vì Đồng Xoài và Bù Gia Mập chênh nhau gần gấp đôi quãng đường. Tham khảo thêm <a href="/bang-gia.html">bảng giá thuê xe</a>.</p>
<h2>Lưu ý trước khi đi</h2>
<ul>
<li>Địa chỉ trên bản đồ có thể hiển thị theo tên tỉnh mới, nên gửi kèm định vị.</li>
<li>Đường vào khu rừng, trảng cỏ có đoạn nhỏ, mùa mưa nên hỏi trước tình trạng đường.</li>
<li>Muốn đi gần hơn, xem <a href="/blog/thue-xe-7-cho-di-binh-duong.html">thuê xe đi Bình Dương</a>.</li>
</ul>
""",
         faqs=[("Từ TP.HCM đi Đồng Xoài mất bao lâu?", "Khoảng 100-120km, mất chừng 2-2,5 giờ tùy điểm đón và giờ xuất phát."),
               ("Có đón sân bay rồi đi thẳng Bình Phước không?", "Có. Gửi số hiệu chuyến bay và địa chỉ đến khi đặt xe để được báo giá trọn chuyến."),
               ("Giá thuê xe 7 chỗ đi Bình Phước bao nhiêu?", "Báo giá trọn gói theo điểm đến và số ngày. Gọi 090.6868.764 để nhận giá chính xác.")],
         related=["thue-xe-7-cho-di-binh-duong", "thue-xe-di-dia-dao-cu-chi", "thue-xe-dua-don-nhan-vien-hang-ngay", "thue-xe-carnival-di-cong-tac-tinh"],
         services=["/thue-xe-dai-han.html", "/dua-don-san-bay.html", "/thue-xe-theo-ngay.html"]),
]

INBOUND = [
    ("blog/kinh-nghiem-thue-xe-di-ben-tre.html", "thue-xe-di-tra-vinh"),
    ("blog/kinh-nghiem-thue-xe-di-vinh-long.html", "thue-xe-di-tra-vinh"),
    ("blog/kinh-nghiem-thue-xe-di-nha-trang.html", "thue-xe-di-phan-rang-vinh-hy"),
    ("blog/kinh-nghiem-thue-xe-di-mui-ne.html", "thue-xe-di-phan-rang-vinh-hy"),
    ("blog/thue-xe-di-can-gio.html", "thue-xe-di-nam-cat-tien"),
    ("blog/thue-xe-di-bao-loc.html", "thue-xe-di-nam-cat-tien"),
    ("blog/thue-xe-7-cho-di-binh-duong.html", "thue-xe-di-binh-phuoc"),
    ("blog/thue-xe-di-dia-dao-cu-chi.html", "thue-xe-di-binh-phuoc"),
]
