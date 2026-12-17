"""3 chủ đề x 3 ngôn ngữ (en/ko/zh) + đề mục mới cho trang cũ. Chạy: python -X utf8 tools/data/intl_2026_12_17.py"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://www.thuexekiacarnival.vn"
DATE = "2026-12-17"
LANGS = {"en": "en", "ko": "ko", "zh": "zh-Hans"}
UI = {
    "en": dict(guide="Travel guide", home="Home", faq="Frequently asked questions", more="Related reading", book="Book now", form="Booking form", cta="Need a Kia Carnival with driver?"),
    "ko": dict(guide="여행 가이드", home="홈", faq="자주 묻는 질문", more="함께 읽으면 좋은 글", book="예약하기", form="온라인 예약", cta="카니발 기사 포함 렌트가 필요하세요?"),
    "zh": dict(guide="旅行攻略", home="首页", faq="常见问题", more="相关阅读", book="立即预订", form="在线预订", cta="需要嘉华带司机包车吗？"),
}


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="table-scroll"><table class="rate-table"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


P = [1200000, 1000000, 2000000, 2500000, 60000000]
V = [f"{x:,} VND" for x in P]

ARTICLES = {
    "luggage-space": ("noi-that-khoang-cabin-01", {
        "en": ("How Much Luggage Fits in a Kia Carnival?", "Kia Carnival luggage space by group size: suitcases, strollers and golf bags, and what to tell us before booking a car with driver in Saigon.",
               "<p>Luggage space depends on how many people ride and whether the third row is in use.</p><h2>By group size</h2>" + ul("<b>2–4 people:</b> the third row can be folded, leaving a very large boot for big suitcases or golf bags.", "<b>5 people:</b> still comfortable with part of the third row folded.", "<b>6–7 people:</b> all rows in use, so medium suitcases and backpacks work best.", "<b>Large group with many big suitcases:</b> consider two cars.") + "<h2>What to send us</h2><p>Number of passengers, number and size of suitcases, and any stroller, wheelchair or golf bags. A photo of your luggage is the quickest way to get the right advice.</p>",
               [("Can a Carnival take 7 people and suitcases?", "Yes, but there is less boot space than with fewer people. Tell us your luggage in advance."), ("Can it carry a stroller or wheelchair?", "Usually yes, especially with the third row folded. Please send the size when booking.")]),
        "ko": ("카니발에 짐은 얼마나 실을 수 있나요?", "인원수에 따른 카니발 적재 공간: 캐리어, 유모차, 골프백, 그리고 예약 전에 알려주실 정보를 정리했습니다.",
               "<p>적재 공간은 탑승 인원과 3열 사용 여부에 따라 달라집니다.</p><h2>인원별 안내</h2>" + ul("<b>2~4명:</b> 3열을 접으면 대형 캐리어나 골프백을 넉넉히 실을 수 있습니다.", "<b>5명:</b> 3열 일부를 접으면 여유가 있습니다.", "<b>6~7명:</b> 전 좌석을 사용하므로 중형 캐리어와 백팩 위주가 좋습니다.", "<b>인원과 대형 짐이 모두 많은 경우:</b> 2대를 고려해 주세요.") + "<h2>예약 시 알려주세요</h2><p>인원수, 캐리어 개수와 크기, 유모차·휠체어·골프백 여부를 알려주세요. 짐 사진을 보내주시면 가장 정확합니다.</p>",
               [("7명이 타도 캐리어를 실을 수 있나요?", "가능하지만 인원이 적을 때보다 공간이 줄어듭니다. 짐을 미리 알려주세요."), ("유모차나 휠체어도 실을 수 있나요?", "보통 가능하며 3열을 접으면 더 여유롭습니다. 크기를 알려주세요.")]),
        "zh": ("起亚嘉华能放多少行李？", "按乘车人数看嘉华的行李空间：行李箱、婴儿车、高尔夫球包，以及预订前需要告知的信息。",
               "<p>行李空间取决于乘车人数以及是否使用第三排座椅。</p><h2>按人数参考</h2>" + ul("<b>2 到 4 人：</b>可放倒第三排，大行李箱和高尔夫球包都很宽裕。", "<b>5 人：</b>放倒部分第三排仍较宽松。", "<b>6 到 7 人：</b>座椅全部使用，建议以中号行李箱和背包为主。", "<b>人多且大件行李多：</b>建议考虑两辆车。") + "<h2>预订时请告知</h2><p>人数、行李箱数量和尺寸，以及是否有婴儿车、轮椅或高尔夫球包。发一张行李照片给我们最准确。</p>",
               [("坐 7 人还能放行李箱吗？", "可以，但空间比人少时小，请提前告知行李情况。"), ("能放婴儿车或轮椅吗？", "一般可以，放倒第三排更宽裕。请告知尺寸。")]),
    }),
    "car-with-driver-prices": ("ngoai-that-goc-34-02", {
        "en": ("7-Seater with Driver in Ho Chi Minh City: Prices", "How much is a 7-seat car with driver in Ho Chi Minh City? Kia Carnival rates by airport transfer, 5 hours, full day and month, and what is extra.",
               "<p>Here are our published rates for a Kia Carnival with driver.</p><h2>Rates</h2>" + table(["Service", "Price"], [["Airport pickup", V[0]], ["Airport drop-off", V[1]], ["5 hours", V[2]], ["Full day (10 h / 100 km)", V[3]], ["Monthly (min. 3 months)", V[4]]]) + "<h2>What is extra</h2>" + ul("Overtime: 100,000 VND per hour; extra distance: 10,000 VND per km.", "Road tolls and parking at cost (airport parking is included in airport pickup).", "Out-of-town trips are quoted by route.") + "<h2>How to get an exact quote</h2><p>Send your date, pickup point, route, number of passengers and luggage on WhatsApp or Telegram.</p>",
               [("Is the driver included?", "Yes. With-driver rates include the driver, fuel within the allowance and insurance."), ("Can I book for half a day?", "Yes, the 5-hour block is 2,000,000 VND.")]),
        "ko": ("호치민 7인승 기사 포함 렌트 요금은?", "호치민 카니발 기사 포함 요금: 공항 픽업, 5시간, 일일, 월 단위 요금과 추가 비용을 정리했습니다.",
               "<p>카니발 기사 포함 공시 요금입니다.</p><h2>요금표</h2>" + table(["서비스", "요금"], [["공항 픽업", V[0]], ["공항 샌딩", V[1]], ["5시간", V[2]], ["일일 (10시간/100km)", V[3]], ["월 단위 (최소 3개월)", V[4]]]) + "<h2>추가 비용</h2>" + ul("초과 시간 100,000 VND/시간, 초과 거리 10,000 VND/km.", "통행료와 주차비는 실비 (공항 픽업 요금에는 공항 주차비 포함).", "지방 이동은 노선별 견적.") + "<h2>정확한 견적 받기</h2><p>날짜, 탑승 장소, 일정, 인원과 짐을 WhatsApp 또는 Telegram으로 보내주세요.</p>",
               [("기사 비용이 포함되나요?", "네. 기사, 범위 내 연료, 보험이 포함됩니다."), ("반나절 이용도 가능한가요?", "네. 5시간 2,000,000 VND입니다.")]),
        "zh": ("胡志明市7座带司机包车多少钱？", "胡志明市嘉华带司机价格：机场接送、5小时、全天、按月，以及额外费用说明。",
               "<p>以下是嘉华带司机的公开价格。</p><h2>价格表</h2>" + table(["服务", "价格"], [["机场接机", V[0]], ["机场送机", V[1]], ["5 小时", V[2]], ["全天(10小时/100公里)", V[3]], ["按月(至少3个月)", V[4]]]) + "<h2>额外费用</h2>" + ul("超时 100,000 VND/小时，超里程 10,000 VND/公里。", "过路费、停车费按实际结算(机场接机价含机场停车费)。", "跨省行程按线路报价。") + "<h2>如何获得准确报价</h2><p>把日期、上车地点、行程、人数和行李通过 WhatsApp 或 Telegram 发给我们。</p>",
               [("价格含司机吗？", "含司机、定额内燃油和保险。"), ("可以只订半天吗？", "可以，5 小时 2,000,000 VND。")]),
    }),
    "business-transport": ("noi-that-ghe-hang2-02", {
        "en": ("Corporate Car with Driver in Ho Chi Minh City", "Chauffeur service for foreign companies in Ho Chi Minh City: airport pickup, expert and visitor transport, factory visits and monthly contracts.",
               "<p>For companies hosting engineers, managers or visitors from overseas.</p><h2>Typical uses</h2>" + ul("Airport pickup with a name board.", "Factory visits in Binh Duong, Dong Nai and Long An.", "Events and client meetings.", "Daily commuting for resident experts.") + "<h2>Rates</h2>" + table(["Plan", "Price"], [["Full day (10 h / 100 km)", V[3]], ["Monthly, dedicated driver (min. 3 months, 2,500 km)", V[4]]]) + "<h2>Agree before you start</h2><p>Contact person, pickup points, communication language, billing cycle and the documents your accounting team needs.</p>",
               [("Can you pick up at the airport and drive to a factory?", "Yes. Send the flight number and factory address."), ("Do you offer monthly rental?", "Yes, 60,000,000 VND per month with a minimum of 3 months.")]),
        "ko": ("호치민 법인 출장·주재원 차량 서비스", "호치민 진출 기업을 위한 기사 포함 차량: 공항 픽업, 주재원·방문객 이동, 공장 방문, 월 단위 계약.",
               "<p>본사 방문객, 엔지니어, 주재원을 맞는 기업을 위한 안내입니다.</p><h2>주요 이용 사례</h2>" + ul("이름표 공항 픽업.", "빈즈엉·동나이·롱안 공장 방문.", "행사와 거래처 미팅.", "주재원 출퇴근.") + "<h2>요금</h2>" + table(["상품", "요금"], [["일일 (10시간/100km)", V[3]], ["월 단위 전담 기사 (최소 3개월, 2,500km)", V[4]]]) + "<h2>시작 전 협의 사항</h2><p>담당자, 탑승 장소, 소통 언어, 정산 주기, 회계에 필요한 증빙 서류.</p>",
               [("공항 픽업 후 바로 공장으로 갈 수 있나요?", "네. 항공편명과 공장 주소를 알려주세요."), ("월 단위 계약이 가능한가요?", "네. 월 60,000,000 VND, 최소 3개월입니다.")]),
        "zh": ("胡志明市企业商务用车(带司机)", "面向胡志明市外资企业的带司机用车：机场接机、专家与访客接送、工厂拜访、按月合同。",
               "<p>适合接待总部访客、工程师和常驻人员的企业。</p><h2>常见用途</h2>" + ul("举牌接机。", "平阳、同奈、隆安工厂拜访。", "活动与客户会面。", "常驻专家日常通勤。") + "<h2>价格</h2>" + table(["方案", "价格"], [["全天(10小时/100公里)", V[3]], ["按月固定司机(至少3个月，2,500公里)", V[4]]]) + "<h2>开始前请确认</h2><p>对接人、上车地点、沟通语言、结算周期，以及财务需要的单据。</p>",
               [("接机后可以直接去工厂吗？", "可以，请告知航班号和工厂地址。"), ("可以按月签约吗？", "可以，每月 60,000,000 VND，至少 3 个月。")]),
    }),
}

# Đề mục bổ sung cho trang đã có (từ khóa đã có trang đích, không viết bài trùng)
EXTRA = {
    "thue-xe-tu-lai.html": ("Thuê Xe 7 Chỗ Tự Lái Tại TP.HCM", "Gói <strong>thuê xe 7 chỗ tự lái</strong> dùng Kia Carnival giá 1.800.000đ/ngày, định mức 300km, cần CCCD, GPLX hạng B và đặt cọc 15.000.000đ hoặc thế chấp xe máy/sổ đỏ."),
    "bang-gia.html": ("Giá Thuê Xe 7 Chỗ Có Tài Xế Bao Nhiêu Tiền?", "<strong>Giá thuê xe 7 chỗ</strong> Kia Carnival có tài xế: 2.000.000đ/5 giờ, 2.500.000đ/ngày (10 giờ/100km), đón sân bay 1.200.000đ, tiễn 1.000.000đ."),
    "dua-don-san-bay.html": ("Xe 7 Chỗ Đi Sân Bay Tân Sơn Nhất", "Cần <strong>xe 7 chỗ đi sân bay</strong> hoặc tìm đơn vị <strong>cho thuê xe đưa đón sân bay</strong>? Gửi giờ bay, địa chỉ và số vali để được xếp xe Carnival phù hợp."),
    "bang-gia-thue-xe-carnival-di-tinh.html": ("Thuê Xe Đi Tỉnh, Thuê Xe Liên Tỉnh Có Tài Xế", "Dịch vụ <strong>thuê xe đi tỉnh</strong> và <strong>thuê xe liên tỉnh</strong> xuất phát từ TP.HCM bằng Kia Carnival 7-8 chỗ: gửi điểm đón, điểm đến, ngày đi và ngày về để nhận báo giá trước khi chốt."),
}


def write(path, text):
    nl = "\r\n" if path.exists() and b"\r\n" in path.read_bytes() else "\n"
    path.write_text(text, encoding="utf-8", newline=nl)


def render(lang, slug, img, data):
    title, desc, body, faqs = data
    u, code = UI[lang], LANGS[lang]
    shell = (ROOT / lang / "index.html").read_text(encoding="utf-8")
    url = f"{BASE}/{lang}/{slug}.html"
    head = shell[:shell.index("<title>")]
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}/{l}/{slug}.html">\n' for l, c in LANGS.items())
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "inLanguage": code, "headline": title, "description": desc,
           "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": url, "image": f"{BASE}/images/xe/{img}.jpg",
           "author": {"@type": "Organization", "name": "Thuê Xe Kia Carnival VIP"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": code, "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    meta = (f'<title>{html.escape(title)}</title>\n<meta name="description" content="{html.escape(desc)}">\n<link rel="canonical" href="{url}">\n{alts}'
            f'<meta property="og:type" content="article">\n<meta property="og:title" content="{html.escape(title)}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{BASE}/images/xe/{img}.jpg">\n<link rel="icon" href="/images/favicon.svg" type="image/svg+xml">\n<link rel="stylesheet" href="/css/style.css">\n'
            + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld) + "</head>\n<body>\n\n")
    header = shell[shell.index('<header class="site-header">'):shell.index("</header>") + 9]
    header = re.sub(r'\s*<nav class="main-nav".*?</nav>', "", header, flags=re.S)
    header = re.sub(r'\s*<button class="nav-toggle"[^>]*>.*?</button>', "", header)
    for l in LANGS:
        header = header.replace(f'<a href="/{l}/" ', f'<a href="/{l}/{slug}.html" ').replace(f'<a href="/{l}/{slug}.html" class="brand">', f'<a href="/{l}/" class="brand">')
    header = header.replace(f'<a href="/{lang}/{slug}.html" class="brand">', f'<a href="/{lang}/" class="brand">')
    rel = "".join(f'<li><a href="/{lang}/{s}.html">{d[1][lang][0]}</a></li>' for s, d in ARTICLES.items() if s != slug)
    main = f"""
