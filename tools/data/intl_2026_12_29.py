"""Golf transfer en/ko/zh (29/12/2026). Chạy: python -X utf8 tools/data/intl_2026_12_29.py"""
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE / "intl_2026_12_17.py").read_text(encoding="utf-8")
src = src[:src.index("\nfor slug, (img, langs) in ARTICLES.items():")]
src = src.replace("for s, d in ARTICLES.items() if s != slug)", "for s, d in ARTICLES.items() if s != slug and lang in d[1])")
ns = {"__file__": str(HERE / "intl_2026_12_17.py")}
exec(compile(src, "i17", "exec"), ns)
ROOT, BASE, UI, LANGS = ns["ROOT"], ns["BASE"], ns["UI"], ns["LANGS"]
table, ul, write, render = ns["table"], ns["ul"], ns["write"], ns["render"]
ns["DATE"] = "2026-12-29"
W = "https://wa.me/84906868764"
wa = f'<a href="{W}" target="_blank" rel="noopener">WhatsApp</a>'

NEW = {"golf-transfer-saigon": ("ngoai-that-trang-cop-sau-mo-01", {
 "en": ("Golf Transfer in Ho Chi Minh City: Private Car with Driver for Your Group and Clubs",
        "Private 7-seat car with driver to golf courses around Saigon, Binh Duong and Long Thanh. Space for 4 golf bags, waiting during your round, prices from 2,000,000 VND.",
        "<p>Golf courses around Ho Chi Minh City are spread out, and a group with clubs does not fit in a normal taxi. A private Kia Carnival with driver takes your group and bags there, waits during the round and brings you back.</p>"
        "<h2>Space for your clubs</h2><p>With the third row folded, a Carnival normally takes four golf bags plus shoes and small bags for four players. Tell us the number of bags and players when you book. See also " + "<a href=\"/en/luggage-space.html\">how much luggage fits in a Carnival</a>.</p>"
        "<h2>Courses people usually ask about</h2>" + ul("Inside the city and Thu Duc: Tan Son Nhat, Thu Duc and Vietnam Golf &amp; Country Club.", "Binh Duong: Song Be and Twin Doves.", "Dong Nai: Long Thanh Golf, convenient if you combine it with " + '<a href="/en/airport-pickup.html">an airport transfer</a>' + ".") +
        "<h2>Prices</h2>" + table(["Package (Kia Carnival with driver)", "Price"], [["5 hours: 9 holes or a nearby course", "2,000,000 VND"], ["Full day (10 hours / 100 km): 18 holes with lunch", "2,500,000 VND"], ["Airport pickup", "1,200,000 VND"]]) +
        "<p>Extra time is 100,000 VND per hour and extra distance 10,000 VND per km. For four players the full-day rate works out at about 625,000 VND each. Green fees, caddies, tolls and parking are not included. A 30% deposit holds the car and the rest is paid after the trip.</p>"
        "<h2>How to book</h2><p>Send us on " + wa + " the course name, tee-off time, pickup addresses, the number of players and bags. We recommend arriving 30 to 45 minutes before tee-off.</p>",
        [("How many golf bags fit in a Carnival?", "Usually four with the third row folded. Tell us the number of players and bags."), ("Does the driver wait during the round?", "Yes. Waiting time is included in the hourly or full-day package."), ("Can you pick us up at the airport and take us to the course?", "Yes. Send the flight number and the course name.")]),
 "ko": ("호치민 골프 이동 차량 대절: 골프백 4개, 기사 대기 포함",
        "호치민 근교, 빈즈엉, 롱탄 골프장까지 7인승 기사 포함 차량. 골프백 4개 적재, 라운드 중 대기, 요금 2,000,000 VND부터.",
        "<p>호치민 주변 골프장은 흩어져 있고, 골프백을 든 일행이 일반 택시에 타기는 어렵습니다. 기아 카니발 기사 포함 차량은 일행과 골프백을 태우고 라운드 동안 대기한 뒤 돌아옵니다.</p>"
        "<h2>골프백 적재</h2><p>3열을 접으면 보통 4인 골프백 4개와 신발, 보스턴백을 실을 수 있습니다. 예약 시 인원과 골프백 수를 알려주세요. " + '<a href="/ko/luggage-space.html">카니발 적재 공간 안내</a>' + "도 참고하세요.</p>"
        "<h2>문의가 많은 골프장</h2>" + ul("시내·투득: 탄손낫, 투득, 베트남 골프 &amp; 컨트리클럽", "빈즈엉: 송베, 트윈도브스", "동나이: 롱탄 골프장, " + '<a href="/ko/airport-pickup.html">공항 픽업</a>' + "과 연계하기 편리") +
        "<h2>요금</h2>" + table(["패키지 (카니발 기사 포함)", "요금"], [["5시간: 9홀 또는 가까운 골프장", "2,000,000 VND"], ["일일(10시간/100km): 18홀과 점심", "2,500,000 VND"], ["공항 픽업", "1,200,000 VND"]]) +
        "<p>초과 시간은 시간당 100,000 VND, 초과 거리는 km당 10,000 VND입니다. 4명이면 일일 요금은 1인당 약 625,000 VND입니다. 그린피, 캐디피, 통행료, 주차비는 별도입니다. 예약금 30%로 차량을 확보하고 나머지는 이용 후 결제합니다.</p>"
        "<h2>예약 방법</h2><p>" + wa + "으로 골프장 이름, 티오프 시간, 픽업 주소, 인원과 골프백 수를 보내주세요. 티오프 30~45분 전 도착을 권장합니다.</p>",
        [("카니발에 골프백이 몇 개 들어가나요?", "3열을 접으면 보통 4개입니다. 인원과 골프백 수를 알려주세요."), ("라운드 동안 기사가 기다리나요?", "네. 대기 시간은 시간제 또는 일일 패키지에 포함됩니다."), ("공항에서 바로 골프장으로 갈 수 있나요?", "가능합니다. 항공편명과 골프장 이름을 알려주세요.")]),
 "zh": ("胡志明市高尔夫球场接送包车：可放4个球包，司机全程等候",
        "7座带司机包车前往胡志明市周边、平阳和隆城球场。可放 4 个球包，打球期间等候，价格 2,000,000 VND 起。",
        "<p>胡志明市周边的球场比较分散，带球包的团队也很难挤进普通出租车。起亚嘉华带司机包车可载全队和球包，打球期间等候，结束后送您返回。</p>"
        "<h2>球包空间</h2><p>放倒第三排后，一般可放 4 个球包，以及四位球友的球鞋和随身包。预订时请告知人数和球包数量。另见" + '<a href="/zh/luggage-space.html">嘉华能放多少行李</a>' + "。</p>"
        "<h2>常被询问的球场</h2>" + ul("市区和守德：新山一、守德、越南高尔夫乡村俱乐部", "平阳：松北（Song Be）、双鸽（Twin Doves）", "同奈：隆城高尔夫，可与" + '<a href="/zh/airport-pickup.html">机场接机</a>' + "连线") +
        "<h2>价格</h2>" + table(["套餐（嘉华带司机）", "价格"], [["5 小时：9 洞或近处球场", "2,000,000 VND"], ["全天（10小时/100公里）：18 洞加午餐", "2,500,000 VND"], ["机场接机", "1,200,000 VND"]]) +
        "<p>超时每小时 100,000 VND，超里程每公里 10,000 VND。四位球友分摊，全天价约每人 625,000 VND。果岭费、球童费、过路费和停车费另计。支付 30% 订金保留车辆，其余行程结束后支付。</p>"
        "<h2>如何预订</h2><p>请通过 " + wa + " 发送球场名称、开球时间、接送地址、人数和球包数量。建议开球前 30 到 45 分钟到达。</p>",
        [("嘉华能放几个球包？", "放倒第三排后一般为 4 个。请告知人数和球包数。"), ("打球期间司机会等吗？", "会。等候时间包含在按时或全天套餐内。"), ("可以机场接机后直接去球场吗？", "可以，请发送航班号和球场名称。")]),
})}

ARTICLES = ns["ARTICLES"]; ARTICLES.update(NEW)
for slug, (img, langs) in NEW.items():
    for lang, data in langs.items():
        render(lang, slug, img, data)
for lang in LANGS:
    path = ROOT / lang / "index.html"
    t = path.read_text(encoding="utf-8")
    cards = "".join(f'      <a href="/{lang}/{s}.html" class="related-guide"><span>{UI[lang]["guide"]}</span>{d[1][lang][0]}</a>\n' for s, d in NEW.items() if f"/{lang}/{s}.html" not in t)
    if cards:
        i = t.index("    </div>", t.index('class="related-guides__grid"'))
        write(path, t[:i] + cards + t[i:])
sm = ROOT / "sitemap.xml"; t = sm.read_text(encoding="utf-8"); add = ""
for s, d in NEW.items():
    for lang in d[1]:
        u = f"{BASE}/{lang}/{s}.html"
        if u not in t:
            add += f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-29</lastmod>\n    <priority>0.6</priority>\n  </url>\n"
sm.write_text(t.replace("</urlset>", add + "</urlset>"), encoding="utf-8")
print("ok")
