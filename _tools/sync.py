"""Keep every page's shared parts in step.

Run after editing any page or anything in _partials/:
    python _tools/sync.py

It fills the blocks between these markers in each root *.html page:
    <!--@meta--> ... <!--/@meta-->      canonical link, social preview tags, icons, CSS, business schema
    <!--@header--> ... <!--/@header-->  from _partials/header.html (marks the current page in the menu)
    <!--@footer--> ... <!--/@footer-->  from _partials/footer.html
and rewrites sitemap.xml.

When you buy a domain, change BASE below, run this script, and update robots.txt.
"""
import datetime
import json
import pathlib
import re

BASE = "https://akashkotha.github.io/vision.github.io/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
PARTIALS = ROOT / "_partials"

BUSINESS = {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "@id": BASE + "#business",
    "name": "Vision Industries",
    "description": "ISO 9001:2015 certified manufacturer of KP Plus advanced base coat, KP Cem white wash powder and calcined dolomite.",
    "url": BASE,
    "logo": BASE + "assets/img/icon-512.png",
    "image": BASE + "assets/img/og-image.jpg",
    "telephone": "+91-9117555888",
    "foundingDate": "2015",
    "founder": {"@type": "Person", "name": "Pandu Ranga Rao Kotha", "jobTitle": "Proprietor"},
    "taxID": "27AGVPK2932Q1ZI",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Gaon No. 255, Gat No. 17, Mouza Bhalar",
        "addressLocality": "Wani",
        "addressRegion": "Maharashtra",
        "addressCountry": "IN",
    },
    "areaServed": "India",
    "brand": [{"@type": "Brand", "name": "KP Plus"}, {"@type": "Brand", "name": "KP Cem"}],
    "contactPoint": {
        "@type": "ContactPoint",
        "telephone": "+91-9117555888",
        "contactType": "sales",
        "areaServed": "IN"
    },
}


def block(html, name, content):
    pattern = re.compile(rf"(<!--@{name}-->).*?(<!--/@{name}-->)", re.S)
    if not pattern.search(html):
        return html
    return pattern.sub(lambda m: f"{m.group(1)}\n{content}\n{m.group(2)}", html)


def page_url(name):
    return BASE if name == "index.html" else BASE + name


def meta_for(name, html):
    title = re.search(r"<title>(.*?)</title>", html, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="(.*?)"', html, re.S).group(1).strip()
    image = BASE + "assets/img/og-image.jpg"
    robots = '<meta name="robots" content="noindex">' if name == "404.html" else '<link rel="canonical" href="%s">' % page_url(name)
    return "\n".join([
        robots,
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Vision Industries">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:url" content="{page_url(name)}">',
        f'<meta property="og:image" content="{image}">',
        '<meta property="og:locale" content="en_IN">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#1d5fae">',
        '<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">',
        '<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">',
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap">',
        '<link rel="stylesheet" href="style.css">',
        '<script type="application/ld+json">' + json.dumps(BUSINESS, ensure_ascii=False) + "</script>",
    ])


def main():
    header = (PARTIALS / "header.html").read_text(encoding="utf-8").strip()
    footer = (PARTIALS / "footer.html").read_text(encoding="utf-8").strip()
    pages = sorted(p for p in ROOT.glob("*.html"))
    for p in pages:
        html = p.read_text(encoding="utf-8")
        h = header.replace(f'<a href="{p.name}">', f'<a href="{p.name}" aria-current="page">')
        html = block(html, "meta", meta_for(p.name, html))
        html = block(html, "header", h)
        html = block(html, "footer", footer)
        p.write_text(html, encoding="utf-8", newline="\n")
        print("synced", p.name)

    today = datetime.date.today().isoformat()
    urls = "".join(
        f"  <url><loc>{page_url(p.name)}</loc><lastmod>{today}</lastmod></url>\n"
        for p in pages if p.name != "404.html"
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n",
        encoding="utf-8", newline="\n")
    print("wrote sitemap.xml")


if __name__ == "__main__":
    main()
