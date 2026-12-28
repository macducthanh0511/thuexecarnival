"""Đưa ảnh xe trắng vào blog + trang khu vực, viết lại alt theo từng trang.
Chạy: python -X utf8 tools/refresh_images.py   (chạy lại nhiều lần vẫn an toàn)"""
import re, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://www.thuexekiacarnival.vn"

# (rộng, cao, mô tả ngắn dùng làm figcaption và đầu alt)
W = {
 "ngoai-that-trang-goc-34-01": (960, 1280, "Kia Carnival màu trắng đỗ dưới giàn hoa, nhìn góc 3/4 phía trước"),
 "ngoai-that-trang-truoc-01": (960, 1280, "Đầu xe Kia Carnival màu trắng với lưới tản nhiệt lớn và đèn LED"),
 "ngoai-that-trang-showroom-01": (960, 1280, "Kia Carnival màu trắng đỗ trước toà nhà kính, biển số TP.HCM"),
 "ngoai-that-trang-sau-01": (960, 1280, "Đuôi xe Kia Carnival màu trắng với cốp sau rộng"),
 "ngoai-that-trang-truoc-02": (961, 1280, "Kia Carnival màu trắng nhìn chính diện trong bãi đỗ có mái che"),
 "ngoai-that-trang-cop-sau-mo-01": (961, 1280, "Cốp sau Kia Carnival mở rộng, khoang chứa hành lý phía sau hàng ghế 3"),
 "ngoai-that-trang-cua-truot-mo-01": (1280, 961, "Cửa trượt Kia Carnival mở rộng, thấy rõ hai hàng ghế bên trong"),
 "ngoai-that-trang-nghieng-01": (1280, 961, "Kia Carnival màu trắng nhìn ngang, mở cửa trước và cửa trượt"),
 "noi-that-trang-taplo-ghe-truoc-01": (1280, 960, "Khoang lái và hai ghế trước Kia Carnival nhìn từ hàng ghế sau"),
 "noi-that-trang-ghe-hang2-01": (1280, 960, "Hai ghế captain hàng 2 Kia Carnival bọc da cam nhìn qua cửa trượt"),
 "noi-that-trang-cabin-01": (960, 1280, "Hai ghế hàng 2 bọc da cam và táp-lô Kia Carnival nhìn từ cuối xe"),
 "noi-that-trang-ghe-hang2-02": (960, 1280, "Ghế captain hàng 2 ngả lưng, có bệ đỡ chân và nút chỉnh điện"),
 "noi-that-trang-cabin-02": (1280, 961, "Toàn cảnh khoang cabin Kia Carnival: ghế hàng 2 da cam, bệ giữa và màn hình táp-lô"),
 "noi-that-trang-ghe-hang2-03": (1280, 961, "Ghế hàng 2 và bệ tỳ tay giữa, có sẵn chai nước cho khách"),
}
CAPB = {
 "ngoai-that-goc-34-01": "Kia Carnival VIP màu đen, xe được rửa sạch trước mỗi chuyến",
 "ngoai-that-goc-34-02": "Đầu xe Kia Carnival với lưới tản nhiệt lớn, đèn LED sắc nét",
 "ngoai-that-goc-34-03": "Góc 3/4 Kia Carnival VIP, phía sau là các toà nhà trung tâm TP.HCM",
 "ngoai-that-goc-34-04": "Kia Carnival VIP sẵn sàng khởi hành cho chuyến đi trong ngày",
 "ngoai-that-nghieng-01": "Thân xe dài, cửa trượt hai bên giúp lên xuống dễ dàng",
 "noi-that-ghe-hang2-01": "Ghế hàng 2 dạng captain seat bọc da cam đất, có bệ đỡ chân",
 "noi-that-ghe-hang2-02": "Hai ghế thương gia hàng 2 tách rời, ngả lưng thoải mái",
 "noi-that-ghe-hang2-03": "Lối đi giữa hai ghế hàng 2, ra vào hàng 3 không cần gập ghế",
 "noi-that-ghe-truoc-01": "Khoang trước bọc da, cửa kính lớn quan sát thoáng",
 "noi-that-khoang-cabin-01": "Nhìn từ cốp sau: ba hàng ghế, đủ chỗ cho 7-8 người",
 "noi-that-khoang-cabin-02": "Khoang hành khách nhìn từ hàng ghế 2, nội thất da cam đất",
 "noi-that-taplo-01": "Khoang lái Kia Carnival nhìn từ ghế tài xế",
}
DIM = {k: (v[0], v[1]) for k, v in W.items()}
for k in CAPB:
    DIM[k] = (1276, 956) if k in {"ngoai-that-goc-34-01","ngoai-that-goc-34-02","ngoai-that-goc-34-03","ngoai-that-goc-34-04",
        "ngoai-that-nghieng-01","noi-that-ghe-hang2-02","noi-that-ghe-hang2-03","noi-that-taplo-01"} else (956, 1276)
