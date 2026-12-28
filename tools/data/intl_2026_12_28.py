"""Bài mới en/ko/zh (28/12/2026): 5 chủ đề x 3 ngôn ngữ + 6 bài tiếng Anh dịch từ chủ đề ko/zh đã có.
Chạy: python -X utf8 tools/data/intl_2026_12_28.py  (chạy lại an toàn)"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "intl_2026_12_17.py").read_text(encoding="utf-8")
src = src[:src.index("\nfor slug, (img, langs) in ARTICLES.items():")]
src = src.replace("for s, d in ARTICLES.items() if s != slug)", "for s, d in ARTICLES.items() if s != slug and lang in d[1])")
ns = {"__file__": str(HERE / "intl_2026_12_17.py")}
exec(compile(src, "intl17", "exec"), ns)
ROOT, BASE, UI, LANGS = ns["ROOT"], ns["BASE"], ns["UI"], ns["LANGS"]
table, ul, write, render = ns["table"], ns["ul"], ns["write"], ns["render"]
ns["DATE"] = "2026-12-28"
W = "https://wa.me/84906868764"
S, N = "ngoai-that-trang-", "noi-that-trang-"


def a(lang, slug, text):
    return f'<a href="/{lang}/{slug}.html">{text}</a>'


NEW = {}

# ---------------------------------------------------------------- 1. how to book
NEW["how-to-book-whatsapp"] = (S + "goc-34-01", {
 "en": ("How to Book a Car with Driver in Ho Chi Minh City on WhatsApp",
        "What to message us on WhatsApp, what happens after you send it, and how to avoid problems with airport pickups and day trips in Saigon.",
        "<p>Most of our international guests book through WhatsApp, and it takes about two minutes. Here is what to send and what happens next.</p>"
        "<h2>What to send us</h2>" + ul("<b>Date and pickup time</b> in Vietnam time (UTC+7).", "<b>Pickup place:</b> airport terminal, or hotel name and address (English is fine).",
        "<b>Destination or route</b>, and whether you come back the same day.", "<b>Passengers and luggage:</b> number of people, large suitcases, golf bags, strollers.",
        "<b>Flight number</b> for airport pickups, so the driver can follow delays.", "Any special request, such as an early start or a stop on the way.") +
        "<h2>What happens next</h2>" + ul("We reply with the car, the driver and the price for your plan.", "You confirm the details and pay a 30% deposit to hold the car. The remaining 70% is paid after the trip.",
        "On the day, the driver messages you with the car plate and the meeting point.", "For airport pickups, waiting time is free for up to 1 hour if your flight is late.") +
        "<h2>Published rates to check against</h2>" + table(["Service", "Price (VND)"], [["Airport pickup", "1,200,000"], ["Airport drop-off", "1,000,000"], ["5 hours", "2,000,000"],
        ["Full day (10 h / 100 km)", "2,500,000"]]) + "<p>Extra time is 100,000 VND per hour and extra distance 10,000 VND per km. See all prices in " + a("en", "car-with-driver-prices", "our price guide") + ".</p>"
        "<h2>Tips</h2>" + ul("Send the hotel address as text, not only a map pin, so the driver can read it.", "Tell us about luggage early: " + a("en", "luggage-space", "how much luggage fits in a Carnival") + ".",
        "Share your live location when you land if the meeting point is busy.", "You can also message us on Telegram with the same number."),
        [("How early should I book an airport pickup?", "We recommend at least 6 to 8 hours before an international arrival and 3 to 4 hours before a domestic one."),
         ("Do I have to pay in full in advance?", "No. Only a 30% deposit is needed to confirm the booking. The remaining 70% is paid after the trip."),
         ("Can I book on Telegram instead?", "Yes. WhatsApp and Telegram use the same number, +84 906 868 764.")]),
 "ko": ("WhatsApp으로 호치민 기사 포함 차량 예약하는 방법",
        "WhatsApp으로 보낼 정보, 보낸 뒤 진행 과정, 공항 픽업과 당일 투어에서 실수를 줄이는 방법을 정리했습니다.",
        "<p>해외 손님 대부분이 WhatsApp으로 예약하시며 2분이면 충분합니다. 보내실 내용과 이후 진행 순서를 안내합니다.</p>"
        "<h2>보내실 정보</h2>" + ul("<b>날짜와 픽업 시간</b> (베트남 시간 UTC+7 기준)", "<b>픽업 장소:</b> 공항 터미널 또는 호텔 이름과 주소(영문 가능)", "<b>목적지·경로</b>와 당일 복귀 여부",
        "<b>인원과 짐:</b> 인원수, 대형 캐리어, 골프백, 유모차", "<b>항공편명</b> (공항 픽업 시 지연 확인용)", "일찍 출발, 중간 경유 등 요청 사항") +
        "<h2>이후 진행</h2>" + ul("일정에 맞는 차량, 기사, 요금을 회신해 드립니다.", "세부 사항을 확정하고 차량 확보를 위해 예약금 30%를 입금합니다. 나머지 70%는 이용 후에 결제합니다.",
        "당일 기사가 차량 번호와 만날 장소를 메시지로 알려드립니다.", "공항 픽업은 항공편이 늦어지면 1시간까지 대기 무료입니다.") +
        "<h2>참고용 공시 요금</h2>" + table(["서비스", "요금(VND)"], [["공항 픽업", "1,200,000"], ["공항 샌딩", "1,000,000"], ["5시간", "2,000,000"], ["일일(10시간/100km)", "2,500,000"]]) +
        "<p>초과 시간은 시간당 100,000 VND, 초과 거리는 km당 10,000 VND입니다. 전체 요금은 " + a("ko", "car-with-driver-prices", "요금 안내") + "를 참고하세요.</p>"
        "<h2>팁</h2>" + ul("호텔 주소는 지도 핀만이 아니라 텍스트로도 보내 주세요.", "짐은 미리 알려주세요: " + a("ko", "luggage-space", "카니발 적재 공간") + ".", "공항이 혼잡하면 도착 후 실시간 위치를 공유해 주세요.", "같은 번호로 Telegram 문의도 가능합니다."),
        [("공항 픽업은 얼마나 일찍 예약해야 하나요?", "국제선 도착은 6~8시간 전, 국내선은 3~4시간 전까지 예약을 권장합니다."),
         ("전액을 미리 결제해야 하나요?", "아니요. 예약 확정을 위해 30% 예약금만 먼저 받고, 나머지 70%는 이용 후에 결제합니다."),
         ("Telegram으로도 예약할 수 있나요?", "네. WhatsApp과 Telegram 모두 +84 906 868 764입니다.")]),
 "zh": ("如何通过 WhatsApp 预订胡志明市带司机包车",
        "通过 WhatsApp 预订需要发送哪些信息、发送后的流程，以及如何避免接机和一日游中的常见问题。",
        "<p>大多数海外客人通过 WhatsApp 预订，大约两分钟即可完成。下面是需要发送的内容和后续流程。</p>"
        "<h2>请发送这些信息</h2>" + ul("<b>日期和上车时间</b>（越南时间 UTC+7）。", "<b>上车地点：</b>机场航站楼，或酒店名称和地址（英文即可）。", "<b>目的地或路线</b>，以及是否当天返回。",
        "<b>人数和行李：</b>人数、大行李箱、高尔夫球包、婴儿车。", "<b>航班号</b>（接机时便于司机跟踪延误）。", "其他需求，例如早出发或途中停靠。") +
        "<h2>发送之后</h2>" + ul("我们会回复适合您行程的车辆、司机和价格。", "您确认细节并支付 30% 订金以保留车辆，其余 70% 在行程结束后支付。", "出发当天司机会发消息告知车牌和会合地点。", "接机时航班延误，免费等候最多 1 小时。") +
        "<h2>公开价格参考</h2>" + table(["服务", "价格 (VND)"], [["机场接机", "1,200,000"], ["机场送机", "1,000,000"], ["5 小时", "2,000,000"], ["全天（10小时/100公里）", "2,500,000"]]) +
        "<p>超时每小时 100,000 VND，超里程每公里 10,000 VND。完整价格见" + a("zh", "car-with-driver-prices", "价格说明") + "。</p>"
        "<h2>小提示</h2>" + ul("酒店地址请发文字，不要只发地图定位。", "行李请提前告知：" + a("zh", "luggage-space", "嘉华能放多少行李") + "。", "落地后如果会合点人多，可共享实时位置。", "也可以用同一号码在 Telegram 联系我们。"),
        [("接机要提前多久预订？", "国际航班建议提前 6 到 8 小时，国内航班提前 3 到 4 小时。"), ("需要提前全额付款吗？", "不需要。确认预订时只需支付 30% 订金，其余 70% 行程结束后支付。"),
         ("可以用 Telegram 预订吗？", "可以。WhatsApp 和 Telegram 都是 +84 906 868 764。")]),
})

# ---------------------------------------------------------------- 2. family trip
NEW["family-trip-kids-seniors"] = (N + "ghe-hang2-01", {
 "en": ("Family Trip in Saigon with Kids or Grandparents: Why a Carnival Works",
        "Planning a Ho Chi Minh City trip with children or older relatives? How a 7-seat Kia Carnival with driver makes entry, comfort and pacing easier.",
        "<p>Travelling with small children or grandparents changes how you plan the day. The vehicle matters more than the itinerary.</p>"
        "<h2>Why a Carnival suits families</h2>" + ul("<b>Sliding doors</b> on both sides: easy to get in and out, and safe in tight car parks.", "<b>Second-row captain seats</b> with armrests and leg rests, comfortable on longer rides.",
        "<b>Walk-through aisle</b> to the third row without folding seats.", "<b>Separate air-conditioning</b> for the back rows, so children and older passengers are not too hot or too cold.", "<b>Boot space</b> for strollers and bags; see " + a("en", "luggage-space", "luggage guide") + ".") +
        "<h2>Pacing the day</h2>" + ul("Plan a rest stop about every two hours on longer drives.", "Choose one main stop in the morning and one in the afternoon; avoid the midday heat.", "Keep a half-day option (5 hours, 2,000,000 VND) for days when energy is low.") +
        "<h2>Trips that suit families</h2>" + ul("<b>My Tho and the Mekong</b> (about 70 km, 1.5 to 2 hours): " + a("en", "my-tho-mekong", "day trip guide") + ".", "<b>Vung Tau</b> (95 to 120 km, 2 to 2.5 hours): " + a("en", "vung-tau", "beach trip guide") + ".", "<b>Saigon city tour</b> at your own pace: " + a("en", "saigon-city-tour", "one-day route") + ".") +
        "<p>Tell us the ages of the children and any mobility needs when you book. If you need a child seat, ask us first and we will confirm what we can provide.</p>",
        [("Is a Carnival suitable for elderly passengers?", "Yes. The sliding doors and a lower step-in make boarding easier than in many SUVs. Tell us if someone needs extra help."),
         ("Can we bring a stroller?", "Usually yes. With the third row folded there is plenty of space. Send us the stroller size."),
         ("Do you provide child seats?", "Please ask before booking. We will confirm availability for your date.")]),
 "ko": ("아이·부모님과 호치민 가족 여행: 카니발이 편한 이유",
        "아이나 어르신과 호치민을 여행하시나요? 7인승 카니발 기사 포함 차량이 승하차, 승차감, 일정 운영에 어떻게 도움이 되는지 정리했습니다.",
        "<p>어린 아이나 부모님과 함께라면 일정보다 차량 선택이 더 중요합니다.</p>"
        "<h2>카니발이 가족 여행에 맞는 이유</h2>" + ul("<b>양쪽 슬라이딩 도어:</b> 승하차가 쉽고 좁은 주차장에서도 안전합니다.", "<b>2열 캡틴 시트:</b> 팔걸이와 다리 받침이 있어 장거리에도 편안합니다.", "<b>워크스루 통로:</b> 시트를 접지 않고 3열로 이동할 수 있습니다.",
        "<b>뒷좌석 별도 에어컨:</b> 아이와 어르신이 덥거나 춥지 않게 조절할 수 있습니다.", "<b>트렁크 공간:</b> 유모차와 짐 적재는 " + a("ko", "luggage-space", "적재 공간 안내") + "를 참고하세요.") +
        "<h2>일정 운영 팁</h2>" + ul("장거리 이동은 약 2시간마다 휴식을 넣으세요.", "오전 1곳, 오후 1곳으로 줄이고 한낮 더위는 피하세요.", "컨디션이 안 좋은 날을 위해 5시간 시간제(2,000,000 VND)를 대안으로 두세요.") +
        "<h2>가족에게 맞는 코스</h2>" + ul("<b>미토·메콩델타</b>(약 70km, 1시간 30분~2시간): " + a("ko", "my-tho-mekong", "당일 여행 안내"), "<b>붕따우</b>(95~120km, 2~2.5시간): " + a("ko", "vung-tau", "해변 여행 안내"), "<b>호치민 시내 관광</b>: " + a("ko", "saigon-city-tour", "1일 코스")) +
        "<p>예약 시 아이 나이와 이동이 불편한 분이 있는지 알려주세요. 카시트가 필요하면 먼저 문의해 주시면 제공 가능 여부를 확인해 드립니다.</p>",
        [("어르신이 타기에 카니발이 적합한가요?", "네. 슬라이딩 도어와 낮은 승차 높이 덕분에 승하차가 편합니다. 도움이 필요한 분이 있으면 미리 알려주세요."),
         ("유모차를 실을 수 있나요?", "대부분 가능합니다. 3열을 접으면 공간이 넉넉하니 유모차 크기를 알려주세요."), ("카시트를 제공하나요?", "예약 전에 문의해 주세요. 해당 날짜의 제공 가능 여부를 확인해 드립니다.")]),
 "zh": ("带孩子和老人游胡志明市：为什么选嘉华包车",
        "带小孩或长辈来胡志明市？7座起亚嘉华带司机包车在上下车、舒适度和行程安排上的优势。",
        "<p>带小孩或老人出行时，选对车比排满行程更重要。</p>"
        "<h2>嘉华适合家庭的原因</h2>" + ul("<b>两侧滑门：</b>上下车方便，在窄停车位也安全。", "<b>第二排航空座椅：</b>带扶手和脚托，长途更舒适。", "<b>中间过道：</b>无需放倒座椅即可进入第三排。", "<b>后排独立空调：</b>孩子和长辈不会过冷或过热。",
        "<b>后备箱：</b>可放婴儿车和行李，详见" + a("zh", "luggage-space", "行李空间说明") + "。") +
        "<h2>行程节奏</h2>" + ul("长途约每 2 小时休息一次。", "上午和下午各安排一个主要景点，避开正午高温。", "精力不足的日子可改为 5 小时包车（2,000,000 VND）。") +
        "<h2>适合家庭的线路</h2>" + ul("<b>美托与湄公河</b>（约 70 公里，1.5 到 2 小时）：" + a("zh", "my-tho-mekong", "一日游攻略"), "<b>头顿</b>（95 到 120 公里，2 到 2.5 小时）：" + a("zh", "vung-tau", "海滨攻略"), "<b>胡志明市区游</b>：" + a("zh", "saigon-city-tour", "一日路线")) +
        "<p>预订时请告知孩子年龄和是否有行动不便的乘客。如需儿童座椅，请先询问，我们会确认能否提供。</p>",
        [("嘉华适合老人乘坐吗？", "适合。滑门和较低的上车高度比许多 SUV 更方便。如需额外协助请提前告知。"), ("可以带婴儿车吗？", "一般可以，放倒第三排空间充裕。请告知婴儿车尺寸。"), ("提供儿童座椅吗？", "请预订前咨询，我们会确认您所选日期是否可提供。")]),
})

# ---------------------------------------------------------------- 3. day trips with prices
NEW["day-trips-from-saigon"] = (S + "nghieng-01", {
 "en": ("Day Trips from Saigon by Private Car: Distances and Prices",
        "Vung Tau, My Tho, Ben Tre, Cu Chi, Can Tho, Mui Ne and Da Lat from Ho Chi Minh City: distance, travel time and Kia Carnival with driver prices in VND.",
        "<p>A private car with driver gives you control of the day: start when you like, stop where you like, and carry everything you need. Here are the trips we are asked about most, with our published prices.</p>"
        "<h2>Prices by destination</h2>" + table(["Destination", "One way", "Same-day round trip", "Notes"], [["Vung Tau", "2,000,000", "4,000,000", "95 to 120 km, 2 to 2.5 h"], ["Moc Bai border gate", "2,000,000", "-", "Tay Ninh direction"],
        ["Ben Tre", "2,400,000", "4,800,000", "Combine with My Tho"], ["Mui Ne", "2,500,000", "-", "Overnight stay recommended"], ["Can Tho", "3,000,000", "-", "Mekong Delta, floating market"], ["Da Lat", "4,500,000", "3 days 2 nights: 10,000,000", "About 300 km, 6 to 7 h"],
        ["Nha Trang", "5,500,000", "-", "Long distance, plan an overnight"]]) +
        "<p>Prices are in VND for a Kia Carnival with driver. Tolls and parking are paid at cost. Same-day round trip is two times the one-way price.</p>"
        "<h2>Shorter trips on the day rate</h2>" + ul("<b>Cu Chi Tunnels</b> (60 to 70 km): about 3,000,000 VND for the day. " + a("en", "cu-chi-tunnels", "Read the guide") + ".", "<b>My Tho and the Mekong</b> (about 70 km): about 3,000,000 VND. " + a("en", "my-tho-mekong", "Read the guide") + ".", "The day rate is 2,500,000 VND for 10 hours and 100 km, plus 10,000 VND per extra km.") +
        "<h2>Choosing</h2><p>For a first visit, Cu Chi and the Mekong are the easiest full days. Vung Tau suits a beach weekend. Da Lat and Nha Trang are long drives, so give them at least two nights. Message us your dates on " + f'<a href="{W}" target="_blank" rel="noopener">WhatsApp</a>' + " for a quote.</p>",
        [("Is a day trip price per person?", "No. The price is per car for up to 7 passengers."), ("Are tolls included?", "Tolls and parking are paid at cost."), ("Can we change the route during the day?", "Yes, within the hours and distance of your package. Extra time or distance is charged at the published rate.")]),
 "ko": ("호치민 근교 당일 여행 차량 대절: 거리와 요금",
        "붕따우, 미토, 벤쩨, 구찌, 껀터, 무이네, 달랏까지 호치민 출발 거리, 소요 시간, 카니발 기사 포함 요금(VND)을 정리했습니다.",
        "<p>전용 차량과 기사는 원하는 시간에 출발하고 원하는 곳에서 쉬어 갈 수 있어 편합니다. 문의가 많은 코스와 공시 요금을 모았습니다.</p>"
        "<h2>목적지별 요금</h2>" + table(["목적지", "편도", "당일 왕복", "참고"], [["붕따우", "2,000,000", "4,000,000", "95~120km, 2~2.5시간"], ["목바이 국경", "2,000,000", "-", "떠이닌 방면"], ["벤쩨", "2,400,000", "4,800,000", "미토와 연계 가능"],
        ["무이네", "2,500,000", "-", "1박 권장"], ["껀터", "3,000,000", "-", "메콩델타, 수상시장"], ["달랏", "4,500,000", "3일 2박 패키지 10,000,000", "약 300km, 6~7시간"], ["나트랑", "5,500,000", "-", "장거리, 1박 권장"]]) +
        "<p>카니발 기사 포함 VND 기준이며 통행료·주차비는 실비입니다. 당일 왕복은 편도의 2배입니다.</p>"
        "<h2>일일 요금으로 가능한 근교</h2>" + ul("<b>구찌 터널</b>(60~70km): 하루 약 3,000,000 VND. " + a("ko", "cu-chi-tunnels", "가이드 보기"), "<b>미토·메콩델타</b>(약 70km): 약 3,000,000 VND. " + a("ko", "my-tho-mekong", "가이드 보기"), "일일 요금은 10시간/100km에 2,500,000 VND이며 초과 거리는 km당 10,000 VND입니다.") +
        "<h2>선택 팁</h2><p>첫 방문이라면 구찌와 메콩이 하루 코스로 가장 무난합니다. 붕따우는 주말 해변 여행에 좋고, 달랏·나트랑은 장거리이므로 최소 1박 이상 잡으세요. 날짜를 " + f'<a href="{W}" target="_blank" rel="noopener">WhatsApp</a>' + "으로 보내주시면 견적을 드립니다.</p>",
        [("요금은 1인 기준인가요?", "아니요. 최대 7명 탑승 기준 차량 1대 요금입니다."), ("통행료는 포함인가요?", "통행료와 주차비는 실비 정산입니다."), ("당일 중간에 경로를 바꿀 수 있나요?", "패키지 시간·거리 범위 내에서 가능하며, 초과분은 공시 요금으로 계산됩니다.")]),
 "zh": ("胡志明市出发一日游包车：距离与价格",
        "头顿、美托、槟知、古芝、芹苴、美奈、大叻：胡志明市出发的距离、车程，以及嘉华带司机价格（越南盾）。",
        "<p>包车可以自由安排出发时间和停靠地点，行李也方便携带。以下是咨询最多的线路和公开价格。</p>"
        "<h2>各目的地价格</h2>" + table(["目的地", "单程", "当天往返", "备注"], [["头顿", "2,000,000", "4,000,000", "95 到 120 公里，2 到 2.5 小时"], ["木排口岸", "2,000,000", "-", "西宁方向"], ["槟知", "2,400,000", "4,800,000", "可与美托连线"],
        ["美奈", "2,500,000", "-", "建议住一晚"], ["芹苴", "3,000,000", "-", "湄公河三角洲、水上市场"], ["大叻", "4,500,000", "3天2晚套餐 10,000,000", "约 300 公里，6 到 7 小时"], ["芽庄", "5,500,000", "-", "长途，建议住一晚"]]) +
        "<p>价格为嘉华带司机，单位越南盾。过路费和停车费按实际收取。当天往返为单程价格的两倍。</p>"
        "<h2>按天计价的近郊线路</h2>" + ul("<b>古芝地道</b>（60 到 70 公里）：全天约 3,000,000 VND。" + a("zh", "cu-chi-tunnels", "查看攻略"), "<b>美托与湄公河</b>（约 70 公里）：约 3,000,000 VND。" + a("zh", "my-tho-mekong", "查看攻略"), "全天价 2,500,000 VND（10 小时/100 公里），超里程每公里 10,000 VND。") +
        "<h2>如何选择</h2><p>第一次来，古芝和湄公河最适合一日游。头顿适合周末海滨度假。大叻和芽庄路途较长，建议至少住一晚。请通过 " + f'<a href="{W}" target="_blank" rel="noopener">WhatsApp</a>' + " 发送日期获取报价。</p>",
        [("价格是每人计算吗？", "不是，按每辆车计算，最多坐 7 人。"), ("含过路费吗？", "过路费和停车费按实际收取。"), ("当天可以改路线吗？", "在套餐的时间和里程范围内可以，超出部分按公开价格计算。")]),
})

# ---------------------------------------------------------------- 4. private car vs grab
NEW["private-car-vs-grab-saigon"] = (S + "truoc-02", {
 "en": ("Private Car with Driver vs Grab Taxi in Saigon: Which Is Better?",
        "Grab or a private car with driver in Ho Chi Minh City? A practical comparison for groups of 5 to 7, airport transfers with luggage, multi-stop days and long trips.",
        "<p>Ride-hailing is great for short hops. A private car with driver is better when your plan has luggage, several stops or more than four people.</p>"
        "<h2>Quick comparison</h2>" + table(["Situation", "Ride-hailing", "Private car with driver"], [["Group of 5 to 7", "Usually two cars", "One 7-seat car"], ["Airport with large suitcases", "Depends on the car that arrives", "Space confirmed in advance"],
        ["Day with several stops", "New booking at every stop", "Same driver waits for you"], ["Long one-way trip", "Drivers may decline", "Booked and priced in advance"], ["Price", "Changes with demand", "Published, fixed rates"], ["Language", "App translation", "Booked by chat, details agreed beforehand"]]) +
        "<h2>When ride-hailing is enough</h2>" + ul("One or two people with light luggage.", "A short trip between two places in the city.") +
        "<h2>When to choose a private car</h2>" + ul("Family or friends of 5 to 7: " + a("en", "family-trip-kids-seniors", "why a Carnival works for families") + ".", "Airport pickup with a name board and 1 hour of free waiting: " + a("en", "airport-pickup", "airport guide") + ".",
        "Full days out of town: " + a("en", "day-trips-from-saigon", "day trip prices") + ".") +
        "<p>Our rates start at 1,200,000 VND for an airport pickup and 2,000,000 VND for 5 hours. Message us on " + f'<a href="{W}" target="_blank" rel="noopener">WhatsApp</a>' + " with your plan and compare.</p>",
        [("Is a private car more expensive than Grab?", "For one or two people on a short trip, ride-hailing is usually cheaper. For 5 to 7 people or a full day, one private car can be better value than two cars."),
         ("Can the driver wait while I visit places?", "Yes. Waiting is part of the 5-hour and full-day rates."), ("Can I book a one-way trip to another province?", "Yes. See our day trip prices for one-way rates.")]),
 "ko": ("호치민 전용 기사 차량 vs 그랩: 어떤 게 더 좋을까요?",
        "호치민에서 그랩과 기사 포함 전용 차량 중 무엇을 고를까요? 5~7명 그룹, 짐 많은 공항 이동, 여러 곳 방문, 장거리 기준으로 비교했습니다.",
        "<p>짧은 이동은 호출 앱이 편하지만, 짐이 많거나 여러 곳을 들르거나 4명 이상이면 기사 포함 전용 차량이 낫습니다.</p>"
        "<h2>한눈에 비교</h2>" + table(["상황", "호출 앱", "기사 포함 전용 차량"], [["5~7명 그룹", "보통 2대 필요", "7인승 1대"], ["대형 캐리어와 공항 이동", "도착하는 차량에 따라 다름", "사전에 공간 확인"], ["여러 곳을 도는 하루", "장소마다 새로 호출", "같은 기사가 대기"],
        ["장거리 편도", "기사가 거절할 수 있음", "사전 예약, 요금 확정"], ["요금", "수요에 따라 변동", "공시 고정 요금"], ["의사소통", "앱 번역", "채팅으로 예약, 세부 사항 사전 합의"]]) +
        "<h2>호출 앱으로 충분한 경우</h2>" + ul("1~2명, 가벼운 짐", "시내에서 가까운 두 곳 이동") +
        "<h2>전용 차량을 고를 때</h2>" + ul("5~7명 가족·친구: " + a("ko", "family-trip-kids-seniors", "카니발이 가족에게 맞는 이유"), "이름표 공항 픽업, 지연 시 1시간 무료 대기: " + a("ko", "airport-pickup", "공항 가이드"), "근교 종일 일정: " + a("ko", "day-trips-from-saigon", "당일 여행 요금")) +
        "<p>공항 픽업은 1,200,000 VND, 5시간은 2,000,000 VND부터입니다. " + f'<a href="{W}" target="_blank" rel="noopener">WhatsApp</a>' + "으로 일정을 보내 비교해 보세요.</p>",
        [("전용 차량이 그랩보다 비싼가요?", "1~2명 단거리는 호출 앱이 보통 저렴합니다. 5~7명이거나 하루 일정이면 차량 1대가 2대보다 경제적일 수 있습니다."), ("방문하는 동안 기사가 기다려 주나요?", "네. 5시간·일일 요금에 대기 시간이 포함됩니다."), ("다른 지방으로 편도 이동도 가능한가요?", "가능합니다. 당일 여행 요금 안내의 편도 요금을 참고하세요.")]),
 "zh": ("胡志明市包车带司机 vs Grab：哪个更合适？",
        "胡志明市出行选 Grab 还是带司机包车？按 5 到 7 人团体、带大行李接机、多站行程和长途分别比较。",
        "<p>短途打车软件很方便；但行李多、停靠点多或超过 4 人时，带司机包车更合适。</p>"
        "<h2>对比一览</h2>" + table(["场景", "打车软件", "带司机包车"], [["5 到 7 人团体", "通常要两辆车", "一辆 7 座车"], ["带大行李接送机", "取决于来的车型", "提前确认空间"], ["一天多个景点", "每站重新叫车", "同一司机等候"],
        ["长途单程", "司机可能拒单", "提前预订并确定价格"], ["价格", "随供需波动", "公开固定价格"], ["沟通", "App 翻译", "聊天预订，提前约定细节"]]) +
        "<h2>打车软件就够用的情况</h2>" + ul("1 到 2 人，行李少。", "市区内两地之间的短途。") +
        "<h2>适合选包车的情况</h2>" + ul("5 到 7 位家人或朋友：" + a("zh", "family-trip-kids-seniors", "嘉华适合家庭的原因"), "举牌接机，航班延误免费等候 1 小时：" + a("zh", "airport-pickup", "机场接送攻略"), "全天近郊行程：" + a("zh", "day-trips-from-saigon", "一日游价格")) +
        "<p>接机 1,200,000 VND、5 小时 2,000,000 VND 起。通过 " + f'<a href="{W}" target="_blank" rel="noopener">WhatsApp</a>' + " 发送行程即可对比。</p>",
        [("包车比 Grab 贵吗？", "1 到 2 人短途，打车软件通常更便宜；5 到 7 人或全天行程，一辆包车往往比两辆车更划算。"), ("参观时司机会等吗？", "会。5 小时和全天价格都包含等候时间。"), ("可以单程去其他省份吗？", "可以，单程价格见一日游价格说明。")]),
})

# ---------------------------------------------------------------- 5. Tet 2027
NEW["tet-2027-booking"] = (S + "truoc-01", {
 "en": ("Visiting Vietnam for Tet 2027: Book Your Car in Saigon Early",
        "Lunar New Year (Tet) falls on 6 February 2027. Peak dates, what to expect on the roads and why to book a Kia Carnival with driver in December.",
        "<p>Tet is the busiest travel period of the year in Vietnam. Day one of the Year of the Goat falls on Saturday, 6 February 2027. Cars fill up early, so it pays to book in December.</p>"
        "<h2>Peak dates to know</h2>" + ul("<b>1 to 4 February 2027</b> (25th to 28th of the 12th lunar month): people travel home, roads are busy.", "<b>9 to 11 February 2027</b> (days 4 to 6 of Tet): people return to the city and visit relatives.") +
        "<h2>What to expect</h2>" + ul("Many Vietnamese families travel, so intercity roads and bus stations are crowded.", "Some restaurants and shops close for several days; others stay open and are lively.", "Traffic in Saigon is lighter on the first days of Tet, which makes city sightseeing pleasant.") +
        "<h2>Why book early</h2>" + ul("7-seat cars are the first to sell out for the Tet period.", "An early booking lets us plan the driver and the car for your dates.", "Send your dates, route and group size, and we will quote for your itinerary.") +
        "<p>With-driver prices for Tet are quoted per itinerary. Our normal rates are in " + a("en", "car-with-driver-prices", "this price guide") + ", and the " + a("en", "how-to-book-whatsapp", "booking guide") + " shows what to send us.</p>",
        [("When is Tet 2027?", "Day one of Tet falls on Saturday, 6 February 2027."), ("How early should I book for Tet?", "We recommend booking from December, because 7-seat cars fill up early."), ("Are Tet prices different?", "With-driver trips during Tet are quoted per itinerary. Send us your dates and route.")]),
 "ko": ("2027년 설날(뗏) 베트남 여행: 호치민 차량은 일찍 예약하세요",
        "2027년 베트남 설날(뗏)은 2월 6일입니다. 성수기 날짜, 도로 상황, 12월에 카니발 기사 포함 차량을 예약해야 하는 이유를 정리했습니다.",
        "<p>뗏은 베트남에서 가장 붐비는 여행 시즌입니다. 정미년 설 첫날은 2027년 2월 6일 토요일이며, 차량은 일찍 마감되므로 12월에 예약하는 것이 좋습니다.</p>"
        "<h2>알아둘 성수기 날짜</h2>" + ul("<b>2027년 2월 1~4일</b>(음력 12월 25~28일): 귀향 이동으로 도로가 혼잡합니다.", "<b>2027년 2월 9~11일</b>(설 4~6일): 도시로 돌아오고 친척을 방문하는 시기입니다.") +
        "<h2>알아두면 좋은 점</h2>" + ul("베트남 가족 이동이 많아 지방 도로와 터미널이 붐빕니다.", "일부 식당과 상점은 며칠간 쉬고, 일부는 영업하며 활기찹니다.", "설 연휴 초반 호치민 시내는 교통량이 줄어 관광하기 좋습니다.") +
        "<h2>일찍 예약하는 이유</h2>" + ul("설 연휴에는 7인승 차량이 가장 먼저 마감됩니다.", "미리 예약하면 날짜에 맞춰 기사와 차량을 배정할 수 있습니다.", "날짜, 경로, 인원을 보내 주시면 일정에 맞춰 견적을 드립니다.") +
        "<p>설 연휴 기사 포함 요금은 일정별로 견적합니다. 평소 요금은 " + a("ko", "car-with-driver-prices", "요금 안내") + ", 예약 방법은 " + a("ko", "how-to-book-whatsapp", "예약 가이드") + "를 참고하세요.</p>",
        [("2027년 설날은 언제인가요?", "설 첫날은 2027년 2월 6일 토요일입니다."), ("설 연휴 차량은 언제까지 예약해야 하나요?", "7인승이 일찍 마감되므로 12월부터 예약을 권장합니다."), ("설 연휴 요금은 다른가요?", "설 연휴 기사 포함 이동은 일정별로 견적합니다. 날짜와 경로를 보내 주세요.")]),
 "zh": ("2027年春节(Tet)来越南：胡志明市包车请尽早预订",
        "2027年越南春节（Tet）在 2 月 6 日。高峰日期、路况预期，以及为什么要在 12 月预订嘉华带司机包车。",
        "<p>Tet 是越南一年中最繁忙的出行季。丁未年大年初一是 2027 年 2 月 6 日（周六）。车辆很早就会订满，建议 12 月就预订。</p>"
        "<h2>需要了解的高峰日期</h2>" + ul("<b>2027 年 2 月 1 日至 4 日</b>（农历腊月二十五至二十八）：返乡高峰，道路拥挤。", "<b>2027 年 2 月 9 日至 11 日</b>（正月初四至初六）：返城和走亲访友。") +
        "<h2>出行预期</h2>" + ul("越南家庭大量出行，省际道路和车站很拥挤。", "部分餐厅和商店会休息数天，也有不少照常营业，气氛热闹。", "春节头几天胡志明市区车流较少，适合观光。") +
        "<h2>为什么要早订</h2>" + ul("春节期间 7 座车最先订满。", "提前预订可以按您的日期安排司机和车辆。", "发送日期、路线和人数，我们按行程报价。") +
        "<p>春节期间带司机的价格按行程报价。平时价格见" + a("zh", "car-with-driver-prices", "价格说明") + "，预订所需信息见" + a("zh", "how-to-book-whatsapp", "预订指南") + "。</p>",
        [("2027年春节是哪天？", "大年初一是 2027 年 2 月 6 日，星期六。"), ("春节用车要提前多久订？", "建议 12 月就预订，因为 7 座车很早订满。"), ("春节价格不同吗？", "春节期间带司机行程按行程报价，请发送日期和路线。")]),
})

# ---------------------------------------------------------------- 6. English versions of existing ko/zh topics
EN = {}
EN["airport-pickup"] = (S + "cop-sau-mo-01", {"en": (
 "Tan Son Nhat Airport Pickup Guide: Terminals and Meeting Your Driver",
 "Terminals at Ho Chi Minh City airport (SGN), how to meet your Kia Carnival driver, 1 hour free waiting for delayed flights and the 1,200,000 VND airport-to-city price.",
 "<p>After you land at Tan Son Nhat (SGN), the first question is usually: where do I meet the driver? With a third terminal now open, picking the wrong one can cost 20 to 30 minutes with your luggage. This guide explains how to meet your driver without stress.</p>"
 "<h2>The three terminals</h2>" + table(["Terminal", "Use", "Note"], [["T2", "International", "Direct flights from Korea, China, Europe and the US normally arrive here"], ["T1", "Domestic", "The older domestic terminal, next to T2"], ["T3", "Domestic", "The new terminal with a separate entrance"]]) +
 "<p>If you connect to a domestic flight (for example to Nha Trang or Da Lat), you may use T1 or T3. Airlines can change assignments, so send the driver the terminal shown on your ticket.</p>"
 "<h2>How to meet your driver</h2>" + ul("Give us your <b>flight number</b> when you book. The driver checks the real arrival time.", "Tell us the <b>terminal</b>. T3 has its own entrance, so a wrong terminal costs time.", "Message us <b>after you collect your bags</b>. Pickup bays allow only short stops, so the driver waits nearby and comes in as you exit.", "Agree on an <b>exit and landmark</b>, for example in front of Arrival Exit 2.") +
 "<h2>Price and waiting time</h2>" + table(["Service (Kia Carnival 7-8 seats, with driver)", "Price"], [["Airport to city (pickup)", "1,200,000 VND"], ["City to airport (drop-off)", "1,000,000 VND"], ["Delayed flight", "Waiting free up to 1 hour"]]) +
 "<p>Airport parking is included. For long trips straight from the airport, see " + a("en", "day-trips-from-saigon", "our one-way prices") + ".</p>"
 "<h2>Checklist before you book</h2>" + ul("Book 6 to 8 hours before an international arrival, 3 to 4 hours before a domestic one.", "Tell us the number of people and large suitcases or golf bags.", "Have your hotel name and address ready in English or Vietnamese.", "Exchange rates change, so confirm any conversion to your currency when you book."),
 [("How many terminals does Tan Son Nhat have?", "Three: T2 for international flights, and T1 and T3 for domestic flights."), ("Will the driver wait if my flight is late?", "Yes. Waiting is free for up to 1 hour for delayed flights."), ("How much is an airport pickup?", "1,200,000 VND from the airport to the city and 1,000,000 VND from the city to the airport, with driver.")])})
EN["cu-chi-tunnels"] = (S + "nghieng-01", {"en": (
 "Cu Chi Tunnels from Ho Chi Minh City: Ben Dinh vs Ben Duoc, Itinerary and Cost",
 "Distance and travel time to the Cu Chi Tunnels, Ben Dinh versus Ben Duoc, a half-day itinerary and an example cost of about 3,000,000 VND by Kia Carnival with driver.",
 "<p>The Cu Chi Tunnels are one of the most popular day trips from Saigon. Group tours pick up guests from many hotels, which adds waiting time. With a private car you leave when you like, and you control meals and rest stops.</p>"
 "<h2>Ben Dinh vs Ben Duoc</h2>" + ul("<b>Ben Dinh:</b> about 60 km from the centre, closer, and popular with international tour groups.", "<b>Ben Duoc:</b> about 70 km, a little farther, with a larger site and a memorial temple, usually quieter.", "Driving time is normally 1.5 to 2 hours depending on departure point and traffic.") +
 "<h2>Half-day itinerary</h2><p>07:30 leave the hotel, 09:15 arrive and spend about 2 hours (tunnel crawl, kitchen exhibits, cassava tasting), 11:30 drive back, 13:00 lunch in the city. Many guests add the city in the afternoon: see " + a("en", "saigon-city-tour", "our one-day city route") + ".</p>"
 "<h2>Example cost</h2>" + table(["Item", "Price (Kia Carnival with driver)"], [["Full day (10 hours / 100 km)", "2,500,000 VND"], ["Extra distance", "10,000 VND per km"], ["Extra time", "100,000 VND per hour"]]) +
 "<p>The round trip is about 130 to 150 km. For Ben Duoc at about 150 km the example is 2,500,000 + (50 x 10,000) = about 3,000,000 VND, or roughly 430,000 VND per person for 7. Tolls and parking are paid at cost.</p>"
 "<h2>Tips</h2>" + ul("Wear comfortable clothes and sneakers; the tunnels are narrow and dusty.", "Bring insect repellent and water.", "If you have a heart condition or dislike tight spaces, you can visit the above-ground exhibits only.", "Leave early to avoid heat and tour groups."),
 [("How far are the Cu Chi Tunnels from Saigon?", "Ben Dinh is about 60 km and Ben Duoc about 70 km, normally 1.5 to 2 hours."), ("How much is a private car to Cu Chi?", "The day rate is 2,500,000 VND for 10 hours and 100 km. For a 150 km round trip the example is about 3,000,000 VND."), ("Which is better, Ben Dinh or Ben Duoc?", "Ben Dinh is closer and busier. Ben Duoc is farther but larger and quieter.")])})
EN["my-tho-mekong"] = (S + "truoc-02", {"en": (
 "Mekong Delta Day Trip from Saigon: My Tho, Thoi Son Island and Cost",
 "My Tho is about 70 km and 1.5 to 2 hours from Ho Chi Minh City. A day itinerary with Vinh Trang Pagoda and Thoi Son Island, plus an example cost of about 3,000,000 VND.",
 "<p>My Tho is the closest gateway to the Mekong Delta. In about 70 km and 1.5 to 2 hours you reach islands, fruit orchards, folk music and the famous noodle soup. It is also a gentle day for older travellers.</p>"
 "<h2>Route and time</h2><p>Saigon, then the HCMC to Trung Luong expressway, then the My Tho exit: about 70 km, 1.5 to 2 hours depending on departure point and traffic.</p>"
 "<h2>One-day itinerary</h2>" + ul("06:30 hotel pickup, breakfast with My Tho noodle soup on arrival.", "08:30 Vinh Trang Pagoda: an old pagoda mixing Eastern and Western architecture.", "10:00 boat to Thoi Son Island: fruit orchards, honey bee tasting, folk music and a small boat along coconut canals.", "12:30 lunch on the island (fried elephant-ear fish, fish-sauce hotpot).", "14:30 shopping and departure, back in Saigon around 16:30 to 17:00.") +
 "<p>If time allows, cross the Rach Mieu bridge to Ben Tre, the land of coconuts. A Saigon to Ben Tre same-day round trip is 4,800,000 VND.</p>"
 "<h2>Example cost</h2><p>A My Tho round trip is about 140 to 160 km. With the day rate of 2,500,000 VND (10 hours, 100 km) plus 10,000 VND per extra km, 150 km gives about 3,000,000 VND, roughly 430,000 VND per person for 7. Tolls and parking are paid at cost.</p>"
 "<h2>Tips</h2>" + ul("Fruit is best from May to August.", "Weekend traffic leaves the city slowly in the west, so leave early.", "Dress modestly at the pagoda.", "Older guests may need a hand with the boat. The Carnival's sliding doors make getting in and out easy."),
 [("How long is the drive to My Tho?", "About 70 km, 1.5 to 2 hours."), ("How much is a day trip to My Tho by car?", "The day rate is 2,500,000 VND. For about 150 km the example is around 3,000,000 VND."), ("Can we add Ben Tre?", "Yes. A Saigon to Ben Tre same-day round trip is 4,800,000 VND.")])})
EN["vung-tau"] = (S + "showroom-01", {"en": (
 "Saigon to Vung Tau by Private Car: 2 Days 1 Night Plan and Prices",
 "Ho Chi Minh City to Vung Tau is about 95 to 120 km and 2 to 2.5 hours. Kia Carnival with driver: 2,000,000 VND one way, 4,000,000 VND same-day round trip.",
 "<p>Vung Tau is close to Saigon with good roads, so it is a favourite short break. A Kia Carnival with driver keeps a family trip with lots of luggage simple.</p>"
 "<h2>When to go</h2><p>Vung Tau works all year, but the dry season from November to April has calmer seas and less rain. Weekends and public holidays are busy, so book at least 2 to 3 days ahead.</p>"
 "<h2>Route and time</h2><p>The usual route is Saigon, Long Thanh to Dau Giay expressway, Highway 51, Vung Tau: about 95 to 120 km, 2 to 2.5 hours. Leave at 6 or 7 a.m. to miss the traffic at the city exit.</p>"
 "<h2>Prices</h2>" + table(["Service (Kia Carnival with driver)", "Price"], [["One way", "2,000,000 VND"], ["Same-day round trip", "4,000,000 VND"]]) +
 "<p>If you move around a lot at the destination, you can add a local day rate of 2,500,000 VND for 10 hours.</p>"
 "<h2>2 days 1 night plan</h2>" + ul("<b>Day 1:</b> early start, hotel check-in, Back Beach or Front Beach, seafood lunch, Christ the King statue or the lighthouse in the afternoon, evening walk and dinner.", "<b>Day 2:</b> a temple or the night market, lunch, and leave before 5 p.m. to avoid the evening return traffic.") +
 "<h2>Family tip</h2><p>Floats, swimwear and snacks add up. The Carnival's boot and air-conditioning help children stay comfortable on the 2-hour drive. See " + a("en", "family-trip-kids-seniors", "family trip tips") + ".</p>",
 [("How long does it take to drive from Saigon to Vung Tau?", "About 95 to 120 km, around 2 to 2.5 hours."), ("How much is a car to Vung Tau?", "2,000,000 VND one way and 4,000,000 VND for a same-day round trip, with driver."), ("When is the best time for Vung Tau?", "November to April. Book 2 to 3 days ahead for weekends.")])})
EN["saigon-city-tour"] = (S + "goc-34-01", {"en": (
 "Saigon City Tour in One Day: 8-Hour Itinerary by Car with Driver",
 "Notre-Dame Cathedral, Reunification Palace, War Remnants Museum, Cholon, Ben Thanh Market and Thu Thiem: an 8-hour route by Kia Carnival with driver, day rate 2,500,000 VND.",
 "<p>Saigon's sights are spread out and the heat and traffic make getting around harder than it looks. With a private car and driver you avoid parking worries and keep the group together. It suits families and older travellers well.</p>"
 "<h2>Which rate?</h2>" + table(["Rate", "Price", "Best for"], [["Hourly (5 hours)", "2,000,000 VND", "Half day, 2 or 3 stops"], ["Full day (10 hours / 100 km)", "2,500,000 VND", "A full day in the city"]]) +
 "<p>Extra time is 100,000 VND per hour and extra distance 10,000 VND per km. If you only need half a day, the 5-hour rate is cheaper.</p>"
 "<h2>8-hour route</h2>" + ul("08:00 leave the hotel", "08:30 Notre-Dame Cathedral, Central Post Office and Nguyen Van Binh book street, all close together", "09:45 Reunification Palace, about 1 hour", "11:00 War Remnants Museum", "12:00 lunch: pho or broken rice in District 1 or 3", "13:30 Cholon (Chinatown): Thien Hau Temple, Binh Tay Market", "15:00 Ben Thanh Market for souvenirs", "16:00 Thu Thiem riverfront for the skyline view") +
 "<p>With 10 hours you can add dinner and a walk on Nguyen Hue walking street. A Cu Chi morning plus city afternoon is also popular (extra distance is charged separately): " + a("en", "cu-chi-tunnels", "Cu Chi guide") + ".</p>"
 "<h2>Good to know</h2>" + ul("Stopping is limited in the centre, so agree the drop-off point and meeting time for each place.", "If you have just landed, add an " + a("en", "airport-pickup", "airport pickup") + " at the start of the day.", "For commentary, we suggest hiring a guide separately."),
 [("How much is a full-day car for a Saigon city tour?", "The day rate is 2,500,000 VND (10 hours, 100 km), with driver."), ("Which rate for half a day?", "The 5-hour rate of 2,000,000 VND suits 2 or 3 stops."), ("Can I combine airport pickup and a city tour?", "Yes. Adding the pickup at the start of the day saves time and cost.")])})
EN["dalat-3d2n"] = (S + "truoc-01", {"en": (
 "Saigon to Da Lat by Car with Driver: 3 Days 2 Nights Plan and Prices",
 "Ho Chi Minh City to Da Lat is about 300 km with the Bao Loc pass. Kia Carnival with driver: 3 days 2 nights package 10,000,000 VND or one way 4,500,000 VND.",
 "<p>Da Lat, with its cool climate, flowers, coffee and highland views, is one of the most popular long trips from Saigon. The distance and mountain road mean the driver and the car matter.</p>"
 "<h2>Route information</h2><p>It is about 300 km along Highway 20 through Dong Nai and Dinh Quan into Lam Dong. The hardest part is the Bao Loc pass: sharp bends, steep slopes and frequent fog, especially early morning, evening and the rainy season. One way takes about 6 to 7 hours. For safety we do not run same-day return trips to Da Lat; the minimum is a 3 days 2 nights package.</p>"
 "<h2>Prices</h2>" + table(["Option (Kia Carnival with driver)", "Price"], [["3 days 2 nights package", "10,000,000 VND"], ["One way (Saigon to Da Lat or back)", "4,500,000 VND"]]) +
 "<p>One way suits guests who have planned Da Lat themselves. Ask what the package includes when you book.</p>"
 "<h2>3 days 2 nights plan</h2>" + ul("<b>Day 1:</b> early pickup, via Dong Nai and Dinh Quan, lunch and rest in Bao Loc, over the pass and check in at Da Lat in the afternoon.", "<b>Day 2:</b> Lam Vien Square, Xuan Huong Lake, Valley of Love, Cau Dat tea hills, flower gardens and greenhouses, adjusted to your wishes.", "<b>Day 3:</b> Da Lat market for jam, artichoke tea, wine and fresh flowers, rest in Bao Loc, back in Saigon in the evening.") +
 "<h2>Weather and luggage</h2><p>Da Lat is cool all year and falls below 18°C in the morning and evening, lower in winter. Bring a jacket. The Carnival has room for family suitcases and camera gear. If you continue to Nha Trang or Mui Ne, rates change; see " + a("en", "day-trips-from-saigon", "our price table") + ".</p>",
 [("How long is the drive from Saigon to Da Lat?", "About 300 km, 6 to 7 hours one way. Allow extra time for fog on the Bao Loc pass."), ("How much is a car to Da Lat?", "10,000,000 VND for 3 days 2 nights and 4,500,000 VND one way, with driver."), ("Can I do Da Lat as a day trip?", "No. For safety we offer a minimum 3 days 2 nights package.")])})

NEW.update(EN)

ARTICLES = ns["ARTICLES"]
ARTICLES.update(NEW)
ns["ARTICLES"] = ARTICLES
for slug, (img, langs) in NEW.items():
    for lang, data in langs.items():
        render(lang, slug, img, data)

# thẻ ở trang chủ các ngôn ngữ + hreflang en cho 6 bài ko/zh đã có
UI = ns["UI"]
for lang in LANGS:
    path = ROOT / lang / "index.html"
    t = path.read_text(encoding="utf-8")
    cards = "".join(f'      <a href="/{lang}/{s}.html" class="related-guide"><span>{UI[lang]["guide"]}</span>{d[1][lang][0]}</a>\n'
                    for s, d in NEW.items() if lang in d[1] and f"/{lang}/{s}.html" not in t)
    if cards:
        i = t.index("    </div>", t.index('class="related-guides__grid"'))
        t = t[:i] + cards + t[i:]
        write(path, t)
for slug in EN:
    for lang in ("ko", "zh"):
        p = ROOT / lang / f"{slug}.html"
        t = p.read_text(encoding="utf-8")
        if 'hreflang="en"' not in t:
            t = t.replace(f'<link rel="alternate" hreflang="x-default"', f'<link rel="alternate" hreflang="en" href="{BASE}/en/{slug}.html">\n<link rel="alternate" hreflang="x-default"', 1)
            write(p, t)
# sitemap
sm = ROOT / "sitemap.xml"
t = sm.read_text(encoding="utf-8")
add = ""
for s, d in NEW.items():
    for lang in d[1]:
        u = f"{BASE}/{lang}/{s}.html"
        if u not in t:
            add += f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-28</lastmod>\n    <priority>0.6</priority>\n  </url>\n"
t = t.replace("</urlset>", add + "</urlset>")
sm.write_text(t, encoding="utf-8")
print("ok", sum(len(d[1]) for d in NEW.values()), "articles")
