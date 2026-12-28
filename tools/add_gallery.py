"""Chèn thư viện ảnh đội xe (đen + trắng) vào trang chủ, Đội xe và trang en/ko/zh. Chạy lại an toàn."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
ROOT = Path(__file__).resolve().parents[1]
S = "ngoai-that-trang-"; N = "noi-that-trang-"
CAPS = {
 "vi": {
  S+"goc-34-01": "Kia Carnival màu trắng đỗ dưới giàn hoa, nhìn góc 3/4 phía trước",
  S+"truoc-01": "Đầu xe Kia Carnival màu trắng với lưới tản nhiệt lớn và đèn LED",
  S+"showroom-01": "Kia Carnival màu trắng đỗ trước toà nhà kính, biển số TP.HCM",
  S+"sau-01": "Đuôi xe Kia Carnival màu trắng với cốp sau rộng",
  S+"truoc-02": "Kia Carnival màu trắng nhìn chính diện trong bãi đỗ có mái che",
  S+"cop-sau-mo-01": "Cốp sau Kia Carnival mở rộng, khoang chứa hành lý phía sau hàng ghế 3",
  S+"cua-truot-mo-01": "Cửa trượt Kia Carnival mở rộng, thấy rõ hai hàng ghế bên trong",
  S+"nghieng-01": "Kia Carnival màu trắng nhìn ngang, mở cửa trước và cửa trượt",
  N+"taplo-ghe-truoc-01": "Khoang lái và hai ghế trước Kia Carnival nhìn từ hàng ghế sau",
  N+"ghe-hang2-01": "Hai ghế captain hàng 2 Kia Carnival bọc da cam nhìn qua cửa trượt",
  N+"cabin-01": "Hai ghế hàng 2 bọc da cam và táp-lô Kia Carnival nhìn từ cuối xe",
  N+"ghe-hang2-02": "Ghế captain hàng 2 ngả lưng, có bệ đỡ chân và nút chỉnh điện",
  N+"cabin-02": "Toàn cảnh khoang cabin Kia Carnival: ghế hàng 2 da cam, bệ giữa và màn hình táp-lô",
  N+"ghe-hang2-03": "Ghế hàng 2 và bệ tỳ tay giữa, có sẵn chai nước cho khách"},
 "en": {
  S+"goc-34-01": "White Kia Carnival parked under a flower trellis, front three-quarter view",
  S+"truoc-01": "Front of the white Kia Carnival with large grille and LED headlights",
  S+"showroom-01": "White Kia Carnival parked in front of a glass building, Ho Chi Minh City plate",
  S+"sau-01": "Rear of the white Kia Carnival with a wide tailgate",
  S+"truoc-02": "White Kia Carnival seen head-on in a covered car park",
  S+"cop-sau-mo-01": "Open tailgate showing the luggage space behind the third row",
  S+"cua-truot-mo-01": "Sliding door open, showing the seats inside the Kia Carnival",
  S+"nghieng-01": "White Kia Carnival side view with front and sliding doors open",
  N+"taplo-ghe-truoc-01": "Driver's area and front seats seen from the rear rows",
  N+"ghe-hang2-01": "Second-row captain seats in orange-tan leather, seen through the sliding door",
  N+"cabin-01": "Second-row seats and dashboard seen from the back of the car",
  N+"ghe-hang2-02": "Reclined second-row captain seat with leg rest and electric controls",
  N+"cabin-02": "Cabin overview: orange leather second-row seats, centre console and dashboard screen",
  N+"ghe-hang2-03": "Second-row seats and centre armrest with bottled water ready"},
 "ko": {
  S+"goc-34-01": "꽃 덩굴 아래 주차된 흰색 기아 카니발, 전면 3/4 각도",
  S+"truoc-01": "큰 그릴과 LED 헤드라이트가 돋보이는 흰색 카니발 전면",
  S+"showroom-01": "유리 건물 앞에 서 있는 흰색 카니발(호치민 번호판)",
  S+"sau-01": "트렁크가 넓은 흰색 카니발 후면",
  S+"truoc-02": "지붕 있는 주차장에서 본 흰색 카니발 정면",
  S+"cop-sau-mo-01": "3열 뒤 짐 공간이 보이는 열린 트렁크",
  S+"cua-truot-mo-01": "슬라이딩 도어를 열어 내부 좌석이 보이는 카니발",
  S+"nghieng-01": "앞문과 슬라이딩 도어를 연 흰색 카니발 측면",
  N+"taplo-ghe-truoc-01": "뒷좌석에서 본 카니발 운전석과 앞좌석",
  N+"ghe-hang2-01": "슬라이딩 도어 너머로 보이는 2열 오렌지 가죽 캡틴 시트",
  N+"cabin-01": "차량 뒤쪽에서 본 2열 시트와 대시보드",
  N+"ghe-hang2-02": "다리 받침과 전동 조절 버튼이 있는 2열 캡틴 시트(젖힌 모습)",
  N+"cabin-02": "객실 전경: 2열 오렌지 가죽 시트, 센터 콘솔, 대시보드 화면",
  N+"ghe-hang2-03": "2열 시트와 센터 암레스트, 준비된 생수"},
 "zh": {
  S+"goc-34-01": "停在花架下的白色起亚嘉华，前侧45度视角",
  S+"truoc-01": "白色嘉华车头，大尺寸格栅与LED大灯",
  S+"showroom-01": "停在玻璃建筑前的白色嘉华（胡志明市车牌）",
  S+"sau-01": "白色嘉华车尾，后备箱宽大",
  S+"truoc-02": "有顶停车场内正面拍摄的白色嘉华",
  S+"cop-sau-mo-01": "后备箱打开，可见第三排后方的行李空间",
  S+"cua-truot-mo-01": "嘉华滑门打开，可见车内座椅",
  S+"nghieng-01": "白色嘉华侧面，前门与滑门同时打开",
  N+"taplo-ghe-truoc-01": "从后排看嘉华驾驶区与前排座椅",
  N+"ghe-hang2-01": "透过滑门看到的第二排橙棕色真皮航空座椅",
  N+"cabin-01": "从车尾看第二排座椅与中控台",
  N+"ghe-hang2-02": "第二排航空座椅放倒状态，带脚托与电动调节键",
  N+"cabin-02": "车厢全景：第二排橙色真皮座椅、中央扶手与中控屏",
  N+"ghe-hang2-03": "第二排座椅与中央扶手，备有瓶装水"},
}
SUFFIX = {"vi": "thuê xe Carnival TPHCM", "en": "Kia Carnival car hire in Ho Chi Minh City", "ko": "호치민 카니발 렌트", "zh": "胡志明市嘉华包车"}
TEXT = {
 "vi": ("Đội xe thực tế", "Kia Carnival Đen Và Trắng: Xe Thật, Ảnh Thật",
        "Đội xe có Kia Carnival màu đen và màu trắng, ghế captain bọc da cam đất. Bấm vào ảnh để xem rõ từng chi tiết.",
        "Màu xe bàn giao phụ thuộc lịch xe trống. Nếu thích màu nào, bạn ghi chú khi đặt xe để chúng tôi sắp xếp nếu có thể."),
 "en": ("Our cars", "Black and White Kia Carnival: Real Cars, Real Photos",
        "Our fleet includes black and white Kia Carnivals with tan-orange leather captain seats. Tap a photo to enlarge it.",
        "The colour you get depends on availability. Tell us your preference on WhatsApp and we will do our best to match it."),
 "ko": ("실제 차량", "블랙·화이트 기아 카니발, 실제 차량 사진",
        "블랙과 화이트 카니발이 있으며 2열은 오렌지 가죽 캡틴 시트입니다. 사진을 누르면 크게 볼 수 있습니다.",
        "배차 색상은 차량 일정에 따라 달라질 수 있습니다. WhatsApp으로 원하시는 색상을 알려주시면 가능한 한 맞춰 드립니다."),
 "zh": ("实拍车辆", "黑白两色起亚嘉华，真车实拍",
        "车队有黑色和白色嘉华，第二排为橙棕色真皮航空座椅。点击图片可放大查看。",
        "实际派车颜色视档期而定。请通过 WhatsApp 告知您偏好的颜色，我们会尽量安排。"),
}
HOME = [(S+"goc-34-01","tall"),(S+"nghieng-01","wide"),(S+"cop-sau-mo-01",""),(N+"ghe-hang2-02",""),(N+"cabin-02","wide"),
        (S+"truoc-01",""),(N+"ghe-hang2-01","wide"),(N+"cabin-01","")]
FULL = [(S+"goc-34-01","tall"),(S+"nghieng-01","wide"),(N+"ghe-hang2-01","wide"),(S+"cop-sau-mo-01","tall"),(S+"truoc-01",""),
        (N+"cabin-02","wide"),(S+"sau-01",""),(N+"ghe-hang2-02",""),(S+"cua-truot-mo-01","wide"),(N+"taplo-ghe-truoc-01","wide"),
        (N+"cabin-01",""),(N+"ghe-hang2-03","wide")]


def gallery(lang, items, h2tag="h2"):
    eb, h, lede, note = TEXT[lang]
    sizes = "(max-width:980px) 50vw, 25vw"
    a = []
    for name, cls in items:
        cap = CAPS[lang][name]
        alt = f"{cap} – {SUFFIX[lang]}"
        ss = "(max-width:980px) 100vw, 50vw" if cls == "wide" else sizes
        a.append(f'<a href="/images/xe/{name}-full.webp" data-cap="{cap}" class="{cls}"><picture><source type="image/webp" srcset="/images/xe/{name}-480.webp 480w, /images/xe/{name}-800.webp 800w" sizes="{ss}">'
                 f'<img src="/images/xe/{name}.jpg" alt="{alt}" width="800" height="600" loading="lazy" decoding="async"></picture><span>{cap}</span></a>')
    return (f'<!-- fleet-gallery -->\n<section class="section" id="fleet-gallery">\n  <div class="container">\n    <span class="eyebrow">{eb}</span>\n'
            f'    <{h2tag} class="h2" style="margin-top:14px;">{h}</{h2tag}>\n    <p class="lede" style="margin-top:14px;">{lede}</p>\n'
            f'    <div class="fleet-gallery">\n      ' + "\n      ".join(a) + f'\n    </div>\n    <p class="fleet-note">{note}</p>\n  </div>\n</section>\n\n')


def rd(p):
    b = p.read_bytes(); return b.decode("utf-8").replace("\r\n", "\n"), b"\r\n" in b
def wr(p, t, c): p.write_bytes((t.replace("\n", "\r\n") if c else t).encode("utf-8"))


def put(path, block, marker):
    t, c = rd(path)
    if "<!-- fleet-gallery -->" in t:
        print("skip", path); return
    i = t.index(marker) if not marker.startswith("rfind:") else t.rfind("<section", 0, t.index(marker[6:]))
    wr(path, t[:i] + block + t[i:], c); print("ok", path)


put(ROOT / "index.html", gallery("vi", HOME), '<section class="section" id="bang-gia">')
put(ROOT / "doi-xe.html", gallery("vi", FULL), "rfind:Cấu Hình Chi Tiết</h2>")
for l in ("en", "ko", "zh"):
    put(ROOT / l / "index.html", gallery(l, HOME), '<section class="section section--tight related-guides">')