DIM["ngoai-that-goc-34-05"] = (956, 1276); DIM["ngoai-that-sau-01"] = (956, 1276)
CAP = {**CAPB, **{k: v[2] for k, v in W.items()}}

BLACK_EXT = {"ngoai-that-goc-34-01","ngoai-that-goc-34-02","ngoai-that-goc-34-03","ngoai-that-goc-34-04","ngoai-that-goc-34-05",
             "ngoai-that-nghieng-01","ngoai-that-sau-01","ngoai-that-truoc-01","ngoai-that-truoc-02"}
G_EXT = ["ngoai-that-goc-34-01","ngoai-that-trang-goc-34-01","ngoai-that-goc-34-03","ngoai-that-trang-nghieng-01","ngoai-that-goc-34-04",
         "ngoai-that-trang-truoc-01","ngoai-that-nghieng-01","ngoai-that-trang-cua-truot-mo-01","ngoai-that-goc-34-02","ngoai-that-trang-truoc-02"]
G_INT = ["noi-that-ghe-hang2-01","noi-that-trang-ghe-hang2-01","noi-that-ghe-hang2-02","noi-that-trang-ghe-hang2-02","noi-that-ghe-hang2-03",
         "noi-that-trang-ghe-hang2-03","noi-that-khoang-cabin-01","noi-that-trang-cabin-01","noi-that-khoang-cabin-02","noi-that-trang-cabin-02",
         "noi-that-ghe-truoc-01","noi-that-trang-taplo-ghe-truoc-01","noi-that-taplo-01"]
HERO_BLOG = ["ngoai-that-trang-nghieng-01","ngoai-that-trang-goc-34-01","ngoai-that-trang-cua-truot-mo-01","ngoai-that-trang-truoc-01","ngoai-that-trang-truoc-02"]
HERO_AREA = ["ngoai-that-trang-goc-34-01","ngoai-that-trang-truoc-01","ngoai-that-trang-showroom-01","ngoai-that-trang-truoc-02","ngoai-that-trang-sau-01"]


def rd(p):
    b = p.read_bytes()
    return b.decode("utf-8").replace("\r\n", "\n"), b"\r\n" in b


def wr(p, t, crlf):
    p.write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))


def topic(t):
    h = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    s = re.sub(r"<[^>]+>", " ", h.group(1)) if h else ""
    s = re.sub(r"\s+", " ", s).replace("&amp;", "&").strip()
    s = re.split(r"\s[:–|—-]\s|:", s)[0].strip()
    if len(s) > 62:
        s = s[:62].rsplit(" ", 1)[0]
    return s


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def pic(i, alt, sizes, eager, indent="        "):
    w, h = DIM[i]
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture>\n{indent}  <source type="image/webp" srcset="/images/xe/{i}-480.webp 480w, /images/xe/{i}-800.webp 800w, /images/xe/{i}-full.webp {w}w" sizes="{sizes}">\n'
            f'{indent}  <img src="/images/xe/{i}.jpg" alt="{esc(alt)}" width="{w}" height="{h}" {load} decoding="async">\n{indent}</picture>')


def gpic(i, alt, sizes):
    w, h = DIM[i]
    return (f'<picture><source type="image/webp" srcset="/images/xe/{i}-480.webp 480w, /images/xe/{i}-800.webp 800w" sizes="{sizes}">'
            f'<img src="/images/xe/{i}.jpg" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture>')


HERO_RE = re.compile(r'<picture>\s*<source[^>]*>\s*<img src="/images/xe/([a-z0-9-]+)\.jpg" alt="([^"]*)"[^>]*loading="eager"[^>]*>\s*</picture>')
BAD = re.compile(r"đen|skyline|Bitexco|toà nhà|tòa nhà", re.I)


