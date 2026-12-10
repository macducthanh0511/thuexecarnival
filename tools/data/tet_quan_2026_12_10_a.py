import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tet_quan_common import TET_CARDS, TET_OFFER, price_block, tet_faqs, G_TET  # noqa: E402

DATE = "2026-12-10"


def page(slug, area, area_nb, **kw):
    p = {"slug": slug, "kind": "tu-lai", "area": area, "cards": TET_CARDS, "offer": TET_OFFER,
         "h1": f"Thuê Xe Carnival<br>Tự Lái Tết {area_nb}", "h1_plain": f"Thuê Xe Carnival Tự Lái Tết {area}",
         "crumb": f"Tự lái Tết {area}", "eyebrow": f"Tự lái Tết 2027 · Khu vực {area}",
         "service_type": f"Thuê xe Kia Carnival tự lái dịp Tết tại {area}",
         "cards_title": f"Giá & Điều Kiện Tự Lái Tết {area}",
         "faq_title": f"Câu Hỏi Về Thuê Xe Tự Lái Tết {area}",
         "routes_title": f"Gợi ý chuyến đi Tết tự lái từ {area}",
         "cta_eyebrow": f"Tự lái Tết · {area}", "cta_title": "Giữ Xe Tết Ngay Hôm Nay Để Có Giá Tốt"}
    p.update(kw)
    p["body"] = kw["intro"] + price_block(area, slug) + kw["more"]
    p["faqs"] = tet_faqs(area)[:1] + kw["local_faqs"] + tet_faqs(area)[1:]
    return p


