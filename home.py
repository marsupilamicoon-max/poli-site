"""Generate both landing pages without client-side translation or dependencies."""
from pathlib import Path

ROOT = Path(__file__).parent
LANGUAGES = [
    ("en", "İngilizce", "English", '<rect width="60" height="40" fill="#183b88"/><path d="M0 0 60 40M0 40 60 0" stroke="white" stroke-width="8"/><path d="M0 0 60 40M0 40 60 0" stroke="#d82136" stroke-width="3"/><path d="M30 0v40M0 20h60" stroke="white" stroke-width="13"/><path d="M30 0v40M0 20h60" stroke="#d82136" stroke-width="8"/>'),
    ("es", "İspanyolca", "Spanish", '<path fill="#c81f30" d="M0 0h60v40H0z"/><path fill="#ffcb26" d="M0 10h60v20H0z"/><path fill="#bc2228" stroke="#d89020" stroke-width="2" d="M12 17h8v7q-4 5-8 0z"/><path stroke="#a41c29" stroke-width="2" d="M13 14h6"/>'),
    ("de", "Almanca", "German", '<path d="M0 0h60v40H0z"/><path fill="#e22026" d="M0 13h60v14H0z"/><path fill="#ffcf15" d="M0 27h60v13H0z"/>'),
    ("ru", "Rusça", "Russian", '<path fill="white" d="M0 0h60v40H0z"/><path fill="#1746a2" d="M0 13h60v14H0z"/><path fill="#e52c37" d="M0 27h60v13H0z"/>'),
    ("tr", "Türkçe", "Turkish", '<path fill="#e90021" d="M0 0h60v40H0z"/><circle cx="22" cy="20" r="11" fill="white"/><circle cx="25" cy="20" r="9" fill="#e90021"/><path fill="white" d="m31 20 11-4-7 10V14l7 10z"/>'),
]
ICONS = {
    "globe": '<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.3" ry="9.5"/><path d="M3 12h18"/>',
    "moon": '<path d="M21 13A9.2 9.2 0 1 1 11 3a7.2 7.2 0 0 0 10 10Z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "close": '<path d="m6 6 12 12M6 18 18 6"/>',
    "cards": '<rect x="8" y="5" width="13" height="16" rx="2.5" transform="rotate(10 14.5 13)"/><path d="M5 18 2 5q-.4-2 2-2.4L12 1"/>',
    "phone": '<rect x="5.5" y="2" width="13" height="20" rx="3"/><path d="M11 18.5h2"/>',
    "offline": '<path d="M2 2l20 20M2 8q1.5-1.5 3.3-2M9 4.6Q16 3 22 8M5 12q2-2 5-2.4m4 0q3 .4 5 2.4M8.5 16q3.5-3 7 0M12 20h.01"/>',
    "shield": '<path d="M12 2 4 5v6q0 7 8 11 8-4 8-11V5z"/><path d="m8 11 3 3 5-5"/>',
}


def icon(name):
    return f'<svg class="i {name}" aria-hidden="true" viewBox="0 0 24 24">{ICONS[name]}</svg>'


def header(tr, legal=False, alt=None):
    home = "index.html" if tr else "en.html"
    prefix = home if legal else ""
    other = alt or ("en.html" if tr else "index.html")
    links = (("ozellikler", "Özellikler"), ("diller", "Diller"), ("sss", "Sık sorulanlar"), ("destek", "Destek")) if tr else (
        ("features", "Features"), ("languages", "Languages"), ("faq", "FAQ"), ("support", "Support"))
    nav = "".join(f'<a href="{prefix}#{key}">{label}</a>' for key, label in links)
    return f"""
<header class="top wrap">
  <a class="logo" href="{home}"><img src="poli.webp" width="50" height="50" alt="">Poli</a>
  <nav id="nav" aria-label="{'Ana menü' if tr else 'Main menu'}">{nav}</nav>
  <div class="controls">
    <a class="language" lang="{'en' if tr else 'tr'}" hreflang="{'en' if tr else 'tr'}" href="{other}">{icon('globe')}{'English' if tr else 'Türkçe'}</a>
    <button class="theme" aria-label="{'Koyu tema' if tr else 'Dark mode'}">{icon('moon')}{icon('sun')}</button>
    <button class="hamburger" aria-label="{'Menü' if tr else 'Menu'}" aria-expanded="false" aria-controls="nav">{icon('menu')}{icon('close')}</button>
  </div>
</header>"""


