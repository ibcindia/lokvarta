import json, os, html
from pathlib import Path
base = "https://lokvarta.co.in"
data = json.loads(Path("news.json").read_text(encoding="utf-8"))
template = Path("article.html").read_text(encoding="utf-8")
for n in data.get("news", []):
    if n.get("status") != "published" or not n.get("slug"):
        continue
    slug = n["slug"]
    title = n.get("title_mr") or n.get("title_en") or "LOKVARTA News"
    desc = n.get("excerpt_mr") or n.get("excerpt_en") or title
    image = n.get("cover_image_url") or (base + "/favicon.svg")
    url = f"{base}/news/{slug}/"
    tags = (
        f'<meta property="og:type" content="article">\\n'
        f'<meta property="og:site_name" content="LOKVARTA">\\n'
        f'<meta property="og:title" content="{html.escape(title, quote=True)}">\\n'
        f'<meta property="og:description" content="{html.escape(desc, quote=True)}">\\n'
        f'<meta property="og:image" content="{html.escape(image, quote=True)}">\\n'
        f'<meta property="og:image:secure_url" content="{html.escape(image, quote=True)}">\\n'
        f'<meta property="og:image:alt" content="{html.escape(n.get("cover_image_alt") or title, quote=True)}">\\n'
        f'<meta property="og:url" content="{url}">\\n'
        f'<meta name="twitter:card" content="summary_large_image">\\n'
        f'<meta name="twitter:title" content="{html.escape(title, quote=True)}">\\n'
        f'<meta name="twitter:description" content="{html.escape(desc, quote=True)}">\\n'
        f'<meta name="twitter:image" content="{html.escape(image, quote=True)}">\\n'
        f'<link rel="canonical" href="{url}">'
    )
    page = template.replace('<meta name="description" content="LokVarta - Marathi and English news">', tags)
    out = Path("news") / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