<section class="section">
  <div class="container">
    <article class="prose" style="max-width:820px; margin-inline:auto;">
      <div class="post-meta"><a href="/{lang}/">{u['home']}</a> · {u['guide']} · {DATE}</div>
      <h1 class="h2" style="margin-top:14px; text-transform:none; line-height:1.35;">{title}</h1>
      <div class="thumb" style="margin-top:26px;"><picture><source type="image/webp" srcset="/images/xe/{img}-480.webp 480w, /images/xe/{img}-800.webp 800w" sizes="(max-width:640px) 100vw, 760px"><img src="/images/xe/{img}.jpg" alt="{html.escape(title)}" width="956" height="1276" decoding="async"></picture></div>
{body}
<div class="inline-cta">
  <p class="inline-cta__t">{u['cta']}</p>
  <div class="inline-cta__btns"><a href="https://wa.me/84906868764" class="btn btn--ember" target="_blank" rel="noopener">WhatsApp</a> <a href="https://t.me/+84906868764" class="btn btn--ghost" target="_blank" rel="noopener">Telegram</a> <a href="#dat-xe" class="btn btn--ghost" data-booking="giua_bai">{u['form']}</a></div>
</div>
<h2>{u['faq']}</h2>
{"".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)}
<h2>{u['more']}</h2>
<ul>{rel}</ul>
    </article>
  </div>
