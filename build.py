#!/usr/bin/env python3
"""Build both home pages and render privacy and terms from src/*.md."""
import html
import re
from pathlib import Path

from home import build_home, footer, header

ROOT = Path(__file__).parent
BASE = "https://marsupilamicoon-max.github.io/poli-site/"
PAGES = [
    ("privacy-tr.md", "gizlilik.html", "tr", "privacy.html", "21 Aralık 2026"),
    ("privacy-en.md", "privacy.html", "en", "gizlilik.html", "21 December 2026"),
    ("terms-tr.md", "kosullar.html", "tr", "terms.html", "19 Aralık 2026"),
    ("terms-en.md", "terms.html", "en", "kosullar.html", "19 December 2026"),
]


def inline(text, lang):
    def link(match):
        url, suffix = match.groups()
        href, label = url, url
        if url == BASE:
            href, label = ("index.html#destek", "Poli destek") if lang == "tr" else ("en.html#support", "Poli support")
        elif url == BASE + "gizlilik.html":
            href, label = "gizlilik.html", "Gizlilik Politikası"
        elif url == BASE + "privacy.html":
            href, label = "privacy.html", "Privacy Policy"
        return f'<a href="{href}">{label}</a>{suffix}'

    text = html.escape(text)
    text = re.sub(r"(https://[^\s<)]+?)([.,;]?)(?=\s|$|<)", link, text)
    return re.sub(r"\b([\w.+-]+@[\w-]+\.[\w.]+\w)", r'<a href="mailto:\1">\1</a>', text)


def convert(md, lang, date):
    md = re.sub(r"<!--.*?-->\n?", "", md, flags=re.S)
    md = md.replace("[YURURLUK_TARIHI]", date).replace("[EFFECTIVE_DATE]", date)
    md = md.replace("Yürürlük tarihi:", "Son güncelleme:").replace("Yürürlük:", "Son güncelleme:")
    md = md.replace("Effective date:", "Last updated:")
    if re.search(r"\[[^\]]+\]", md):
        raise ValueError("Unresolved field in " + lang)
    title, out, para, items = "", [], [], []

    def flush():
        nonlocal para, items
        if para:
            out.append("<p>" + "<br>".join(inline(l.rstrip(), lang) for l in para) + "</p>")
        if items:
            out.append("<ol>" + "".join(f"<li>{inline(i, lang)}</li>" for i in items) + "</ol>")
        para, items = [], []

    for line in md.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            flush()
            out.append(f"<h2>{inline(line[3:].strip(), lang)}</h2>")
        elif re.match(r"\d+\. ", line):
            if para:
                flush()
            items.append(re.sub(r"^\d+\. ", "", line))
        elif not line.strip():
            flush()
        else:
            if items:
                flush()
            para.append(line)
    flush()
    return title, "\n".join(out)


def page(title, body, lang, alt):
    tr = lang == "tr"
    other = "en" if tr else "tr"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="icon" href="poli.webp">
<link rel="alternate" hreflang="{other}" href="{alt}">
<link rel="stylesheet" href="poli.css">
<link rel="stylesheet" href="style.css">
<script src="poli.js" defer></script>
</head>
<body>
{header(tr, legal=True, alt=alt)}
<main class="document wrap">
<h1>{html.escape(title)}</h1>
{body}
</main>
{footer(tr)}
</body>
</html>
"""


def main():
    build_home()
    for src, dst, lang, alt, date in PAGES:
        md = (ROOT / "src" / src).read_text(encoding="utf-8")
        title, body = convert(md, lang, date)
        (ROOT / dst).write_text(page(title, body, lang, alt), encoding="utf-8")


if __name__ == "__main__":
    main()
