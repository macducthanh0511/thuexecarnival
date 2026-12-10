import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tet_quan_common import G_TET  # noqa: E402
from tet_quan_2026_12_10_a import page  # noqa: E402

DATE = "2026-12-10"

PAGES = [
# ======================================================================= TÂN PHÚ
page("thue-xe-carnival-tu-lai-tan-phu", "Tân Phú", "Tân&nbsp;Phú",
 seo_title="Thuê Xe Carnival Tự Lái Tết Tân Phú | Giao Xe Tận Nhà",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Tân Phú: sát trụ sở Tân Bình, giao xe nhanh. 3.000.000đ/ngày combo 10 ngày, cọc sớm giá tốt. Gọi 090.6868.764.",
 image="ngoai-that-goc-34-01", alt="Kia Carnival tự lái giao cho gia đình Tân Phú dịp Tết",
 lede="Tân Phú giáp Tân Bình, xe Carnival tới chỉ sau vài phút. Thuê tự lái Tết 2027 để cả nhà về quê, đi lễ Tây Ninh hay đi biển đầu năm, giao xe tận nhà kể cả sáng sớm.",
 intro="""
      <h2>Tân Phú: đông dân, nhiều gia đình về quê ăn Tết</h2>
      <p>Tân Phú là một trong những quận đông dân nhất thành phố, nhiều gia đình trẻ, công nhân và tiểu thương có quê ở miền Tây, miền Trung, Tây Ninh. Mỗi năm, vé xe khách Tết hết sớm, giá xe ghép tăng mạnh — nên ngày càng nhiều khách Tân Phú chọn thuê một chiếc Carnival tự lái, gom cả nhà và đồ đạc về quê trong một chuyến.</p>
      <p>Vì giáp Tân Bình, nơi đặt trụ sở 2B Bàu Bàng, giao xe cho khách Tân Phú rất nhanh qua Âu Cơ, Lũy Bán Bích hoặc Trường Chinh. Nhiều khách nhận xe tối hôm trước, sáng sớm hôm sau xuất phát luôn để né kẹt cửa ngõ.</p>
      <h2>Giao và nhận xe ở Tân Phú</h2>
      <p>Tân Phú có rất nhiều hẻm nhỏ quanh Tân Kỳ Tân Quý, Lũy Bán Bích, Thoại Ngọc Hầu, Gò Dầu. Carnival dài hơn 5m, nên hẹn điểm giao ở đường lớn: Âu Cơ, Lũy Bán Bích, Tân Kỳ Tân Quý, Lê Trọng Tấn, Trường Chinh hoặc sảnh các khu căn hộ như khu Celadon gần Aeon Mall Tân Phú. Bạn cũng có thể ghé thẳng trụ sở ở Tân Bình để nhận xe.</p>
""",
 more="""
      <h2>Lưu ý khi tự lái quanh Tân Phú</h2>
      <ul>
        <li><strong>Lũy Bán Bích, Âu Cơ, Tân Kỳ Tân Quý</strong> kẹt giờ tan tầm, nhất là những ngày công nhân nghỉ Tết (khoảng 25–27 tháng Chạp).</li>
        <li><strong>Trường Chinh</strong> là trục ra Quốc lộ 22 và An Sương; đi Tây Ninh, Củ Chi nên vào Trường Chinh sớm.</li>
        <li><strong>Đỗ xe:</strong> hạn chế đỗ trong hẻm vì dễ chắn lối đi; dùng bãi giữ xe hoặc hầm chung cư.</li>
        <li><strong>Đi miền Tây:</strong> theo Tân Kỳ Tân Quý → Bình Tân → Quốc lộ 1 hoặc ra Võ Văn Kiệt vào cao tốc Trung Lương.</li>
      </ul>
      <h2>Lịch Tết gợi ý cho gia đình Tân Phú</h2>
      <p><strong>Về quê miền Tây:</strong> nhận xe 23 tháng Chạp, sắm Tết ở chợ Tân Hương, chợ Sơn Kỳ; sáng sớm 27 về quê; mùng 3 trở lại thành phố. Combo 10 ngày vừa khít, không cần đặt vé xe khách hai chiều.</p>
      <p><strong>Đi lễ đầu năm:</strong> mùng 2 đi Tây Ninh viếng núi Bà Đen, Tòa Thánh qua Quốc lộ 22, khoảng 200km đi về. Xem <a href="/blog/thue-xe-tu-lai-di-tay-ninh-nui-ba-den.html">tự lái đi Tây Ninh trong ngày</a>.</p>
      <p><strong>Đi biển:</strong> mùng 3–4 đi Vũng Tàu hoặc Long Hải; đi trước 6h, về trước 14h để tránh dòng xe trở lại thành phố. Tham khảo <a href="/blog/thue-xe-tu-lai-di-vung-tau.html">tự lái đi Vũng Tàu</a>.</p>
      <h2>Chia chi phí khi nhiều gia đình đi chung</h2>
      <p>Hai gia đình nhỏ cùng quê thường thuê chung một Carnival: 7–8 chỗ, chia đôi tiền thuê, xăng và phí đường, rẻ hơn đáng kể so với hai vé xe khách cho mỗi người ngày Tết. Hãy thống nhất trước ai đứng tên hợp đồng (người chịu trách nhiệm cọc), ai lái chặng nào; người lái phụ cũng cần GPLX hạng B. Đọc thêm <a href="/blog/chi-phi-thue-xe-carnival-tu-lai.html">chi phí thuê xe Carnival tự lái</a> để tính tổng chi phí chuyến đi.</p>
      <h2>Nhận và trả xe: những điều nên làm</h2>
      <p>Khi nhận xe, đi một vòng chụp ảnh bốn góc, kiểm tra lốp, mức nhiên liệu, số km và thử điều hòa hàng ghế sau. Lưu số hotline vào điện thoại của cả hai người lái. Trước khi trả, đổ lại nhiên liệu theo mức lúc nhận, dọn rác trong xe và trả đúng giờ: xe Tết thường có lịch nối tiếp, trả trễ có thể ảnh hưởng khách sau và phát sinh phí theo hợp đồng.</p>
      <p>Lần đầu tự lái xe 7 chỗ? Đọc <a href="/blog/lan-dau-thue-xe-tu-lai.html">quy trình 6 bước</a>. Cần có người lái, chọn gói có tài xế dịp Tết, báo giá theo hành trình.</p>
""",
 routes=[
    ("Tây Ninh, núi Bà Đen", "Trường Chinh → Quốc lộ 22", "<a href=\"/blog/kinh-nghiem-thue-xe-di-tay-ninh.html\">Đi lễ đầu năm, 1 ngày</a>"),
    ("Mỹ Tho, Cần Thơ", "Bình Tân → cao tốc Trung Lương", "<a href=\"/blog/thue-xe-tu-lai-di-mien-tay.html\">Về quê 2–5 ngày</a>"),
    ("Vũng Tàu", "Võ Văn Kiệt → hầm Thủ Thiêm → cao tốc Long Thành", "<a href=\"/blog/thue-xe-tu-lai-di-vung-tau.html\">1 ngày</a>"),
    ("Phan Thiết", "Cao tốc Long Thành – Dầu Giây – Phan Thiết", "<a href=\"/blog/thue-xe-carnival-tu-lai-di-phan-thiet.html\">2 ngày</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận nhà ở Tân Phú không?", "Có. Tân Phú giáp trụ sở Tân Bình nên giao xe nhanh; hẻm nhỏ thì hẹn ở Âu Cơ, Lũy Bán Bích, Tân Kỳ Tân Quý hoặc Trường Chinh."),
    ("Hai gia đình thuê chung một xe về quê được không?", "Được. Một người đứng tên hợp đồng và chịu trách nhiệm cọc; người lái thay phiên cũng cần GPLX hạng B và ghi trong hợp đồng."),
    ("Nhận xe tối hôm trước để sáng sớm đi được không?", "Được. Hẹn giờ nhận xe buổi tối, ghi rõ trong hợp đồng; thời gian thuê tính từ giờ nhận xe thực tế."),
 ],
 nearby=[
    ("/thue-xe-carnival-tu-lai-tan-binh.html", "Tự lái", "Thuê xe Carnival tự lái Tân Bình"),
    ("/thue-xe-carnival-tu-lai-binh-tan.html", "Tự lái", "Thuê xe Carnival tự lái Bình Tân"),
    ("/thue-xe-carnival-tu-lai-quan-11.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 11"),
 ],
 guides=[("chi-phi-thue-xe-carnival-tu-lai", "Chi phí thuê xe Carnival tự lái"), G_TET[1], G_TET[0]],
),
# ======================================================================= BÌNH CHÁNH
page("thue-xe-carnival-tu-lai-binh-chanh", "Bình Chánh", "Bình&nbsp;Chánh",
 seo_title="Thuê Xe Carnival Tự Lái Tết Bình Chánh | Sát Cao Tốc",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Bình Chánh: giao xe tận nhà, sát cao tốc Trung Lương về miền Tây. 3tr/ngày combo 10 ngày. Gọi 090.6868.764.",
 image="ngoai-that-nghieng-01", alt="Kia Carnival tự lái chở gia đình Bình Chánh về quê miền Tây ăn Tết",
 lede="Ở Bình Chánh, đầu cao tốc TP.HCM – Trung Lương nằm ngay cạnh nhà. Thuê Carnival tự lái Tết 2027 để cả nhà về quê miền Tây nhanh nhất, không phải chen qua nội đô.",
 intro="""
      <h2>Bình Chánh: điểm xuất phát lý tưởng về miền Tây</h2>
      <p>Bình Chánh trải dài từ khu Trung Sơn, Bình Hưng giáp Quận 8 xuống Tân Kiên, Tân Túc, Vĩnh Lộc, An Phú Tây. Cao tốc TP.HCM – Trung Lương bắt đầu ngay tại địa bàn, Quốc lộ 1 và Nguyễn Văn Linh chạy ngang. Nghĩa là khách Bình Chánh lên cao tốc về Tiền Giang, Bến Tre, Vĩnh Long, Cần Thơ nhanh hơn hẳn các quận trung tâm — lợi thế rất lớn trong những ngày cửa ngõ kẹt cứng.</p>
      <p>Nhiều gia đình ở Bình Chánh là người từ miền Tây lên làm ăn, có cha mẹ, ông bà ở quê. Tết là dịp cả nhà về đủ, thường kèm quà, đồ dùng, thậm chí cây kiểng. Carnival 7–8 chỗ có cốp sau rộng, gập hàng ghế 3 khi cần thêm chỗ để đồ.</p>
      <h2>Giao xe tận nơi ở Bình Chánh</h2>
      <p>Chúng tôi giao xe tận nhà ở các khu dân cư Bình Chánh. Vì địa bàn rộng, khi đặt hãy gửi định vị để nhân viên tính giờ giao phù hợp; khu Trung Sơn, Bình Hưng, Phong Phú gần trung tâm thì giao nhanh, các xã xa hơn nên hẹn giờ sớm. Đường trong khu dân cư nhỏ thì hẹn ở Quốc lộ 1, Nguyễn Văn Linh, Quốc lộ 50, Tỉnh lộ 10 hoặc Vĩnh Lộc.</p>
""",
 more="""
      <h2>Lưu ý khi tự lái từ Bình Chánh dịp Tết</h2>
      <ul>
        <li><strong>Nút giao đầu cao tốc Trung Lương</strong> rất đông các ngày 26–29 tháng Chạp; xuất phát trước 5h là cách hiệu quả nhất để đi suôn sẻ.</li>
        <li><strong>Quốc lộ 1 qua Bình Chánh – Bến Lức</strong> nhiều xe tải, xe khách; giữ khoảng cách và không vượt ẩu.</li>
        <li><strong>Nguyễn Văn Linh</strong> nhiều container ra vào cảng; chú ý điểm mù khi chuyển làn.</li>
        <li><strong>Đường làng, đường đê nhỏ</strong> ở quê: Carnival rộng gần 2m, hỏi người nhà đường vào nhà trước, tránh đường đất mềm sau mưa.</li>
      </ul>
      <h2>Lịch về quê miền Tây 10 ngày</h2>
      <p>Nhận xe 23 tháng Chạp, dùng 2–3 ngày đầu sắm Tết ở thành phố; sáng 27 về quê, ở lại hết mùng 2; mùng 3 về lại Bình Chánh trả xe. Nếu quê ở Cà Mau, Bạc Liêu, Rạch Giá — chặng 250–350km — nên có hai người lái và nghỉ giữa đường ở Cần Thơ. Muốn ở quê lâu hơn, báo khi đặt cọc để kéo dài hợp đồng với giá thuê dài ngày tốt hơn.</p>
      <p>Đi lễ đầu năm ở miền Tây cũng là lịch quen thuộc: viếng Bà Chúa Xứ Núi Sam ở Châu Đốc, đi chợ nổi Cái Răng ở Cần Thơ. Xem <a href="/blog/kinh-nghiem-thue-xe-di-chau-doc-an-giang.html">kinh nghiệm đi Châu Đốc, An Giang</a> và <a href="/blog/thue-xe-tu-lai-di-mien-tay.html">tự lái đi miền Tây</a>.</p>
      <h2>Đi chơi gần nếu ở lại thành phố</h2>
      <p>Không về quê, gia đình Bình Chánh vẫn có nhiều lựa chọn gần: Long An, Mỹ Tho, cồn Thới Sơn đi về trong ngày; Vũng Tàu qua Nguyễn Văn Linh – cầu Phú Mỹ – cao tốc Long Thành khoảng 2 giờ. Xem thêm <a href="/blog/di-choi-tet-gan-sai-gon.html">gợi ý đi chơi Tết gần Sài Gòn</a>.</p>
      <p>Khi nhận xe, chụp ảnh bốn góc, đồng hồ km và mức nhiên liệu; trả xe đúng giờ hợp đồng. Muốn có người lái để cả nhà nghỉ ngơi trên đường dài, chọn gói có tài xế dịp Tết — xem <a href="/thue-xe-7-cho-di-mien-tay.html">bảng giá thuê xe đi miền Tây</a>.</p>
""",
 routes=[
    ("Mỹ Tho, Bến Tre", "Cao tốc Trung Lương (đầu tuyến tại Bình Chánh)", "<a href=\"/blog/thue-xe-di-my-tho.html\">Khoảng 1 giờ nếu đi sớm</a>"),
    ("Cần Thơ, Sóc Trăng", "Cao tốc Trung Lương – Mỹ Thuận – Cần Thơ", "<a href=\"/blog/kinh-nghiem-thue-xe-di-soc-trang.html\">2–5 ngày</a>"),
    ("Cà Mau, Bạc Liêu", "Cao tốc → Cần Thơ → QL1", "<a href=\"/blog/kinh-nghiem-thue-xe-di-bac-lieu-ca-mau.html\">Nên 2 người lái</a>"),
    ("Châu Đốc", "Cao tốc → Cần Thơ → QL91", "<a href=\"/blog/kinh-nghiem-thue-xe-di-chau-doc-an-giang.html\">Đi lễ đầu năm, 2–3 ngày</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận nhà ở Bình Chánh không?", "Có. Gửi định vị khi đặt để hẹn giờ giao phù hợp; đường nhỏ thì hẹn ở Quốc lộ 1, Nguyễn Văn Linh, Quốc lộ 50 hoặc Tỉnh lộ 10."),
    ("Từ Bình Chánh về Cần Thơ dịp Tết mất bao lâu?", "Đi trước 5h sáng qua cao tốc Trung Lương – Mỹ Thuận – Cần Thơ khoảng 2,5–3 giờ. Giờ cao điểm 26–28 tháng Chạp có thể lâu hơn nhiều."),
    ("Chở thêm đồ về quê thì xe có đủ chỗ không?", "Đi 5–6 người có thể gập một phần hàng ghế 3 để tăng chỗ để đồ. Không chở hàng cồng kềnh, quá tải hay hàng dễ làm bẩn nội thất."),
 ],
 nearby=[
    ("/thue-xe-carnival-tu-lai-binh-tan.html", "Tự lái", "Thuê xe Carnival tự lái Bình Tân"),
    ("/thue-xe-carnival-tu-lai-quan-8.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 8"),
    ("/thue-xe-carnival-tu-lai-nha-be.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Nhà Bè"),
 ],
 guides=[("thue-xe-tu-lai-di-mien-tay", "Thuê xe Carnival tự lái đi miền Tây"), G_TET[1], G_TET[0]],
),
# ======================================================================= HÓC MÔN
page("thue-xe-carnival-tu-lai-hoc-mon", "Hóc Môn", "Hóc&nbsp;Môn",
 seo_title="Thuê Xe Carnival Tự Lái Tết Hóc Môn | Đi Tây Ninh, Về Quê",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Hóc Môn: giao xe tận nhà, ra QL22 đi Tây Ninh nhanh. 3tr/ngày combo 10 ngày, cọc sớm giá tốt. Gọi 090.6868.764.",
 image="ngoai-that-goc-34-04", alt="Kia Carnival tự lái giao cho gia đình Hóc Môn đi lễ đầu năm",
 lede="Hóc Môn nằm trên trục Quốc lộ 22 đi Tây Ninh, sát ngã tư An Sương. Thuê Carnival tự lái Tết 2027 để đi lễ núi Bà, về quê hay đi chơi xa, giao xe tận nhà.",
 intro="""
      <h2>Hóc Môn: ven đô, đi đâu cũng thuận</h2>
      <p>Hóc Môn là vùng ven phía tây bắc thành phố, các khu dân cư quanh Bà Điểm, Xuân Thới Sơn, Tân Xuân, Trung Chánh, Đông Thạnh phát triển nhanh. Nhiều gia đình sống nhiều thế hệ trong nhà vườn, Tết là dịp con cháu tụ về đông đủ, rồi cả nhà cùng đi lễ đầu năm và thăm họ hàng. Một chiếc Carnival 7–8 chỗ thay được hai xe nhỏ, cả nhà đi chung vui hơn.</p>
      <p>Quốc lộ 22 chạy qua Hóc Môn nối thẳng Củ Chi – Trảng Bàng – Tây Ninh; ngã tư An Sương nối Quốc lộ 1 đi miền Đông và miền Tây. Khách Hóc Môn ra khỏi thành phố mà không phải đi qua trung tâm — rất có lợi những ngày cận Tết.</p>
      <h2>Giao xe tận nơi ở Hóc Môn</h2>
      <p>Xe đi từ 2B Bàu Bàng (Tân Bình) theo Trường Chinh ra Quốc lộ 22. Chúng tôi giao tận nhà; vì nhiều nhà vườn nằm trong đường làng nhỏ, khi đặt hãy gửi định vị và hẹn điểm giao ở đường lớn: Quốc lộ 22, Phan Văn Hớn, Nguyễn Ảnh Thủ, Lê Thị Hà, Đặng Thúc Vịnh hoặc Tô Ký. Nhận xe sớm buổi sáng hoặc từ tối hôm trước đều có thể sắp xếp.</p>
""",
 more="""
      <h2>Đi lễ núi Bà Đen, Tòa Thánh Tây Ninh đầu năm</h2>
      <p>Từ Hóc Môn đi Tây Ninh chỉ khoảng 70–80km theo Quốc lộ 22, đi về trong ngày rất nhẹ nhàng. Mùng 1 – mùng 4 và rằm tháng Giêng (thứ Bảy 20/2/2027), khu núi Bà Đen rất đông: xuất phát trước 6h, mua vé cáp treo sớm, về trước 15h để tránh dòng xe trở lại thành phố. Xem <a href="/blog/thue-xe-tu-lai-di-tay-ninh-nui-ba-den.html">tự lái đi Tây Ninh, núi Bà Đen</a> và <a href="/blog/kinh-nghiem-thue-xe-di-tay-ninh.html">kinh nghiệm thuê xe đi Tây Ninh</a>.</p>
      <h2>Lưu ý khi tự lái từ Hóc Môn</h2>
      <ul>
        <li><strong>Ngã tư An Sương, Quốc lộ 22</strong> kẹt nặng các ngày 25–28 tháng Chạp và chiều mùng 4–6; đi sớm hoặc tối muộn.</li>
        <li><strong>Đường làng nhỏ:</strong> Carnival dài hơn 5m, rộng gần 2m; hạn chế vào đường đất hẹp, đỗ ở đường lớn khi cần.</li>
        <li><strong>Xe tải, xe container</strong> trên Quốc lộ 22 và Quốc lộ 1 nhiều; giữ khoảng cách, không vượt ở khúc cua.</li>
        <li><strong>Đêm giao thừa:</strong> nhiều người uống rượu bia; nếu đi chúc Tết, phân công một người không uống để lái.</li>
      </ul>
      <h2>Lịch Tết gợi ý cho gia đình Hóc Môn</h2>
      <p><strong>Ở nhà ăn Tết, đi lễ, đi chơi:</strong> mùng 1 đi chúc Tết họ hàng quanh Hóc Môn – Củ Chi, mùng 2 đi Tây Ninh, mùng 3 đi Vũng Tàu hoặc Long Hải, mùng 4 nghỉ ngơi rồi trả xe. Thuê xe theo ngày thường vẫn được, nhưng combo 10 ngày Tết giúp giữ chắc xe cho cả kỳ nghỉ.</p>
      <p><strong>Về quê miền Trung:</strong> theo Quốc lộ 1 ra Dầu Giây rồi nối cao tốc Bắc – Nam phía Đông; cần hai người lái, nghỉ đêm dọc đường. Đọc <a href="/blog/thue-xe-ve-que-tet-mien-trung.html">thuê xe về quê Tết miền Trung</a>.</p>
      <p><strong>Đón người thân ở sân bay:</strong> từ Hóc Môn ra sân bay Tân Sơn Nhất qua Trường Chinh khoảng 30–45 phút; ngày cận Tết nên đi sớm hơn 1 giờ so với giờ hạ cánh.</p>
      <p>Lần đầu tự lái xe 7 chỗ? Đọc <a href="/blog/lan-dau-thue-xe-tu-lai.html">quy trình 6 bước</a>. Muốn có người lái, chọn gói có tài xế dịp Tết, báo giá theo hành trình.</p>
""",
 routes=[
    ("Tây Ninh, núi Bà Đen", "Quốc lộ 22 → Củ Chi → Trảng Bàng", "<a href=\"/blog/thue-xe-tu-lai-di-tay-ninh-nui-ba-den.html\">Đi về trong ngày</a>"),
    ("Củ Chi", "Quốc lộ 22 → Tỉnh lộ 15", "<a href=\"/blog/thue-xe-di-dia-dao-cu-chi.html\">Địa đạo Củ Chi, nửa ngày</a>"),
    ("Vũng Tàu, Long Hải", "QL1 → cao tốc Long Thành", "<a href=\"/blog/kinh-nghiem-thue-xe-di-long-hai-ho-tram.html\">1 ngày</a>"),
    ("Miền Trung", "QL1 → Dầu Giây → cao tốc Bắc – Nam", "<a href=\"/blog/thue-xe-ve-que-tet-mien-trung.html\">Về quê, 2 ngày đi</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận nhà ở Hóc Môn không?", "Có. Gửi định vị khi đặt; nhà trong đường làng nhỏ thì hẹn ở Quốc lộ 22, Phan Văn Hớn, Nguyễn Ảnh Thủ, Lê Thị Hà hoặc Đặng Thúc Vịnh."),
    ("Từ Hóc Môn đi núi Bà Đen dịp Tết mất bao lâu?", "Khoảng 70–80km theo Quốc lộ 22, thường 1,5–2 giờ. Mùng 1–4 rất đông, nên đi trước 6h và về trước 15h."),
    ("Chỉ thuê vài ngày Tết được không, hay bắt buộc combo 10 ngày?", "Giá Tết áp dụng theo combo 10 ngày. Nếu cần lịch khác, gọi 090.6868.764 để được tư vấn theo tình trạng xe trống."),
 ],
 nearby=[
    ("/thue-xe-carnival-tu-lai-quan-12.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 12"),
    ("/thue-xe-carnival-tu-lai-cu-chi.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Củ Chi"),
    ("/thue-xe-carnival-tu-lai-go-vap.html", "Tự lái", "Thuê xe Carnival tự lái Gò Vấp"),
 ],
 guides=[("thue-xe-tu-lai-di-tay-ninh-nui-ba-den", "Tự lái đi Tây Ninh, núi Bà Đen"), G_TET[0], G_TET[2]],
),
# ======================================================================= CỦ CHI
page("thue-xe-carnival-tu-lai-cu-chi", "Củ Chi", "Củ&nbsp;Chi",
 seo_title="Thuê Xe Carnival Tự Lái Tết Củ Chi | Giá Tết 2027",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Củ Chi: giao xe tận nơi, đi Tây Ninh, đi chơi Tết. 3tr/ngày combo 10 ngày, cọc sớm giá tốt. Gọi 090.6868.764.",
 image="ngoai-that-goc-34-03", alt="Kia Carnival tự lái cho gia đình Củ Chi đi chơi Tết",
 lede="Củ Chi rộng, nhiều nhà vườn, cách trung tâm hơn 40km. Thuê Carnival tự lái Tết 2027, giao xe tận nơi để cả nhà đi lễ, đi chúc Tết, về quê hay đón người thân ở sân bay.",
 intro="""
      <h2>Vì sao người Củ Chi cần xe riêng dịp Tết</h2>
      <p>Củ Chi là huyện ngoại thành rộng nhất thành phố, các xã nằm cách xa nhau, xe công cộng thưa. Ngày thường, mỗi nhà có xe máy là đủ; nhưng đến Tết, con cháu làm ăn xa về đông, ông bà cần đi thăm họ hàng ở nhiều xã, ra sân bay đón người thân, hay cả nhà muốn đi chơi xa — lúc đó một chiếc xe 7–8 chỗ trở nên rất cần, trong khi gọi xe công nghệ ra Củ Chi ngày Tết vừa khó vừa đắt.</p>
      <p>Thuê Carnival tự lái theo combo 10 ngày giúp gia đình chủ động cả kỳ nghỉ: đi chợ Tết, tảo mộ, đi lễ chùa, chúc Tết, đưa khách về, rồi đi chơi xa vài ngày.</p>
      <h2>Giao xe tận nơi ở Củ Chi</h2>
      <p>Xe xuất phát từ 2B Bàu Bàng (Tân Bình) theo Quốc lộ 22 lên Củ Chi. Vì đường xa, khi đặt hãy gửi định vị và hẹn giờ giao cụ thể; phí giao xe đường xa (nếu có) sẽ được báo rõ trước khi chốt. Nhà trong đường làng hẹp thì hẹn điểm giao ở Quốc lộ 22, Tỉnh lộ 8, Tỉnh lộ 15, Tỉnh lộ 2 hoặc khu trung tâm thị trấn Củ Chi.</p>
""",
 more="""
      <h2>Lưu ý khi tự lái ở Củ Chi dịp Tết</h2>
      <ul>
        <li><strong>Quốc lộ 22</strong> đông xe tải và xe khách đi Tây Ninh, Campuchia; giữ khoảng cách, không vượt ở khúc cua.</li>
        <li><strong>Đường liên xã, đường vườn</strong> nhỏ và tối về đêm; bật đèn chiếu gần, giảm tốc khi qua khu dân cư, cẩn thận trẻ em và vật nuôi.</li>
        <li><strong>Tỉnh lộ 8 qua cầu Phú Cường</strong> sang khu vực Bình Dương cũ đông giờ tan ca công nhân.</li>
        <li><strong>Chúc Tết có rượu bia:</strong> phân công một người lái không uống; vi phạm nồng độ cồn bị phạt rất nặng và ảnh hưởng hợp đồng thuê.</li>
      </ul>
      <h2>Đi chơi Tết từ Củ Chi</h2>
      <p><strong>Tây Ninh rất gần:</strong> từ Củ Chi qua Trảng Bàng tới núi Bà Đen chỉ khoảng 50–60km, đi lễ đầu năm trong buổi sáng là về kịp. Xem <a href="/blog/thue-xe-tu-lai-di-tay-ninh-nui-ba-den.html">tự lái đi núi Bà Đen</a>.</p>
      <p><strong>Ngay tại Củ Chi:</strong> khu di tích địa đạo Củ Chi, đền Bến Dược đón khách tham quan dịp Tết; dẫn người thân ở xa về đi một vòng nửa ngày. Tham khảo <a href="/blog/thue-xe-di-dia-dao-cu-chi.html">đi địa đạo Củ Chi</a>.</p>
      <p><strong>Đi biển:</strong> Vũng Tàu, Long Hải xa hơn từ Củ Chi, khoảng 3 giờ mỗi chiều; nên ngủ lại 1 đêm thay vì đi về trong ngày.</p>
      <h2>Lịch 10 ngày mẫu cho gia đình Củ Chi</h2>
      <p>Nhận xe 23 tháng Chạp: hai ngày đầu đi chợ Tết ở thị trấn Củ Chi, chở ông bà đi tảo mộ, sắm sửa. 28 tháng Chạp ra sân bay đón con cháu ở xa về. Chiều 30 cúng tất niên, mùng 1 đi chúc Tết họ hàng trong huyện, mùng 2 đi lễ núi Bà Đen, mùng 3 đưa người thân đi địa đạo rồi trả xe. Một chiếc xe gánh trọn mọi việc, không phải gọi xe hay mượn xe giữa những ngày ai cũng cần.</p>
      <h2>Đón người thân ở sân bay Tân Sơn Nhất</h2>
      <p>Từ Củ Chi ra sân bay khoảng 1–1,5 giờ tùy giờ. Ngày cận Tết sân bay rất đông, nên xuất phát sớm hơn bình thường, theo dõi giờ hạ cánh và hẹn điểm đón đúng làn. Xem <a href="/blog/diem-don-xe-san-bay-tan-son-nhat.html">điểm đón xe sân bay Tân Sơn Nhất</a>. Nếu chỉ cần đón – tiễn sân bay, gói <a href="/dua-don-san-bay.html">đưa đón sân bay có tài xế</a> có thể tiện hơn.</p>
      <p>Lần đầu thuê tự lái? Đọc <a href="/blog/dieu-kien-giay-to-thue-xe-tu-lai.html">giấy tờ cần chuẩn bị</a> và <a href="/blog/lan-dau-thue-xe-tu-lai.html">quy trình 6 bước</a>. Cần có người lái, chọn gói có tài xế dịp Tết, báo giá theo hành trình.</p>
""",
 routes=[
    ("Tây Ninh, núi Bà Đen", "Quốc lộ 22 → Trảng Bàng", "<a href=\"/blog/thue-xe-tu-lai-di-tay-ninh-nui-ba-den.html\">Nửa ngày – 1 ngày</a>"),
    ("Địa đạo Củ Chi", "Tỉnh lộ 15", "<a href=\"/blog/thue-xe-di-dia-dao-cu-chi.html\">Nửa ngày cùng người thân</a>"),
    ("Sân bay Tân Sơn Nhất", "Quốc lộ 22 → Trường Chinh", "<a href=\"/blog/diem-don-xe-san-bay-tan-son-nhat.html\">1–1,5 giờ</a>"),
    ("Vũng Tàu", "QL1 → cao tốc Long Thành", "<a href=\"/blog/thue-xe-tu-lai-di-vung-tau.html\">Nên ngủ lại 1 đêm</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận nhà ở Củ Chi không?", "Có. Gửi định vị khi đặt để hẹn giờ giao; phí giao xe đường xa (nếu có) được báo rõ trước khi chốt. Đường làng hẹp thì hẹn ở Quốc lộ 22 hoặc tỉnh lộ gần nhất."),
    ("Từ Củ Chi đi núi Bà Đen bao xa?", "Khoảng 50–60km qua Trảng Bàng, khoảng 1–1,5 giờ. Đi lễ đầu năm nên xuất phát trước 6h để tránh đông."),
    ("Thuê tự lái để đón người thân ở sân bay rồi về Củ Chi được không?", "Được. Báo giờ hạ cánh để hẹn giờ nhận xe; ngày cận Tết nên xuất phát sớm vì đường ra sân bay rất đông."),
 ],
 nearby=[
    ("/thue-xe-carnival-tu-lai-hoc-mon.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Hóc Môn"),
    ("/thue-xe-carnival-tu-lai-quan-12.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 12"),
    ("/thue-xe-tu-lai.html", "Tự lái", "Thuê xe Carnival tự lái TP.HCM"),
 ],
 guides=[("thue-xe-di-dia-dao-cu-chi", "Thuê xe đi địa đạo Củ Chi"), ("thue-xe-tu-lai-di-tay-ninh-nui-ba-den", "Tự lái đi Tây Ninh, núi Bà Đen"), G_TET[0]],
),
# ======================================================================= NHÀ BÈ
page("thue-xe-carnival-tu-lai-nha-be", "Nhà Bè", "Nhà&nbsp;Bè",
 seo_title="Thuê Xe Carnival Tự Lái Tết Nhà Bè | Combo 10 Ngày",
 desc="Thuê xe Kia Carnival tự lái Tết 2027 tại Nhà Bè: giao xe tận nhà, gần Phú Mỹ Hưng, đi Cần Giờ, Vũng Tàu thuận. 3tr/ngày combo 10 ngày. Gọi 090.6868.764.",
 image="noi-that-ghe-hang2-03", alt="Lối đi giữa hai ghế hàng 2 Kia Carnival tự lái cho gia đình Nhà Bè",
 lede="Nhà Bè nằm ngay sau Phú Mỹ Hưng, nhiều khu dân cư mới, đi Cần Giờ, Vũng Tàu hay về miền Tây đều thuận. Thuê Carnival tự lái Tết 2027, giao xe tận sảnh căn hộ.",
 intro="""
      <h2>Nhà Bè: khu dân cư mới, nhiều gia đình trẻ</h2>
      <p>Mấy năm gần đây, dọc Nguyễn Hữu Thọ, Lê Văn Lương, Huỳnh Tấn Phát mọc lên nhiều khu căn hộ và nhà phố, đón rất nhiều gia đình trẻ từ khắp nơi về sinh sống. Đến Tết, phần lớn các gia đình này về quê hoặc đón ông bà lên chơi — và một chiếc xe 7–8 chỗ trong cả kỳ nghỉ là lựa chọn hợp lý nhất cho nhà có con nhỏ.</p>
      <p>Carnival có cửa trượt điện hai bên, lối đi giữa hai ghế hàng 2 rộng, đủ chỗ cho ghế ngồi trẻ em, xe đẩy và vali. Từ Nhà Bè sang Quận 7 rồi lên cầu Phú Mỹ, vào cao tốc Long Thành đi biển; hoặc theo Nguyễn Văn Linh sang Bình Chánh vào cao tốc Trung Lương về miền Tây.</p>
      <h2>Giao xe tận nơi ở Nhà Bè</h2>
      <p>Chúng tôi giao xe tận sảnh các khu căn hộ dọc Nguyễn Hữu Thọ, Lê Văn Lương, Phạm Hữu Lầu hoặc nhà riêng ở Phước Kiển, Phước Lộc, Nhơn Đức, Phú Xuân. Đường trong khu dân cư cũ có đoạn nhỏ, nên hẹn ở trục chính. Khách gần ranh Quận 7 có thể hẹn giao ở Phú Mỹ Hưng cho nhanh.</p>
""",
 more="""
      <h2>Lưu ý khi tự lái ở Nhà Bè</h2>
      <ul>
        <li><strong>Nguyễn Hữu Thọ, Huỳnh Tấn Phát</strong> kẹt nặng giờ cao điểm, nhất là chiều các ngày 25–28 tháng Chạp; đi trước 6h30 hoặc sau 19h30.</li>
        <li><strong>Triều cường cuối năm</strong> có thể gây ngập một số đoạn trũng; xem lịch triều và tránh đi qua nước sâu.</li>
        <li><strong>Phà Bình Khánh</strong> đi Cần Giờ dịp Tết xếp hàng lâu; đi sớm và chuẩn bị nước, đồ ăn nhẹ cho trẻ.</li>
        <li><strong>Đường ra cảng</strong> nhiều xe container; giữ khoảng cách, chú ý điểm mù.</li>
      </ul>
      <h2>Lịch Tết gợi ý từ Nhà Bè</h2>
      <p><strong>Đi Cần Giờ đầu năm:</strong> qua phà Bình Khánh, đi rừng Sác, biển Cần Thạnh, ăn hải sản rồi về trong ngày. Xem <a href="/blog/thue-xe-di-can-gio.html">thuê xe đi Cần Giờ</a>.</p>
      <p><strong>Vũng Tàu, Long Hải:</strong> Nguyễn Văn Linh → cầu Phú Mỹ → Vành đai 2 → cao tốc Long Thành; đi sớm mùng 2–3, về trước 14h. Tham khảo <a href="/blog/thue-xe-tu-lai-di-vung-tau.html">tự lái đi Vũng Tàu</a>.</p>
      <p><strong>Về quê miền Tây:</strong> Nguyễn Văn Linh → Bình Chánh → cao tốc Trung Lương, không phải đi xuyên trung tâm. Về Gò Công, Cần Giuộc có thể đi Quốc lộ 50.</p>
      <p><strong>Đón ông bà lên chơi Tết:</strong> nhận xe 23 tháng Chạp, đi đón ông bà ở quê hoặc sân bay, cả nhà ăn Tết ở thành phố, mùng 3 đưa ông bà về quê rồi trả xe — combo 10 ngày vừa khít.</p>
      <h2>Gợi ý chọn ngày nhận xe</h2>
      <p>Khu căn hộ ở Nhà Bè thường có nhiều gia đình cùng về quê vào sáng 27–28 tháng Chạp, nên đường Nguyễn Hữu Thọ và Nguyễn Văn Linh rất đông. Nếu có thể, nhận xe từ 23 tháng Chạp và đi sớm một ngày so với số đông; hoặc đi tối 26, nghỉ đêm ở quê. Về lại thành phố mùng 3 thay vì mùng 5–6 cũng giúp tránh dòng xe trở lại sau Tết. Lịch càng sớm, khả năng giữ được xe càng chắc.</p>
      <h2>Chuẩn bị cho chuyến đi có trẻ nhỏ</h2>
      <p>Mang theo ghế ngồi ô tô cho bé (nếu có), túi đồ dùng, nước và đồ ăn nhẹ; dừng nghỉ mỗi 1,5–2 giờ. Khi nhận xe, kiểm tra điều hòa hàng ghế sau, cửa trượt và khóa trẻ em. Lần đầu tự lái xe 7 chỗ, đọc <a href="/blog/lan-dau-thue-xe-tu-lai.html">quy trình 6 bước</a>. Muốn có người lái, chọn gói có tài xế dịp Tết, báo giá theo hành trình.</p>
""",
 routes=[
    ("Cần Giờ", "Huỳnh Tấn Phát → phà Bình Khánh", "<a href=\"/blog/thue-xe-di-can-gio.html\">Đi về trong ngày</a>"),
    ("Vũng Tàu, Long Hải", "Cầu Phú Mỹ → cao tốc Long Thành", "<a href=\"/blog/thue-xe-tu-lai-di-vung-tau.html\">1 ngày</a>"),
    ("Mỹ Tho, Cần Thơ", "Nguyễn Văn Linh → cao tốc Trung Lương", "<a href=\"/blog/thue-xe-tu-lai-di-mien-tay.html\">Về quê 2–5 ngày</a>"),
    ("Hồ Tràm, Bình Châu", "Cao tốc Long Thành → Bà Rịa → ven biển", "<a href=\"/blog/thue-xe-tu-lai-di-ho-tram-long-hai.html\">1–2 ngày</a>"),
 ],
 local_faqs=[
    ("Có giao xe tự lái tận nhà ở Nhà Bè không?", "Có. Giao tận sảnh căn hộ hoặc nhà riêng ở Nhà Bè; khu đường nhỏ thì hẹn ở Nguyễn Hữu Thọ, Lê Văn Lương hoặc Huỳnh Tấn Phát."),
    ("Từ Nhà Bè đi Vũng Tàu đường nào nhanh?", "Nguyễn Văn Linh → cầu Phú Mỹ → Vành đai 2 → cao tốc Long Thành, khoảng 2 giờ nếu đi sớm."),
    ("Xe có lắp được ghế ngồi trẻ em không?", "Có thể dùng ghế ngồi ô tô của gia đình mang theo; kiểm tra và cố định chắc chắn trước khi đi."),
 ],
 nearby=[
    ("/thue-xe-carnival-tu-lai-quan-7.html", "Tự lái", "Thuê xe Carnival tự lái Quận 7"),
    ("/thue-xe-carnival-tu-lai-binh-chanh.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Bình Chánh"),
    ("/thue-xe-carnival-tu-lai-quan-4.html", "Tự lái Tết", "Thuê xe Carnival tự lái Tết Quận 4"),
 ],
 guides=[("thue-xe-di-can-gio", "Thuê xe đi Cần Giờ"), ("thue-xe-tu-lai-di-vung-tau", "Thuê xe tự lái đi Vũng Tàu"), G_TET[0]],
),
]