PAGES = [
# ======================================================================= QUẬN 1
page("thue-xe-carnival-tu-lai-quan-1", "Quận 1", "Quận&nbsp;1",
 seo_title="Thuê Xe Carnival Tự Lái Tết Quận 1 | 3tr/Ngày Combo",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Quận 1: giao xe tận khách sạn, căn hộ. 3.000.000đ/ngày combo 10 ngày, cọc sớm giá tốt hơn. Gọi 090.6868.764.",
 image="ngoai-that-goc-34-03", alt="Kia Carnival tự lái giao cho khách tại trung tâm Quận 1 dịp Tết",
 lede="Ở trung tâm, ăn Tết ở đâu? Thuê một chiếc Carnival 7–8 chỗ tự lái để cả nhà về quê, đón người thân từ sân bay hay đi chơi xa trong những ngày nghỉ dài nhất năm. Giao xe tận sảnh khách sạn, căn hộ tại Quận 1.",
 intro="""
      <h2>Ai ở Quận 1 hay thuê xe tự lái dịp Tết?</h2>
      <p>Quận 1 là nơi tập trung khách sạn, căn hộ dịch vụ và văn phòng, nên khách thuê tự lái Tết ở đây khá đặc thù. Nhóm đông nhất là <strong>Việt kiều và gia đình ở xa về ăn Tết</strong>, lưu trú tại khách sạn quanh Nguyễn Huệ, Đồng Khởi, Lê Lai, rồi cần một chiếc xe rộng để về thăm quê nội, quê ngoại ở miền Tây hay miền Trung. Nhóm thứ hai là các gia đình sống trong căn hộ trung tâm, muốn tự cầm lái đưa ông bà, con cháu đi chơi xa mà không phải chia ra hai xe nhỏ.</p>
      <p>Carnival có ba hàng ghế, cửa trượt điện hai bên và cốp sau đủ chứa vali lớn, nên hợp với kiểu chuyến đi “vừa đón người, vừa chở quà”. Nếu bạn về nước mà chưa có GPLX Việt Nam còn hiệu lực, hãy chọn gói có tài xế; xem thêm kinh nghiệm <a href="/blog/thue-xe-don-viet-kieu-ve-tet.html">thuê xe đón Việt kiều về Tết</a>.</p>
      <h2>Nhận xe ở đâu trong Quận 1?</h2>
      <p>Xe xuất phát từ 2B Bàu Bàng (P. Tân Bình), vào trung tâm khoảng 20–30 phút tùy giờ. Chúng tôi giao xe tận sảnh khách sạn, căn hộ hoặc tòa văn phòng; bạn kiểm tra xe, ký hợp đồng và nhận chìa khóa tại chỗ. Khi đặt, hãy báo tên tòa nhà để nhân viên hỏi trước chỗ dừng xe: nhiều khách sạn trên đường một chiều chỉ cho dừng ngắn trước cửa.</p>
      <p>Ngày giáp Tết, trung tâm kẹt hơn bình thường. Lịch giao xe đẹp nhất là trước 8h sáng hoặc sau 20h. Nếu bạn xuất phát sớm về quê, có thể nhận xe từ tối hôm trước và gửi xe qua đêm ở hầm tòa nhà.</p>
""",
 more="""
      <h2>Lái xe ở Quận 1 dịp Tết: cần biết gì</h2>
      <ul>
        <li><strong>Đường hoa Nguyễn Huệ và khu phố đi bộ:</strong> những ngày cuối năm, khu vực quanh Nguyễn Huệ, Hàm Nghi, Tôn Đức Thắng thường được phân luồng, cấm xe theo giờ để phục vụ đường hoa và đêm giao thừa. Theo dõi thông báo phân luồng trước khi lên lịch đi – về.</li>
        <li><strong>Đường một chiều:</strong> Nam Kỳ Khởi Nghĩa, Pasteur, Hai Bà Trưng, Lý Tự Trọng… đều có đoạn một chiều. Bật bản đồ dẫn đường cho xe ô tô thay vì đi theo trí nhớ xe máy.</li>
        <li><strong>Đỗ xe:</strong> ưu tiên hầm gửi xe của trung tâm thương mại, khách sạn, tòa nhà; Carnival dài hơn 5m nên tránh đỗ lề trên phố nhỏ.</li>
        <li><strong>Đêm giao thừa:</strong> nếu muốn đưa cả nhà đi xem pháo hoa, đỗ xe xa khu trung tâm rồi đi bộ vào; lượng người và xe máy rất đông.</li>
      </ul>
      <h2>Đường ra khỏi trung tâm cho chuyến về quê</h2>
      <p>Từ Quận 1 có ba cửa ra chính. Về miền Tây: chạy Võ Văn Kiệt thẳng ra cao tốc TP.HCM – Trung Lương rồi nối Mỹ Thuận – Cần Thơ. Đi biển hoặc miền Đông: qua hầm Thủ Thiêm hoặc cầu Thủ Thiêm ra Mai Chí Thọ, vào cao tốc Long Thành – Dầu Giây. Đi Tây Ninh: Cách Mạng Tháng Tám → Trường Chinh → Quốc lộ 22.</p>
      <p>Ngày 26–28 tháng Chạp, cửa ngõ miền Tây thường kẹt từ chiều tới tối; nếu đi chuyến dài, xuất phát trước 5h sáng và chuẩn bị đồ ăn nhẹ, nước cho trẻ nhỏ. Chặng trên 4 giờ nên có hai người lái thay phiên, cả hai đứng tên hợp đồng. Xem thêm <a href="/blog/kinh-nghiem-thue-xe-ve-que-tet.html">kinh nghiệm thuê xe về quê ăn Tết</a>.</p>
      <h2>Gợi ý lịch Tết 10 ngày cho gia đình ở trung tâm</h2>
      <p>Một lịch nhiều khách Quận 1 chọn: nhận xe 23 tháng Chạp, dùng 2 ngày đầu để sắm Tết và đón người thân ở sân bay; 27 tháng Chạp về quê miền Tây, ở lại đến mùng 2; mùng 2 – mùng 3 về lại thành phố, ghé <a href="/blog/di-choi-tet-gan-sai-gon.html">điểm đi chơi Tết gần Sài Gòn</a> trên đường về rồi trả xe. Combo 10 ngày đủ trọn lịch này mà không phải lo đặt xe khách hay tranh vé.</p>
      <p>Muốn đi Đà Lạt ngày Tết? Tự lái khoảng 300km mỗi chiều, nên đi sáng sớm và tránh đèo giờ tối; tham khảo bài <a href="/blog/thue-xe-di-da-lat-dip-tet.html">thuê xe đi Đà Lạt dịp Tết</a>. Nếu thích có người lái để cả nhà nghỉ ngơi, xem gói <a href="/thue-xe-carnival-quan-1.html">thuê xe Carnival Quận 1 có tài xế</a>.</p>
""",
 routes=[
    ("Cần Thơ, miền Tây", "Võ Văn Kiệt → cao tốc Trung Lương – Mỹ Thuận", "<a href=\"/blog/thue-xe-tu-lai-di-mien-tay.html\">Về quê Tết, 2–5 ngày</a>"),
    ("Vũng Tàu, Long Hải", "Hầm Thủ Thiêm → cao tốc Long Thành", "<a href=\"/blog/thue-xe-tu-lai-di-vung-tau.html\">Đi biển mùng 2–4</a>"),
    ("Đà Lạt", "Cao tốc Long Thành – Dầu Giây → QL20", "<a href=\"/blog/thue-xe-di-da-lat-dip-tet.html\">3 ngày, đi sớm né kẹt đèo</a>"),
    ("Tây Ninh, núi Bà Đen", "CMT8 → Trường Chinh → QL22", "<a href=\"/blog/thue-xe-tu-lai-di-tay-ninh-nui-ba-den.html\">Đi lễ đầu năm, 1 ngày</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận khách sạn ở Quận 1 không?", "Có. Chúng tôi giao xe tận sảnh khách sạn, căn hộ hoặc tòa văn phòng tại Quận 1; khi đặt hãy báo tên tòa nhà để hẹn chỗ dừng xe phù hợp."),
    ("Việt kiều về Tết có thuê xe tự lái được không?", "Cần GPLX hạng B Việt Nam bản gốc còn hiệu lực đứng tên người thuê. Nếu chưa có, nên chọn gói có tài xế, báo giá theo hành trình."),
    ("Ngày Tết lái xe ở trung tâm Quận 1 có bị cấm đường không?", "Những ngày cuối năm, khu Nguyễn Huệ và phụ cận thường phân luồng, cấm xe theo giờ phục vụ đường hoa và đêm giao thừa. Nên xem thông báo phân luồng và đỗ xe trong hầm tòa nhà."),
 ],
 nearby=[
    ("/thue-xe-carnival-quan-1.html", "Có tài xế", "Thuê xe Carnival Quận 1 có tài xế"),
    ("/thue-xe-carnival-tu-lai-quan-3.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 3"),
    ("/thue-xe-carnival-tu-lai-quan-4.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 4"),
 ],
 guides=[("thue-xe-don-viet-kieu-ve-tet", "Thuê xe đón Việt kiều về Tết"), G_TET[0], G_TET[1]],
),
# ======================================================================= QUẬN 2
page("thue-xe-carnival-tu-lai-quan-2", "Quận 2", "Quận&nbsp;2",
 seo_title="Thuê Xe Carnival Tự Lái Tết Quận 2 | Thảo Điền, Thủ Thiêm",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 khu vực Quận 2 cũ: Thảo Điền, An Phú, Thủ Thiêm. Sát cao tốc Long Thành, 3tr/ngày combo 10 ngày. Gọi 090.6868.764.",
 image="ngoai-that-goc-34-01", alt="Kia Carnival tự lái giao cho gia đình khu Thảo Điền, Quận 2 đi chơi Tết",
 lede="Khu vực Quận 2 cũ (nay thuộc TP. Thủ Đức) nằm ngay đầu cao tốc Long Thành – Dầu Giây. Thuê Carnival tự lái Tết để đi biển, lên Đà Lạt hay về quê miền Đông chỉ vài phút là ra cao tốc.",
 intro="""
      <h2>Lợi thế của khách Quận 2 khi tự lái ngày Tết</h2>
      <p>Không khu vực nào trong thành phố ra cao tốc nhanh như Quận 2 cũ. Từ Thảo Điền, An Phú hay Thủ Thiêm, chỉ vài phút là tới nút giao An Phú để vào cao tốc TP.HCM – Long Thành – Dầu Giây. Nghĩa là các chuyến Tết đi Vũng Tàu, Hồ Tràm, Phan Thiết, Đà Lạt hay về Đồng Nai đều bỏ được đoạn nội đô kẹt nhất.</p>
      <p>Khách thuê tự lái ở đây thường là gia đình trẻ sống trong các khu căn hộ, nhà phố Thảo Điền – An Phú – Thạnh Mỹ Lợi, và nhóm bạn đi chơi chung một xe. Một số gia đình nước ngoài sống ở Thảo Điền cũng hỏi thuê tự lái; với khách quốc tịch nước ngoài, vui lòng liên hệ trước để xác nhận giấy tờ lái xe hợp lệ, hoặc chọn gói có tài xế cho chắc chắn.</p>
      <h2>Giao xe tận nơi khu Thảo Điền, An Phú, Thủ Thiêm</h2>
      <p>Xe đi từ Tân Bình qua cầu Sài Gòn hoặc hầm Thủ Thiêm, giao tận sảnh căn hộ, cổng khu biệt thự hoặc nhà riêng. Nhiều con đường trong Thảo Điền nhỏ và đông xe máy (Quốc Hương, Xuân Thủy, Thảo Điền), nên hẹn giao xe ở đường lớn như Nguyễn Văn Hưởng, Song Hành hoặc tại sảnh tòa nhà sẽ nhanh hơn. Khu Thủ Thiêm và Sala đường rộng, đỗ xe dễ.</p>
""",
 more="""
      <h2>Lái xe quanh Quận 2 dịp cuối năm</h2>
      <ul>
        <li><strong>Đầu cầu Sài Gòn và Xa lộ Hà Nội</strong> kẹt nặng giờ tan tầm, nhất là chiều 25–28 tháng Chạp; nếu đi miền Đông, vào cao tốc ở nút An Phú thay vì chạy theo Xa lộ.</li>
        <li><strong>Đêm giao thừa:</strong> khu bờ sông Thủ Thiêm thường rất đông người xem pháo hoa, đường quanh hầm và cầu Thủ Thiêm có thể bị phân luồng; tính trước đường về nhà.</li>
        <li><strong>Phà Cát Lái</strong> đi Nhơn Trạch dịp Tết xếp hàng lâu; đi Đồng Nai nên chọn cao tốc.</li>
        <li><strong>Hầm gửi xe căn hộ:</strong> Carnival cao khoảng 1,77m, nhìn biển giới hạn chiều cao ở lối vào hầm trước khi chạy xuống.</li>
      </ul>
      <h2>Ba lịch Tết tự lái được khách Quận 2 chọn nhiều</h2>
      <p><strong>Biển gần, đi về linh hoạt:</strong> mùng 2 đi Hồ Tràm – Bình Châu, ở 1 đêm, mùng 3 ghé Long Hải rồi về; cao tốc giúp quãng đường chỉ khoảng 2 giờ mỗi chiều. Xem <a href="/blog/thue-xe-tu-lai-di-ho-tram-long-hai.html">tự lái đi Hồ Tràm – Long Hải</a>.</p>
      <p><strong>Đà Lạt 3 ngày:</strong> đi sáng mùng 3, nghỉ trưa ở Bảo Lộc, đến Đà Lạt trước khi trời tối; về mùng 5 để tránh dòng xe trở lại thành phố. Tham khảo <a href="/blog/thue-xe-di-da-lat-dip-tet.html">thuê xe đi Đà Lạt dịp Tết</a>.</p>
      <p><strong>Phan Thiết – Mũi Né:</strong> cao tốc nối thẳng tới Phan Thiết, cả nhà có thể đi một mạch. Với combo 10 ngày, nhiều gia đình ghép cả về quê lẫn đi biển trong cùng một lần thuê.</p>
      <h2>Mẹo cho chuyến đi Tết suôn sẻ</h2>
      <p>Đổ đầy bình trước ngày 28 tháng Chạp vì các cây xăng trên cao tốc rất đông; mang theo tiền mặt nhỏ cho bãi gửi xe ở điểm du lịch; chụp ảnh đồng hồ km và mức nhiên liệu khi nhận xe. Lần đầu tự lái xe 7 chỗ, đọc <a href="/blog/lan-dau-thue-xe-tu-lai.html">quy trình 6 bước</a>. Muốn có người lái, xem <a href="/thue-xe-carnival-quan-2.html">thuê xe Carnival Quận 2 có tài xế</a>.</p>
""",
 routes=[
    ("Vũng Tàu, Hồ Tràm", "Nút An Phú → cao tốc Long Thành → Bà Rịa", "<a href=\"/blog/thue-xe-tu-lai-di-ho-tram-long-hai.html\">1–2 ngày</a>"),
    ("Phan Thiết, Mũi Né", "Cao tốc Long Thành – Dầu Giây → Phan Thiết", "<a href=\"/blog/thue-xe-carnival-tu-lai-di-phan-thiet.html\">2 ngày</a>"),
    ("Đà Lạt", "Cao tốc → Dầu Giây → QL20", "<a href=\"/blog/kinh-nghiem-tu-lai-xe-di-da-lat.html\">3 ngày</a>"),
    ("Miền Tây", "Mai Chí Thọ → hầm Thủ Thiêm → Võ Văn Kiệt", "<a href=\"/blog/thue-xe-tu-lai-di-mien-tay.html\">Về quê 2–5 ngày</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái ở Thảo Điền, Thủ Thiêm không?", "Có. Chúng tôi giao xe tận sảnh căn hộ, nhà riêng ở Thảo Điền, An Phú, Thạnh Mỹ Lợi, Thủ Thiêm; đường nhỏ thì hẹn ở đường lớn gần nhất."),
    ("Người nước ngoài ở Quận 2 có thuê tự lái được không?", "Vui lòng liên hệ trước để xác nhận giấy tờ lái xe hợp lệ. Cách chắc chắn nhất là chọn gói có tài xế, báo giá theo hành trình."),
    ("Từ Quận 2 đi Vũng Tàu dịp Tết mất bao lâu?", "Qua cao tốc Long Thành, ngày thường khoảng 2 giờ. Mùng 2–4 Tết đông xe, nên xuất phát trước 6h và về trước 14h."),
 ],
 nearby=[
    ("/thue-xe-carnival-quan-2.html", "Có tài xế", "Thuê xe Carnival Quận 2 có tài xế"),
    ("/thue-xe-carnival-tu-lai-thu-duc.html", "Tự lái", "Thuê xe Carnival tự lái Thủ Đức"),
    ("/thue-xe-carnival-tu-lai-quan-1.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 1"),
 ],
 guides=[("thue-xe-tu-lai-di-ho-tram-long-hai", "Tự lái đi Hồ Tràm – Long Hải"), ("thue-xe-di-da-lat-dip-tet", "Thuê xe đi Đà Lạt dịp Tết"), G_TET[0]],
),
# ======================================================================= QUẬN 3
page("thue-xe-carnival-tu-lai-quan-3", "Quận 3", "Quận&nbsp;3",
 seo_title="Thuê Xe Carnival Tự Lái Tết Quận 3 | Giá Tết 2027",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Quận 3: giao xe tận nhà, gần trụ sở Tân Bình. 3.000.000đ/ngày combo 10 ngày, cọc sớm giá tốt. Gọi 090.6868.764.",
 image="noi-that-ghe-hang2-01", alt="Ghế hàng 2 Kia Carnival tự lái cho gia đình Quận 3 về quê ăn Tết",
 lede="Quận 3 nằm sát Tân Bình, nơi xe xuất phát, nên giao xe Tết nhanh và linh hoạt giờ giấc. Thuê Carnival 7–8 chỗ tự lái để cả nhà về quê, đi lễ chùa đầu năm và chúc Tết họ hàng trong một xe.",
 intro="""
      <h2>Vì sao khách Quận 3 thuê tự lái Tết sớm</h2>
      <p>Quận 3 có rất nhiều nhà phố trong hẻm và chung cư cũ; nhiều gia đình nhiều thế hệ sống chung, nên Tết là lúc cần một chiếc xe đủ chỗ cho cả ông bà, cha mẹ và con cháu. Carnival 7–8 chỗ giải quyết được bài toán “một nhà một xe”: không phải chia làm hai chiếc nhỏ, không phải gọi nhiều cuốc xe công nghệ đúng lúc giá tăng cao ngày Tết.</p>
      <p>Vì gần trụ sở 2B Bàu Bàng (Tân Bình) — chỉ một đoạn theo Cách Mạng Tháng Tám hoặc Lý Chính Thắng – Trường Sa — khách Quận 3 thường nhận xe sớm vài ngày trước Tết để sắm sửa, chở cây kiểng, rồi mới về quê. Đó cũng là lý do lịch xe cho khu vực này kín sớm.</p>
      <h2>Giao và nhận xe ở Quận 3</h2>
      <p>Chúng tôi giao xe tận nhà hoặc tại sảnh chung cư. Các tuyến hẻm quanh Kỳ Đồng, Trần Quang Diệu, Lê Văn Sỹ, Bàn Cờ khá hẹp, Carnival dài hơn 5m nên hẹn nhận – trả xe ở đường lớn: Cách Mạng Tháng Tám, Nam Kỳ Khởi Nghĩa, Võ Thị Sáu, Lý Chính Thắng. Bạn cũng có thể ghé thẳng 2B Bàu Bàng để xem xe, ký hợp đồng và chạy luôn.</p>
""",
 more="""
      <h2>Đi lễ chùa, chúc Tết trong nội thành</h2>
      <p>Đầu năm, nhiều gia đình Quận 3 đi lễ chùa Vĩnh Nghiêm trên Nam Kỳ Khởi Nghĩa, ghé nhà thờ Tân Định, rồi đi chúc Tết họ hàng khắp thành phố. Những ngày này lượng xe quanh các điểm lễ rất đông: đi sớm trước 7h, cho cả nhà xuống ở cổng rồi tìm bãi gửi ô tô gần đó. Xem gợi ý <a href="/blog/thue-xe-di-chua-dau-nam-tphcm.html">đi chùa đầu năm ở TP.HCM</a> và <a href="/blog/thue-xe-di-chuc-tet-tham-ho-hang.html">thuê xe đi chúc Tết</a>.</p>
      <h2>Lưu ý khi tự lái quanh Quận 3</h2>
      <ul>
        <li><strong>Đường một chiều:</strong> Điện Biên Phủ, Nguyễn Thị Minh Khai, Võ Thị Sáu, Nam Kỳ Khởi Nghĩa và Trần Quốc Thảo đều có đoạn một chiều; dùng chế độ dẫn đường cho ô tô.</li>
        <li><strong>Vòng xoay Dân Chủ, Hồ Con Rùa</strong> đông giờ cao điểm; ngày 27–28 tháng Chạp nên tránh khung 16h–19h.</li>
        <li><strong>Đỗ xe:</strong> nhiều tuyến cấm dừng đỗ hoặc đỗ theo ngày chẵn lẻ; đọc kỹ biển trước khi đỗ lề.</li>
        <li><strong>Chở mai, quất ngày Tết:</strong> lót bạt khoang sau, gập hàng ghế 3 và cố định chậu để không trầy nội thất.</li>
      </ul>
      <h2>Về quê từ Quận 3: chọn cửa ngõ nào</h2>
      <p>Về miền Tây: theo Cách Mạng Tháng Tám → Ba Tháng Hai → Hùng Vương ra Võ Văn Kiệt, vào cao tốc Trung Lương. Đi miền Đông và biển: Điện Biên Phủ → cầu Sài Gòn hoặc xuống Võ Văn Kiệt qua hầm Thủ Thiêm vào cao tốc Long Thành. Đi Tây Ninh: Cách Mạng Tháng Tám → Trường Chinh → Quốc lộ 22. Ra miền Trung xa (Quy Nhơn, Đà Nẵng), nên tính 2 người lái và nghỉ đêm dọc đường; đọc thêm <a href="/blog/thue-xe-ve-que-tet-mien-trung.html">thuê xe về quê Tết miền Trung</a>.</p>
      <h2>Lịch 10 ngày mẫu cho gia đình Quận 3</h2>
      <p>Nhận xe sáng 23 tháng Chạp, dùng ngày đầu chở ông bà đi tảo mộ và sắm Tết ở chợ Bàn Cờ, chợ Tân Định. Sáng 27 tháng Chạp xuất phát về quê trước 5h, ở quê đến mùng 2. Mùng 2 về lại thành phố, mùng 3 đi lễ chùa và chúc Tết họ hàng trong nội thành rồi trả xe chiều hôm đó. Nếu muốn thêm một chuyến biển mùng 4–5, báo khi đặt cọc để kéo dài hợp đồng — thuê dài ngày hơn combo sẽ có giá tốt hơn.</p>
      <p>Thích có người lái để cả nhà nghỉ ngơi? Có gói <a href="/thue-xe-carnival-quan-3.html">thuê xe Carnival Quận 3 có tài xế</a>, dịp Tết báo giá theo hành trình.</p>
""",
 routes=[
    ("Mỹ Tho, Bến Tre", "Võ Văn Kiệt → cao tốc Trung Lương", "<a href=\"/blog/thue-xe-di-my-tho.html\">Về quê / đi chơi 1 ngày</a>"),
    ("Cần Thơ, Sóc Trăng", "Cao tốc Trung Lương – Mỹ Thuận – Cần Thơ", "<a href=\"/blog/thue-xe-tu-lai-di-mien-tay.html\">2–5 ngày</a>"),
    ("Vũng Tàu", "Hầm Thủ Thiêm → cao tốc Long Thành", "<a href=\"/blog/thue-xe-tu-lai-di-vung-tau.html\">1 ngày</a>"),
    ("Miền Trung", "Cao tốc Dầu Giây – Phan Thiết – Vĩnh Hảo", "<a href=\"/blog/thue-xe-ve-que-tet-mien-trung.html\">Đi 2 ngày, có nghỉ đêm</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận nhà ở Quận 3 không?", "Có. Giao tận nhà hoặc sảnh chung cư tại Quận 3; nhà trong hẻm nhỏ thì hẹn ở đường lớn gần nhất. Bạn cũng có thể nhận xe tại 2B Bàu Bàng, Tân Bình."),
    ("Nhận xe trước Tết vài ngày để sắm Tết được không?", "Được, và đây là lựa chọn phổ biến. Combo 10 ngày thường nhận xe khoảng 23 tháng Chạp, vừa sắm Tết vừa về quê."),
    ("Chở cây mai, chậu quất bằng Carnival được không?", "Được nếu cố định chắc và lót bạt khoang sau. Hư hỏng nội thất do chở hàng sẽ trừ vào tiền cọc theo hợp đồng."),
 ],
 nearby=[
    ("/thue-xe-carnival-quan-3.html", "Có tài xế", "Thuê xe Carnival Quận 3 có tài xế"),
    ("/thue-xe-carnival-tu-lai-tan-binh.html", "Tự lái", "Thuê xe Carnival tự lái Tân Bình"),
    ("/thue-xe-carnival-tu-lai-quan-10.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 10"),
 ],
 guides=[("thue-xe-di-chua-dau-nam-tphcm", "Thuê xe đi chùa đầu năm TP.HCM"), G_TET[1], G_TET[2]],
),
# ======================================================================= QUẬN 4
page("thue-xe-carnival-tu-lai-quan-4", "Quận 4", "Quận&nbsp;4",
 seo_title="Thuê Xe Carnival Tự Lái Tết Quận 4 | Giao Xe Tận Nơi",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Quận 4: giao xe tận chung cư Khánh Hội, Bến Vân Đồn. 3tr/ngày combo 10 ngày, cọc sớm giá tốt. Gọi 090.6868.764.",
 image="ngoai-that-nghieng-01", alt="Kia Carnival tự lái cửa trượt hai bên, giao cho khách Quận 4 dịp Tết",
 lede="Quận 4 nhỏ nhưng nằm giữa Quận 1, Quận 7 và đường ra miền Tây. Thuê Carnival tự lái Tết, nhận xe ngay sảnh chung cư ven kênh, đi về quê hay đi biển đều thuận đường.",
 intro="""
      <h2>Đặc điểm khách thuê tự lái Tết ở Quận 4</h2>
      <p>Quận 4 có mật độ chung cư cao dọc Bến Vân Đồn, Hoàng Diệu, Nguyễn Tất Thành, xen giữa là các khu dân cư lâu đời với hẻm nhỏ. Phần lớn khách thuê tự lái Tết ở đây là gia đình trẻ sống trong căn hộ, có quê ở miền Tây hoặc miền Trung, muốn tự lái để chủ động giờ đi – giờ về thay vì canh vé xe khách.</p>
      <p>Lợi thế của Quận 4 là vị trí “ba mặt sông”: qua cầu Khánh Hội, cầu Ông Lãnh là vào Quận 1 và Võ Văn Kiệt; xuống Nguyễn Tất Thành – Khánh Hội là sang Quận 7. Từ đây ra cả hai hướng chính của mùa Tết — cao tốc miền Tây và cao tốc Long Thành — đều không phải xuyên qua trung tâm.</p>
      <h2>Giao xe tận sảnh chung cư</h2>
      <p>Chúng tôi giao xe tại sảnh các tòa căn hộ hoặc nhà riêng trên đường lớn ở Quận 4. Khu vực quanh Tôn Đản, Xóm Chiếu, Vĩnh Khánh có hẻm hẹp và đông xe máy, nên hẹn giao xe ở Hoàng Diệu, Khánh Hội hoặc Bến Vân Đồn. Báo trước nếu bạn muốn giữ xe trong hầm chung cư để nhân viên kiểm tra giới hạn chiều cao lối vào hầm.</p>
""",
 more="""
      <h2>Lưu ý khi tự lái quanh Quận 4 ngày Tết</h2>
      <ul>
        <li><strong>Cầu Khánh Hội, cầu Ông Lãnh, cầu Calmette</strong> là các điểm nghẽn giờ tan tầm; ngày giáp Tết nên đi trước 7h hoặc sau 20h.</li>
        <li><strong>Phố ẩm thực Vĩnh Khánh</strong> rất đông về đêm, không đỗ ô tô dọc đường; nếu đưa cả nhà đi ăn, gửi xe ở bãi gần đó.</li>
        <li><strong>Đêm giao thừa:</strong> các tuyến ven sông Sài Gòn và khu bến Nhà Rồng thường phân luồng, tính trước lộ trình về nhà.</li>
        <li><strong>Đi Quận 7, Nhà Bè:</strong> theo Nguyễn Tất Thành – Khánh Hội – Nguyễn Hữu Thọ thay vì Huỳnh Tấn Phát giờ cao điểm.</li>
      </ul>
      <h2>Lịch tự lái Tết gợi ý cho gia đình Quận 4</h2>
      <p><strong>Về quê miền Tây:</strong> từ Quận 4 qua cầu Ông Lãnh ra Võ Văn Kiệt, chạy thẳng vào cao tốc TP.HCM – Trung Lương; về Tiền Giang, Bến Tre chỉ khoảng 1,5–2 giờ nếu đi sớm. Combo 10 ngày cho bạn ở quê trọn những ngày Tết mà không phải đặt vé hai chiều.</p>
      <p><strong>Đi biển đầu năm:</strong> mùng 2 đi Vũng Tàu qua hầm Thủ Thiêm và cao tốc Long Thành; nên về trước 14h để tránh dòng xe về thành phố. Tham khảo <a href="/blog/thue-xe-tu-lai-di-vung-tau.html">tự lái đi Vũng Tàu</a>.</p>
      <p><strong>Đi chơi gần:</strong> nếu không về quê, cả nhà có thể đi Cần Giờ, Long An hoặc các điểm trong <a href="/blog/di-choi-tet-gan-sai-gon.html">danh sách đi chơi Tết gần Sài Gòn</a>, đi về trong ngày.</p>
      <h2>Chuẩn bị gì trước ngày nhận xe</h2>
      <p>Chuẩn bị CCCD gắn chip và GPLX hạng B bản gốc của người đứng tên hợp đồng, tiền cọc hoặc giấy tờ thế chấp. Khi nhận xe, đi một vòng quanh xe chụp ảnh bốn góc, kiểm tra lốp dự phòng, mức nhiên liệu và số km trên đồng hồ, thử cửa trượt điện và điều hòa hàng ghế sau. Lưu số hotline vào điện thoại của cả hai người lái để gọi khi cần hỗ trợ dọc đường. Trả xe đúng giờ ghi trong hợp đồng, nếu muốn kéo dài hãy báo sớm vì xe Tết thường đã có lịch nối tiếp.</p>
      <p>Lần đầu lái xe 7 chỗ dài hơn 5m? Hãy chạy thử quanh khu vực rộng trước khi vào hẻm, và đọc <a href="/blog/kinh-nghiem-thue-xe-tu-lai-tranh-mat-coc.html">5 lưu ý tránh mất cọc</a>. Muốn có người lái, liên hệ gói có tài xế — dịp Tết báo giá theo hành trình.</p>
""",
 routes=[
    ("Tiền Giang, Bến Tre", "Cầu Ông Lãnh → Võ Văn Kiệt → cao tốc Trung Lương", "<a href=\"/blog/kinh-nghiem-thue-xe-di-ben-tre.html\">Về quê / 1–2 ngày</a>"),
    ("Vũng Tàu", "Võ Văn Kiệt → hầm Thủ Thiêm → cao tốc Long Thành", "<a href=\"/blog/thue-xe-tu-lai-di-vung-tau.html\">1 ngày</a>"),
    ("Cần Giờ", "Quận 7 → Nhà Bè → phà Bình Khánh", "<a href=\"/blog/thue-xe-di-can-gio.html\">Đi về trong ngày</a>"),
    ("Cần Thơ, miền Tây", "Cao tốc Trung Lương – Mỹ Thuận – Cần Thơ", "<a href=\"/blog/thue-xe-tu-lai-di-mien-tay.html\">2–5 ngày</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận chung cư ở Quận 4 không?", "Có. Giao tận sảnh chung cư hoặc nhà riêng trên đường lớn ở Quận 4; khu hẻm hẹp thì hẹn tại Hoàng Diệu, Khánh Hội hoặc Bến Vân Đồn."),
    ("Từ Quận 4 về miền Tây dịp Tết nên đi giờ nào?", "Nên xuất phát trước 5h sáng các ngày 26–28 tháng Chạp. Qua cầu Ông Lãnh ra Võ Văn Kiệt rồi vào cao tốc Trung Lương là nhanh nhất."),
    ("Xe Carnival có vào được hầm chung cư không?", "Carnival cao khoảng 1,77m nên vào được phần lớn hầm chung cư. Hãy kiểm tra biển giới hạn chiều cao ở lối vào trước khi chạy xuống."),
 ],
 nearby=[
    ("/thue-xe-carnival-tu-lai-quan-7.html", "Tự lái", "Thuê xe Carnival tự lái Quận 7"),
    ("/thue-xe-carnival-tu-lai-quan-1.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 1"),
    ("/thue-xe-carnival-tu-lai-quan-8.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 8"),
 ],
 guides=[("di-choi-tet-gan-sai-gon", "Đi chơi Tết gần Sài Gòn"), G_TET[0], ("kinh-nghiem-thue-xe-tu-lai-tranh-mat-coc", "5 lưu ý tránh mất cọc khi thuê xe tự lái")],
),
# ======================================================================= QUẬN 5
page("thue-xe-carnival-tu-lai-quan-5", "Quận 5", "Quận&nbsp;5",
 seo_title="Thuê Xe Carnival Tự Lái Tết Quận 5 | Chợ Lớn, Về Miền Tây",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Quận 5, Chợ Lớn: giao xe tận nhà, ra Võ Văn Kiệt về miền Tây nhanh. 3tr/ngày combo 10 ngày. Gọi 090.6868.764.",
 image="noi-that-khoang-cabin-01", alt="Khoang hành lý và ba hàng ghế Kia Carnival tự lái cho gia đình Quận 5 đi Tết",
 lede="Quận 5 – Chợ Lớn đón Tết với nhịp riêng: đi lễ chùa, thăm họ hàng, về quê miền Tây. Thuê Carnival 7–8 chỗ tự lái để cả đại gia đình đi chung một xe, ra Võ Văn Kiệt là vào thẳng cao tốc.",
 intro="""
      <h2>Tết ở Chợ Lớn và nhu cầu xe 7 chỗ</h2>
      <p>Quận 5 là khu Chợ Lớn với nhiều gia đình người Hoa và các gia đình buôn bán lâu đời. Tết ở đây thường bận rộn tới tận chiều 30, sau đó là những ngày đi lễ chùa, hội quán, thăm họ hàng ở nhiều quận và về quê bên ngoại ở miền Tây. Đây đúng là kiểu lịch cần một chiếc xe rộng, đi nhiều điểm trong ngày và chở được người lớn tuổi.</p>
      <p>Carnival có cửa trượt điện, bậc lên xuống thấp và hàng ghế 2 dạng ghế thương gia, nên ông bà lên xuống dễ hơn nhiều so với xe gầm cao. Cốp sau chứa được hộp quà, giỏ Tết và vali, kể cả khi đi đủ 7 người.</p>
      <h2>Giao xe tận nhà ở Quận 5</h2>
      <p>Xe đi từ 2B Bàu Bàng qua Lý Thường Kiệt hoặc Ba Tháng Hai, vào Quận 5 khoảng 20–25 phút. Nhiều tuyến trong khu Chợ Lớn đông hàng quán và xe giao hàng, nên hẹn giao xe ở trục lớn như Trần Hưng Đạo, An Dương Vương, Nguyễn Văn Cừ hoặc Hùng Vương. Nếu nhà bạn trong hẻm, nhân viên sẽ gọi trước để hẹn điểm đỗ thuận nhất.</p>
""",
 more="""
      <h2>Đi lễ đầu năm quanh Chợ Lớn</h2>
      <p>Những ngày đầu năm và dịp rằm tháng Giêng (thứ Bảy 20/2/2027), khu vực chùa Bà Thiên Hậu trên Nguyễn Trãi và các hội quán quanh Chợ Lớn rất đông. Nếu đi bằng ô tô: cho người lớn tuổi xuống ở đầu đường, rồi gửi xe ở bãi xa hơn một chút; tránh dừng đỗ dọc Nguyễn Trãi vì đường một chiều, lưu lượng lớn. Xem thêm gợi ý <a href="/blog/thue-xe-di-chua-dau-nam-tphcm.html">đi chùa đầu năm ở TP.HCM</a>.</p>
      <h2>Lưu ý khi tự lái ở Quận 5</h2>
      <ul>
        <li><strong>Đường một chiều:</strong> Nguyễn Trãi, Trần Hưng Đạo (một số đoạn), Châu Văn Liêm… đi sai chiều rất dễ bị phạt; dùng dẫn đường chế độ ô tô.</li>
        <li><strong>Khu bệnh viện</strong> (Chợ Rẫy, Hùng Vương, Nguyễn Tri Phương) luôn đông; đi qua vào giờ thấp điểm.</li>
        <li><strong>Hàng hóa ngày Tết:</strong> nếu dùng xe chở hàng Tết cho cửa hàng, không chất quá tải và lót bạt khoang sau; xe chở người, không chở hàng cồng kềnh.</li>
        <li><strong>Đỗ xe:</strong> ưu tiên bãi giữ xe có bảo vệ; ban đêm không để đồ có giá trị trong xe.</li>
      </ul>
      <h2>Về quê miền Tây từ Quận 5</h2>
      <p>Quận 5 là một trong những điểm xuất phát thuận nhất về miền Tây: ra Võ Văn Kiệt là chạy thẳng tới cao tốc TP.HCM – Trung Lương, nối Mỹ Thuận – Cần Thơ. Về Vĩnh Long, Sa Đéc, Cần Thơ, Sóc Trăng đều có thể đi trong ngày. Năm nay nhiều gia đình kết hợp ghé <a href="/blog/thue-xe-di-lang-hoa-sa-dec.html">làng hoa Sa Đéc</a> trước Tết rồi về quê luôn.</p>
      <p>Một lịch Tết quen thuộc của các gia đình Quận 5: nhận xe 23 tháng Chạp để đi chợ Bình Tây, chợ An Đông sắm đồ; chiều 30 cúng tất niên ở nhà; mùng 1 đi lễ chùa, hội quán quanh Chợ Lớn; mùng 2 về quê ngoại miền Tây, ở lại đến mùng 3 rồi về trả xe. Với combo 10 ngày, bạn không phải gọi nhiều chuyến xe lẻ đúng lúc giá cước tăng mạnh nhất năm.</p>
      <p>Hành trình dài có người lớn tuổi, cứ 2 giờ nên dừng nghỉ 15 phút ở trạm dừng chân; chuẩn bị gối cổ và chăn mỏng vì điều hòa ở hàng ghế sau khá mát. Muốn có tài xế để cả nhà cùng nghỉ ngơi, chúng tôi báo giá gói có tài xế Tết theo hành trình — xem thêm <a href="/thue-xe-7-cho-di-mien-tay.html">thuê xe 7 chỗ đi miền Tây</a>.</p>
""",
 routes=[
    ("Vĩnh Long, Sa Đéc", "Võ Văn Kiệt → cao tốc → cầu Mỹ Thuận", "<a href=\"/blog/thue-xe-di-lang-hoa-sa-dec.html\">Làng hoa Tết, 1–2 ngày</a>"),
    ("Cần Thơ, Sóc Trăng", "Cao tốc Trung Lương – Mỹ Thuận – Cần Thơ", "<a href=\"/blog/kinh-nghiem-thue-xe-di-soc-trang.html\">2–4 ngày</a>"),
    ("Châu Đốc, An Giang", "Cao tốc → Cần Thơ → QL91", "<a href=\"/blog/kinh-nghiem-thue-xe-di-chau-doc-an-giang.html\">Đi lễ đầu năm, 2–3 ngày</a>"),
    ("Vũng Tàu", "Võ Văn Kiệt → hầm Thủ Thiêm → cao tốc Long Thành", "<a href=\"/blog/thue-xe-tu-lai-di-vung-tau.html\">1 ngày</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận nhà ở Quận 5 không?", "Có. Giao tận nhà hoặc hẹn ở trục lớn như Trần Hưng Đạo, An Dương Vương, Nguyễn Văn Cừ, Hùng Vương nếu nhà trong hẻm đông xe."),
    ("Xe Carnival có tiện cho người lớn tuổi không?", "Có. Cửa trượt điện, bậc lên xuống thấp và ghế thương gia hàng 2 giúp người lớn tuổi lên xuống và ngồi đường dài thoải mái."),
    ("Đi Châu Đốc viếng Bà dịp đầu năm nên tự lái hay có tài xế?", "Đường khoảng 250km mỗi chiều, rất đông dịp đầu năm. Nếu chỉ có một người lái, nên chọn gói có tài xế hoặc đi 2–3 ngày, nghỉ đêm ở Châu Đốc."),
 ],
 nearby=[
    ("/thue-xe-carnival-tu-lai-quan-10.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 10"),
    ("/thue-xe-carnival-tu-lai-quan-6.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 6"),
    ("/thue-xe-carnival-tu-lai-binh-tan.html", "Tự lái", "Thuê xe Carnival tự lái Bình Tân"),
 ],
 guides=[("thue-xe-di-lang-hoa-sa-dec", "Thuê xe đi làng hoa Sa Đéc"), G_TET[1], G_TET[0]],
),
]
