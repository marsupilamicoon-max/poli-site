#!/usr/bin/env python3
"""Builds the static Poli pages from src/*.md. Run: python3 build.py"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
UPDATED = {"tr": "19 Aralık 2026", "en": "19 December 2026"}
PENDING = {
    "tr": "Bu bölüm hukuki inceleme sonrası tamamlanacaktır.",
    "en": "This section will be completed after legal review.",
}
# Künye / imprint shown in every footer.
PUBLISHER = {
    "tr": "Yayıncı: Harun Erkan Altınyüzük · Yüreğir / Adana, Türkiye",
    "en": "Publisher: Harun Erkan Altınyüzük · Yüreğir, Adana, Türkiye",
}

PAGES = [
    ("privacy-tr.md", "gizlilik.html", "tr", "privacy.html", "English"),
    ("privacy-en.md", "privacy.html", "en", "gizlilik.html", "Türkçe"),
    ("terms-tr.md", "kosullar.html", "tr", "terms.html", "English"),
    ("terms-en.md", "terms.html", "en", "kosullar.html", "Türkçe"),
]
NAV = {
    "tr": [("index.html", "Destek"), ("gizlilik.html", "Gizlilik"), ("kosullar.html", "Koşullar")],
    "en": [("index.html", "Support"), ("privacy.html", "Privacy"), ("terms.html", "Terms")],
}


def inline(text, lang):
    text = html.escape(text, quote=False)
    text = re.sub(r"(https://[^\s<)]+?)([.,;]?)(?=\s|$|<)",
                  lambda m: f'<a href="{m[1]}">{m[1]}</a>{m[2]}', text)
    text = re.sub(r"\b([\w.+-]+@[\w-]+\.[\w.]+\w)",
                  r'<a href="mailto:\1">\1</a>', text)
    text = re.sub(r"\[[^\]]+\]", f'<span class="pending">{PENDING[lang]}</span>', text)
    return text


def convert(md, lang):
    md = re.sub(r"<!--.*?-->\n?", "", md, flags=re.S)
    md = md.replace("[YURURLUK_TARIHI]", UPDATED[lang]).replace("[EFFECTIVE_DATE]", UPDATED[lang])
    md = md.replace("Yürürlük tarihi:", "Son güncelleme:").replace("Yürürlük:", "Son güncelleme:")
    md = md.replace("Effective date:", "Last updated:")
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


def page(title, body, lang, active, alt_href, alt_label):
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{l}</a>'
        for h, l in NAV[lang])
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="icon" href="poli.webp">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
  <a class="brand" href="index.html"><img src="poli.webp" alt="" width="40" height="40">Poli</a>
  <nav>{nav}<a class="lang" href="{alt_href}" hreflang="{'en' if lang == 'tr' else 'tr'}">{alt_label}</a></nav>
</header>
<main>
<h1>{html.escape(title)}</h1>
{body}
</main>
<footer>Poli · {PUBLISHER[lang]} · <a href="mailto:poliapptr@gmail.com">poliapptr@gmail.com</a> · <a href="https://www.instagram.com/poliapp.tr/">Instagram @poliapp.tr</a></footer>
</body>
</html>
"""


def main():
    for src, dst, lang, alt, alt_label in PAGES:
        title, body = convert((ROOT / "src" / src).read_text(encoding="utf-8"), lang)
        (ROOT / dst).write_text(page(title, body, lang, dst, alt, alt_label), encoding="utf-8")
        print("wrote", dst)


if __name__ == "__main__":
    main()