def swap_hero(t, slug, pool, sizes, k):
    m = HERO_RE.search(t)
    if not m or m.group(1) not in BLACK_EXT or k % 2:
        return t, None
    old, alt0 = m.group(1), m.group(2)
    new = "ngoai-that-trang-cop-sau-mo-01" if re.search(r"cốp|hành lý|quà", alt0, re.I) else pool[(k // 3) % len(pool)]
    if new == "ngoai-that-trang-cop-sau-mo-01" and pool is HERO_BLOG:
        pass
    alt = f"{CAP[new]} – {topic(t)}"
    ind = re.search(r"\n(\s*)<picture>", t[:m.start() + 20 + 1000][max(0, m.start() - 40):]) 
    block = pic(new, alt, sizes, True, "        ")
    t = t[:m.start()] + block + t[m.end():]
    t = t.replace(f"/images/xe/{old}.jpg\">", f"/images/xe/{new}.jpg\">", 2) if False else t
    t = re.sub(rf'(og:image" content="{re.escape(BASE)}/images/xe/){old}(\.jpg)', rf"\g<1>{new}\g<2>", t)
    t = re.sub(rf'("image": "{re.escape(BASE)}/images/xe/){old}(\.jpg")', rf"\g<1>{new}\g<2>", t)
    return t, (old, new, alt)


def rebuild_gallery(t, slug, hero):
    m = re.search(r'<div class="post-gallery">.*?</div>\n', t, re.S)
    if not m:
        return t
    k = zlib.crc32(slug.encode())
    ext = [e for e in G_EXT if e != hero]
    a = ext[k % len(ext)]
    b = G_INT[(k // 7) % len(G_INT)]
    tp = topic(t)
    g = ('<div class="post-gallery">\n'
         f'  <figure>{gpic(a, CAP[a] + " – " + tp, "(max-width:640px) 100vw, 470px")}<figcaption>{CAP[a]}</figcaption></figure>\n'
         f'  <figure>{gpic(b, CAP[b] + " – " + tp, "(max-width:640px) 100vw, 340px")}<figcaption>{CAP[b]}</figcaption></figure>\n'
         '</div>\n')
    return t[:m.start()] + g + t[m.end():]


def main():
    heroes = {}
    for p in sorted((ROOT / "blog").glob("*.html")):
        if p.name == "index.html":
            continue
        t, crlf = rd(p)
        slug = p.stem
        k = zlib.crc32(slug.encode())
        t, r = swap_hero(t, slug, HERO_BLOG, "(max-width:640px) 100vw, 760px", k)
        cur = HERO_RE.search(t)
        hero = cur.group(1) if cur else ""
        if r:
            heroes[slug] = r
        t = rebuild_gallery(t, slug, hero)
        wr(p, t, crlf)
    # blog index: đồng bộ ảnh thẻ với ảnh hero mới
    p = ROOT / "blog" / "index.html"
    t, crlf = rd(p)
    for slug, (old, new, alt) in heroes.items():
        rx = re.compile(rf'(<a href="/blog/{re.escape(slug)}\.html" class="blog-card">\s*<div class="thumb">\s*)<picture>.*?</picture>', re.S)
        t = rx.sub(lambda m: m.group(1) + pic(new, alt, "(max-width:980px) 100vw, 33vw", False, "          "), t, count=1)
    wr(p, t, crlf)
    print("blog hero swapped:", len(heroes))
    # trang khu vực / dịch vụ cấp 1
    skip = {"index.html","doi-xe.html","dua-don-san-bay.html","thue-xe-tu-lai.html","bang-gia.html","bang-gia-thue-xe-carnival-di-tinh.html",
            "ve-chung-toi.html","dich-vu.html","lien-he.html","faq.html","chinh-sach-bao-mat.html","dieu-khoan-su-dung.html"}
    n = 0
    for p in sorted(ROOT.glob("*.html")):
        if p.name in skip:
            continue
        t, crlf = rd(p)
        k = zlib.crc32(p.stem.encode())
        t, r = swap_hero(t, p.stem, HERO_AREA, "(max-width:980px) 100vw, 50vw", k)
        if r:
            n += 1
            wr(p, t, crlf)
    print("area hero swapped:", n)


main()
