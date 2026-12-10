"""Chèn khối link "Thuê xe Carnival tự lái Tết theo quận" (idempotent) vào hub Tết, trang tự lái, dịch vụ và 22 trang quận.
Chạy lại sau mỗi lần sinh lại trang quận bằng area_tool:  python -X utf8 tools/district_links.py .
"""
import sys, re
from pathlib import Path
ROOT = Path(sys.argv[1])
D = [("quan-1", "Quận 1"), ("quan-2", "Quận 2"), ("quan-3", "Quận 3"), ("quan-4", "Quận 4"), ("quan-5", "Quận 5"),
     ("quan-6", "Quận 6"), ("quan-7", "Quận 7"), ("quan-8", "Quận 8"), ("quan-10", "Quận 10"), ("quan-11", "Quận 11"),
     ("quan-12", "Quận 12"), ("tan-binh", "Tân Bình"), ("tan-phu", "Tân Phú"), ("phu-nhuan", "Phú Nhuận"),
     ("binh-thanh", "Bình Thạnh"), ("go-vap", "Gò Vấp"), ("thu-duc", "Thủ Đức"), ("binh-tan", "Bình Tân"),
     ("binh-chanh", "Bình Chánh"), ("hoc-mon", "Hóc Môn"), ("cu-chi", "Củ Chi"), ("nha-be", "Nhà Bè")]
for s, _ in D:
    assert (ROOT / f"thue-xe-carnival-tu-lai-{s}.html").exists(), s


def section(cur=None):
    links = "\n".join(f'      <a href="/thue-xe-carnival-tu-lai-{s}.html">Tự lái Tết {n}</a>'
                      for s, n in D if s != cur)
    return f"""<!-- district-links:start -->
<section class="section section--tight">
  <div class="container">
    <span class="eyebrow">Giao xe tận nơi toàn TP.HCM</span>
    <h2 class="h2" style="margin-top:12px;">Thuê Xe Carnival Tự Lái Tết Theo Quận</h2>
    <div class="district-links">
{links}
    </div>
  </div>
</section>
<!-- district-links:end -->

"""


targets = ["thue-xe-tet-2027.html", "thue-xe-tu-lai.html", "dich-vu.html"] + [f"thue-xe-carnival-tu-lai-{s}.html" for s, _ in D]
for name in targets:
    p = ROOT / name
    raw = p.read_bytes()
    nl = "\r\n" if b"\r\n" in raw else "\n"
    t = raw.decode("utf-8").replace("\r\n", "\n")
    t = re.sub(r"<!-- district-links:start -->.*?<!-- district-links:end -->\n\n", "", t, flags=re.S)
    cur = name[len("thue-xe-carnival-tu-lai-"):-5] if name.startswith("thue-xe-carnival-tu-lai-") else None
    i = t.index('<section class="cta-band">')
    t = t[:i] + section(cur) + t[i:]
    p.write_text(t, encoding="utf-8", newline=nl)
    print("ok", name)