</section>

"""
    write(ROOT / lang / f"{slug}.html", head + meta + header + main + shell[shell.index('<footer class="site-footer">'):])


for slug, (img, langs) in ARTICLES.items():
    for lang, data in langs.items():
        render(lang, slug, img, data)

for lang in LANGS:
    path = ROOT / lang / "index.html"
    t = path.read_text(encoding="utf-8")
    cards = "".join(f'      <a href="/{lang}/{s}.html" class="related-guide"><span>{UI[lang]["guide"]}</span>{d[1][lang][0]}</a>\n' for s, d in ARTICLES.items() if f"/{lang}/{s}.html" not in t)
    if 'class="related-guides__grid"' in t:
        i = t.index("    </div>", t.index('class="related-guides__grid"'))
        t = t[:i] + cards + t[i:]
    else:
        i = t.index('<section class="cta-band"')
        t = t[:i] + f'<section class="section section--tight related-guides">\n  <div class="container">\n    <span class="eyebrow">{UI[lang]["guide"]}</span>\n    <div class="related-guides__grid">\n{cards}    </div>\n  </div>\n</section>\n\n' + t[i:]
    write(path, t)

for name, (h2, p) in EXTRA.items():
    path = ROOT / name
    t = path.read_text(encoding="utf-8")
    if h2 in t:
        continue
    i = t.index("<!-- internal-links:start -->")
    block = f'<section class="section section--tight">\n  <div class="container">\n    <h2 class="h2">{h2}</h2>\n    <p class="lede" style="max-width:70ch; margin-top:14px;">{p}</p>\n  </div>\n</section>\n\n'
    write(path, t[:i] + block + t[i:])

sm = ROOT / "sitemap.xml"
t = sm.read_text(encoding="utf-8")
for slug in ARTICLES:
    for lang in LANGS:
        loc = f"{BASE}/{lang}/{slug}.html"
        if loc not in t:
            t = t.replace("</urlset>", f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{DATE}</lastmod>\n    <priority>0.6</priority>\n  </url>\n</urlset>")
write(sm, t)
print("ok")
