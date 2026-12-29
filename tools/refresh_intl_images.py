"""Ảnh xe trắng + alt mô tả cho bài en/ko/zh (hero đổi theo chủ đề, thêm 2 ảnh giữa bài). Chạy lại an toàn."""
import re, sys, zlib, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import add_gallery as G  # noqa  (cũng chạy put() nhưng các trang đã có marker nên bỏ qua)
ROOT = G.ROOT
S, N = G.S, G.N
HERO = {
 "airport-pickup": S+"cop-sau-mo-01", "luggage-space": S+"cop-sau-mo-01", "cu-chi-tunnels": S+"nghieng-01", "saigon-city-tour": S+"goc-34-01",
 "dalat-3d2n": S+"truoc-01", "vung-tau": S+"showroom-01", "binh-duong-business": N+"ghe-hang2-01", "business-transport": N+"ghe-hang2-01",
 "my-tho-mekong": S+"truoc-02", "mui-ne": S+"cua-truot-mo-01", "can-tho": S+"sau-01", "tay-ninh": S+"goc-34-01", "nha-trang": N+"cabin-02",
 "car-with-driver-prices": S+"goc-34-01",
 "how-to-book-whatsapp": S+"goc-34-01", "family-trip-kids-seniors": N+"ghe-hang2-01", "day-trips-from-saigon": S+"nghieng-01",
 "private-car-vs-grab-saigon": S+"truoc-02", "tet-2027-booking": S+"truoc-01", "golf-transfer-saigon": S+"cop-sau-mo-01",
}
DIM = {"goc-34-01": (960,1280), "truoc-01": (960,1280), "showroom-01": (960,1280), "sau-01": (960,1280), "truoc-02": (961,1280), "cop-sau-mo-01": (961,1280),
       "cua-truot-mo-01": (1280,961), "nghieng-01": (1280,961), "taplo-ghe-truoc-01": (1280,960), "ghe-hang2-01": (1280,960), "cabin-01": (960,1280),
       "ghe-hang2-02": (960,1280), "cabin-02": (1280,961), "ghe-hang2-03": (1280,961)}
EXTS = [S+"nghieng-01", S+"cua-truot-mo-01", S+"goc-34-01", S+"truoc-01", S+"truoc-02"]
INTS = [N+"ghe-hang2-01", N+"cabin-02", N+"ghe-hang2-02", N+"cabin-01", N+"ghe-hang2-03", N+"taplo-ghe-truoc-01"]


def dim(n):
    return DIM[n.replace(S, "").replace(N, "")]


def esc(s): return html.escape(s, quote=True)


def short(title):
    return re.split(r"[:：]|\s[–—|-]\s", title)[0].strip()


def pic(n, alt, sizes, eager):
    w, h = dim(n)
    ld = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source type="image/webp" srcset="/images/xe/{n}-480.webp 480w, /images/xe/{n}-800.webp 800w" sizes="{sizes}">'
            f'<img src="/images/xe/{n}.jpg" alt="{esc(alt)}" width="{w}" height="{h}" {ld} decoding="async"></picture>')


def run():
    cnt = 0
    for lang in ("en", "ko", "zh"):
        for p in sorted((ROOT / lang).glob("*.html")):
            if p.name == "index.html":
                continue
            slug = p.stem
            t, c = G.rd(p)
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
            if not h1 or slug not in HERO:
                continue
            title = re.sub(r"<[^>]+>", "", h1.group(1)).strip()
            tt = short(title)
            hero = HERO[slug]
            m = re.search(r'(<div class="thumb"[^>]*>\s*)<picture>.*?</picture>', t, re.S)
            if not m:
                continue
            old = re.search(r'/images/xe/([a-z0-9-]+)\.jpg', m.group(0)).group(1)
            cap = G.CAPS[lang][hero]
            t = t[:m.start()] + m.group(1) + pic(hero, f"{cap} – {tt}", "(max-width:640px) 100vw, 760px", True) + t[m.end():]
            t = re.sub(rf'(og:image" content="{re.escape(G.ROOT and "https://www.thuexekiacarnival.vn")}/images/xe/){old}(\.jpg)', rf"\g<1>{hero}\g<2>", t)
            t = re.sub(rf'("image": "https://www.thuexekiacarnival.vn/images/xe/){old}(\.jpg")', rf"\g<1>{hero}\g<2>", t)
            # ảnh giữa bài
            t = re.sub(r'<div class="post-gallery">.*?</div>\n', "", t, flags=re.S)
            k = zlib.crc32(slug.encode())
            ex = [e for e in EXTS if e != hero]; it = [i for i in INTS if i != hero]
            a, b = ex[k % len(ex)], it[(k // 5) % len(it)]
            gal = ('<div class="post-gallery">\n'
                   f'  <figure>{pic(a, G.CAPS[lang][a] + " – " + tt, "(max-width:640px) 100vw, 470px", False)}<figcaption>{G.CAPS[lang][a]}</figcaption></figure>\n'
                   f'  <figure>{pic(b, G.CAPS[lang][b] + " – " + tt, "(max-width:640px) 100vw, 340px", False)}<figcaption>{G.CAPS[lang][b]}</figcaption></figure>\n'
                   '</div>\n')
            i = t.index('<div class="inline-cta">')
            t = t[:i] + gal + t[i:]
            G.wr(p, t, c); cnt += 1
    print("intl pages updated:", cnt)


run()