def footer(tr):
    return f"""
<footer class="wrap">
  <b>© Poli</b>
  <a href="{'gizlilik' if tr else 'privacy'}.html">{'Gizlilik Politikası' if tr else 'Privacy Policy'}</a>
  <a href="{'kosullar' if tr else 'terms'}.html">{'Kullanım Koşulları' if tr else 'Terms of Use'}</a>
  <a href="https://www.instagram.com/poliapp.tr/">Instagram @poliapp.tr</a>
</footer>"""


def landing(tr):
    def t(turkish, english):
        return turkish if tr else english

    flags = "".join(
        f'<button data-lang="{key}"><svg class="flag" aria-hidden="true" viewBox="0 0 60 40">{flag}</svg>{t(turkish, english)}</button>'
        for key, turkish, english, flag in LANGUAGES)
    questions = [
        (t("Poli’yi internetsiz kullanabilir miyim?", "Can I use Poli offline?"),
         t("Evet. Kartlar, hikâyeler ve ses kayıtları uygulamayla birlikte gelir. Telefonunun sesli okuma özelliği, seçtiğin sese göre internet isteyebilir.",
           "Yes. Cards, stories and recordings come with the app. Depending on the voice you choose, your phone’s text-to-speech service may need an internet connection.")),
        (t("Hangi seviyeden başlayabilirim?", "What level can I start at?"),
         t("Kelime kitapları A1’den C2’ye uzanır. Yeni bir dile başlıyorsan A1’i seçebilir, bildiğin bir dilde doğrudan kendi seviyene geçebilirsin.",
           "Word books range from A1 to C2. Start with A1 for a new language or go straight to the level that suits you.")),
        (t("Üyelik veya ücret gerekiyor mu?", "Do I need an account or a subscription?"),
         t("Poli’nin bu sürümü ücretsizdir. Hesap açmadan çalışabilirsin. Uygulamada reklam ve uygulama içi satın alma yoktur.",
           "This version of Poli is free. You can study without an account, ads or in-app purchases.")),
        (t("Telefon değiştirirken ilerlememi nasıl taşırım?", "How do I transfer my progress to a new phone?"),
         t("İlerlemen cihazında saklanır. Telefon değiştirmeden önce ayarlardan bir JSON yedeği dışa aktar. Yeni cihazında yedeği seç ve geri yüklenecek kayıtları kontrol et. Dosya şifrelenmez, güvenli bir yerde sakla.",
           "Progress stays on your device. Export a JSON backup in Settings before switching phones. On the new device, select the file and review the records to restore. Keep the file secure because it is unencrypted.")),
    ]
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in questions)
    intro = t("Kelime kartları, sesli hikâyeler ve aralıklı tekrarlarla 5 dilde kendi hızında öğren.",
              "Learn five languages at your own pace with flashcards, audio stories and spaced repetition.")
    return f"""<!doctype html>
<html lang="{t('tr','en')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t('Poli – Dünyayı kelimelerle keşfet', 'Poli – Explore the world through words')}</title>
<meta name="description" content="{intro}">
<link rel="icon" href="poli.webp">
<link rel="alternate" hreflang="tr" href="index.html">
<link rel="alternate" hreflang="en" href="en.html">
<link rel="stylesheet" href="poli.css">
<script src="poli.js" defer></script>
</head>
<body>
<div class="sky">
{header(tr)}
<main>
  <section class="hero wrap">
    <div class="copy">
      <h1>{t('Dünyayı<br><em>kelimelerle</em><br>keşfet.', 'Explore the<br>world through<br><em>words.</em>')}</h1>
      <p>{intro}</p>
      <div class="actions">
        <button class="primary" id="try">{icon('cards')}{t('Hemen dene','Try a flashcard')}</button>
        <a class="secondary" href="#{t('ozellikler','features')}">{icon('phone')}{t('Uygulamayı keşfet','Explore the app')}</a>
      </div>
      <div class="benefits">{icon('offline')}{t('Çevrimdışı çalışır','Works offline')}<span></span>{icon('shield')}{t('Hesap gerektirmez','No account needed')}</div>
    </div>
    <div class="scene" aria-hidden="true">
      <div class="halo"></div>
      <svg class="trail" viewBox="0 0 600 530" fill="none">
        <path d="M-8 371C-50 281 107 283 70 343C37 390 -27 270 203 221S571 175 535 113Q514 85 481 107Q442 141 490 143Q547 148 562 70" stroke="currentColor" stroke-width="2.6" stroke-dasharray="7 10" stroke-linecap="round"/>
        <g transform="translate(508 22) rotate(-11 40 35)"><path fill="#ffb933" d="M0 15 87 0 52 67 33 40Z"/><path fill="#ed8532" d="M33 40 87 0 42 48 31 60Z"/><path fill="#cc5e25" d="m31 60 11-12 5 6Z"/><path fill="#ffd064" d="M0 15 87 0 33 40Z"/></g>
      </svg>
      <img class="bird" src="journey.webp" width="1254" height="1254" alt="" fetchpriority="high">
      <span class="hello" lang="en">Hello!</span><span class="hola" lang="es">¡Hola!</span>
    </div>
  </section>
  <section class="languages" id="{t('diller','languages')}" aria-label="{t('Kart denemek için dil seç','Choose a language to try a card')}">
    <div class="wrap">{flags}</div>
  </section>
  <section class="features wrap" id="{t('ozellikler','features')}">
    <div class="feature-copy">
      <h2>{t('Poli ile nasıl öğrenirsin?', 'How do you learn with Poli?')}</h2>
      <p>{t('Android ve iOS’ta kelimeleri kartlarla çalış, hikâyelerde tekrar duy.','Study words on Android and iOS, then hear them again in stories.')}</p>
      <button data-screen="radio" aria-pressed="true">{t('Poli Radyo','Poli Radio')}</button>
      <button data-screen="reading" aria-pressed="false">{t('Çevirili okuma','Read along')}</button>
      <p id="radio">{t('Seviyene uygun bir hikâye veya podcast seç. Ara verdiğinde kaldığın yerden dinlemeye devam et.','Choose a story or podcast for your level. When you take a break, pick up where you left off.')}</p>
      <p id="reading" hidden>{t('Bir cümleyi çevirisiyle karşılaştır. Anlamını merak ettiğin kelimeye dokun ve metne geri dön.','Compare a sentence with its translation. Tap a word to check its meaning, then get back to the story.')}</p>
    </div>
    <div class="phone-frame">
      <img data-image="radio" loading="lazy" src="radio.webp" width="706" height="1410" alt="{t('Poli Radyo hikâye listesi', 'Poli Radio story list in Turkish')}">
      <img data-image="reading" hidden loading="lazy" src="reading.webp" width="706" height="1410" alt="{t('İngilizce hikâye ve Türkçe çeviri', 'An English story with Turkish translations')}">
    </div>
  </section>
  <section class="qa wrap" id="{t('sss','faq')}">
    <h2>{t('Sık sorulanlar','Frequently asked questions')}</h2>
    <div>{faq}</div>
  </section>
  <section class="contact" id="{t('destek','support')}">
    <h2>{t('Poli destek','Poli support')}</h2>
    <p>{t('Ayarlar bölümünden “Yardım ve geri bildirim” ekranını açıp “E-postayla gönder” seçeneğini kullanabilir veya bize doğrudan yazabilirsin.', 'In Settings, open Help and feedback and choose “Send by e-mail”, or contact us directly.')}</p>
    <a href="mailto:poliapptr@gmail.com">poliapptr@gmail.com</a>
    <p>{t('Parola, kimlik belgesi veya hassas bilgi gönderme.', 'Please leave out passwords, identity documents and sensitive details.')}</p>
    <small>{t('Geliştiriciler', 'Developers')} · Harun Erkan Altınyüzük, Kerim Toklu, Furkan Toklu</small>
  </section>
</main>
</div>
{footer(tr)}
<dialog aria-labelledby="practice">
  <div class="dialog-top"><h2 id="practice">{t('Kelime kartları','Flashcards')}</h2>
    <form method="dialog"><button aria-label="{t('Kapat','Close')}">{icon('close')}</button></form>
  </div>
  <select id="deck" aria-label="{t('Öğrenme dili','Study language')}"></select>
  <section aria-live="polite">
    <p id="progress"></p><strong id="word"></strong><p id="example"></p>
    <div id="answer" hidden><b></b><p></p></div>
  </section>
  <button class="primary" id="flip">{t('Anlamı göster','Show meaning')}</button>
</dialog>
</body>
</html>
"""


def build_home():
    for name in ("index.html", "en.html"):
        (ROOT / name).write_text(landing(name == "index.html"), encoding="utf-8")


if __name__ == "__main__":
    build_home()
