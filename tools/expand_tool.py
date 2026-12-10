"""Mở rộng bài blog đã đăng mà không sinh lại (giữ nguyên link nội bộ đã gắn tay).

Cách dùng:  python -X utf8 tools/expand_tool.py tools/data/<file>.py
File dữ liệu: DATE = "YYYY-MM-DD"; EXPAND = [dict(slug, seo_title, desc, summary=[...], body="<h2>..",
faqs=[(q,a)], replace=[(cũ, mới)])]. Chạy lại nhiều lần không bị nhân đôi.
"""
import html as H
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cta  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://www.thuexekiacarnival.vn"


def cut(t, name):
    return re.sub(rf"<!-- {name}:start -->.*?<!-- {name}:end -->\n", "", t, flags=re.S)


def words(t):
    a = t[t.index("<article"):t.index("</article>")]
    a = re.sub(r"<!-- cta:(\w+):start -->.*?<!-- cta:\1:end -->", " ", a, flags=re.S)
    a = re.sub(r"<!-- internal-links:start -->.*", " ", a, flags=re.S)
    a = re.sub(r'<div class="post-gallery">.*?</div>', " ", a, flags=re.S)
    return len(H.unescape(re.sub(r"<[^>]+>", " ", a)).split())


def expand(p, date):
    path = ROOT / "blog" / f"{p['slug']}.html"
    raw = path.read_bytes()
    nl = "\r\n" if b"\r\n" in raw else "\n"
    t = raw.decode("utf-8").replace("\r\n", "\n")
    t = cta._strip(cta._strip(t, "giua_bai"), "cuoi_bai")
    for name in ("quick-answer", "expand", "expand-faq"):
        t = cut(t, name)

    for old, new in p.get("replace", []):
        if old in t:
            t = t.replace(old, new)
        else:
            assert new in t, (p["slug"], "không tìm thấy đoạn cần thay", old[:60])

    # Tóm tắt nhanh ngay dưới ảnh đầu bài: khách thấy giá/câu trả lời mà không phải cuộn
    lis = "".join(f"\n    <li>{x}</li>" for x in p["summary"])
    quick = (f'<!-- quick-answer:start -->\n<div class="quick-answer">\n  <p class="quick-answer__t">Tóm tắt nhanh</p>\n'
             f"  <ul>{lis}\n  </ul>\n</div>\n<!-- quick-answer:end -->\n")
    i = t.index("</picture>", t.index('<div class="thumb"'))
    i = t.index("</div>\n", i) + len("</div>\n")
    t = t[:i] + quick + t[i:]

    faq_h = "<h2>Câu hỏi thường gặp</h2>"
    body = "<!-- expand:start -->\n" + p["body"].strip() + "\n<!-- expand:end -->\n"
    extra = "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in p["faqs"])
    has_faq = faq_h in t
    if has_faq:
        i = t.index(faq_h)
        t = t[:i] + body + t[i:]
        body = ""
    else:
        # Bài cũ chưa có mục FAQ: tạo mới (tiêu đề nằm trong khối expand-faq để chạy lại không nhân đôi)
        extra = faq_h + "\n" + extra
    i = t.index("<!-- internal-links:start -->")
    i = t.rfind("\n", 0, i) + 1
    t = t[:i] + body + "<!-- expand-faq:start -->\n" + extra + "<!-- expand-faq:end -->\n" + t[i:]

    if '"FAQPage"' not in t:
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": []}
        t = t.replace("</head>", f'<script type="application/ld+json">\n{json.dumps(ld)}\n</script>\n</head>', 1)

    def fix_ld(m):
        d = json.loads(m.group(1))
        if d.get("@type") == "FAQPage":
            have = {q["name"] for q in d["mainEntity"]}
            d["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                                for q, a in p["faqs"] if q not in have]
        elif d.get("@type") == "BlogPosting":
            d["dateModified"] = date
            d["description"] = p["desc"]
        else:
            return m.group(0)
        return f'<script type="application/ld+json">\n{json.dumps(d, ensure_ascii=False, indent=2)}\n</script>'
    t = re.sub(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', fix_ld, t, flags=re.S)

    assert len(p["seo_title"]) <= 60, (p["slug"], "title", len(p["seo_title"]))
    assert len(p["desc"]) <= 155, (p["slug"], "desc", len(p["desc"]))
    t = re.sub(r"<title>.*?</title>", lambda m: f"<title>{p['seo_title']}</title>", t, flags=re.S)
    t = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + p["desc"], t)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + p["desc"], t)

    n = words(t)
    y, mo, d = date.split("-")
    t = re.sub(r'(<div class="post-meta">[^·<]*· )[^·<]*· \d+ phút đọc',
               lambda m: f"{m.group(1)}Cập nhật {d}/{mo}/{y} · {max(1, round(n / 200))} phút đọc", t, count=1)
    t = cta.apply_blog(t, p["slug"])
    path.write_text(t, encoding="utf-8", newline=nl)

    sm = ROOT / "sitemap.xml"
    s = sm.read_bytes().decode("utf-8")
    loc = f"{BASE}/blog/{p['slug']}.html"
    s = re.sub(r"(<loc>" + re.escape(loc) + r"</loc>\s*<lastmod>)[^<]*", lambda m: m.group(1) + date, s)
    sm.write_bytes(s.encode("utf-8"))
    print(f"{p['slug']}: {n} từ")


if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("data", sys.argv[1])
    data = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(data)
    for p in data.EXPAND:
        expand(p, data.DATE)
