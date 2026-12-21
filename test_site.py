"""Regression checks for the generated GitHub Pages site. Standard library only."""
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

import build
import home

ROOT = Path(__file__).parent


class Document(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.ids = []
        self.links = []
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                self.ids.append(value)
            if key in ("href", "src"):
                self.links.append(value)


class SiteTests(unittest.TestCase):
    def test_home_pages(self):
        for name, tr in [("index.html", True), ("en.html", False)]:
            actual = (ROOT / name).read_text(encoding="utf-8")
            self.assertEqual(actual, home.landing(tr))
            self.assertEqual(actual.count("data-lang="), 5)
            self.assertIn('id="destek"' if tr else 'id="support"', actual)

    def test_documents_are_current(self):
        for src, dst, lang, alt, date in build.PAGES:
            md = (ROOT / "src" / src).read_text(encoding="utf-8")
            title, body = build.convert(md, lang, date)
            actual = (ROOT / dst).read_text(encoding="utf-8")
            self.assertEqual(actual, build.page(title, body, lang, alt))
            self.assertIn(date, actual)
            if src.startswith("privacy"):
                self.assertIn("Adana, Türkiye", body)
                self.assertIn("özel destelerini" if lang == "tr" else "personal decks", body)
                self.assertEqual(body.count("<h2>"), 8)
            else:
                self.assertEqual(body.count("<li>"), 9)

    def test_links_anchors_and_assets(self):
        names = ["index.html", "en.html"] + [p[1] for p in build.PAGES]
        pages = {name: Document((ROOT / name).read_text(encoding="utf-8")) for name in names}
        for name, page in pages.items():
            self.assertEqual(len(page.ids), len(set(page.ids)))
            for url in page.links:
                target = urlsplit(url)
                if target.scheme:
                    self.assertIn(target.scheme, ("mailto", "https"))
                    continue
                dest = target.path or name
                self.assertTrue((ROOT / dest).is_file(), (name, url))
                if target.fragment:
                    self.assertIn(target.fragment, pages[dest].ids)
        for font in re.findall(r"url\(([^)]+)\)", (ROOT / "poli.css").read_text()):
            self.assertTrue((ROOT / font).is_file(), font)

    def test_unresolved_fields_fail_build(self):
        with self.assertRaises(ValueError):
            build.convert("# Privacy\n[UNRESOLVED]", "en", "date")
