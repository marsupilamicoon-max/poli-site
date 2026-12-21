'use strict';
const $ = selector => document.querySelector(selector);
const root = document.documentElement;
const tr = root.lang === 'tr';

function applyTheme(dark) {
  root.classList.toggle('dark', dark);
  $('.theme').setAttribute('aria-pressed', String(dark));
}
let saved;
try { saved = localStorage.getItem('poli-theme'); } catch {}
applyTheme(saved ? saved === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches);
$('.theme').onclick = () => {
  const dark = !root.classList.contains('dark');
  applyTheme(dark);
  try { localStorage.setItem('poli-theme', dark ? 'dark' : 'light'); } catch {}
};

function toggleNav(open) {
  $('#nav').classList.toggle('open', open);
  $('.hamburger').setAttribute('aria-expanded', String(open));
}
$('.hamburger').onclick = () => toggleNav(!$('#nav').classList.contains('open'));
document.addEventListener('click', e => {
  if (!e.target.closest('.hamburger')) toggleNav(false);
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && $('#nav').classList.contains('open')) {
    toggleNav(false);
    $('.hamburger').focus();
  }
});

function initPractice() {
  const phrases = {
    en: [['journey', 'The journey begins here.'], ['bridge', 'We cross the bridge.'], ['garden', 'The garden is quiet.'], ['bird', 'A bird is singing.'], ['book', 'I read a book every night.']],
    es: [['el viaje', 'El viaje empieza aquí.'], ['el puente', 'Cruzamos el puente.'], ['el jardín', 'El jardín está en silencio.'], ['el pájaro', 'Un pájaro canta.'], ['el libro', 'Leo un libro cada noche.']],
    de: [['die Reise', 'Die Reise beginnt hier.'], ['die Brücke', 'Wir überqueren die Brücke.'], ['der Garten', 'Der Garten ist ruhig.'], ['der Vogel', 'Ein Vogel singt.'], ['das Buch', 'Ich lese jeden Abend ein Buch.']],
    ru: [['путешествие', 'Путешествие начинается здесь.'], ['мост', 'Мы переходим мост.'], ['сад', 'В саду тихо.'], ['птица', 'Птица поёт.'], ['книга', 'Каждый вечер я читаю книгу.']],
    tr: [['yolculuk', 'Yolculuk burada başlıyor.'], ['köprü', 'Köprüden geçiyoruz.'], ['bahçe', 'Bahçe sessiz.'], ['kuş', 'Bir kuş ötüyor.'], ['kitap', 'Her akşam bir kitap okuyorum.']],
  };
  const deck = $('#deck');
  const dialog = $('dialog');
  const answer = $('#answer');
  const flip = $('#flip');
  let i = 0;
  function showCard(index) {
    i = index;
    const code = deck.value;
    const native = code === root.lang ? (tr ? 'en' : 'tr') : root.lang;
    const [word, phrase] = phrases[code][i];
    const [meaning, example] = phrases[native][i];
    $('#word').lang = $('#example').lang = code;
    $('#word').textContent = word;
    $('#example').textContent = phrase;
    $('#progress').textContent = (i + 1) + ' / ' + phrases[code].length;
    answer.lang = native;
    answer.querySelector('b').textContent = meaning;
    answer.querySelector('p').textContent = example;
    answer.hidden = true;
    flip.textContent = tr ? 'Anlamı göster' : 'Show meaning';
  }
  function open(code) {
    deck.value = code;
    showCard(0);
    dialog.showModal();
    flip.focus();
  }
  document.querySelectorAll('[data-lang]').forEach(button => {
    const code = button.dataset.lang;
    deck.add(new Option(button.textContent, code));
    button.onclick = () => open(code);
  });
  $('#try').onclick = () => open(tr ? 'en' : 'es');
  deck.onchange = () => showCard(0);
  flip.onclick = () => {
    const count = phrases[deck.value].length;
    if (answer.hidden) {
      answer.hidden = false;
      flip.textContent = i + 1 === count
        ? (tr ? 'Baştan başla' : 'Start again')
        : (tr ? 'Sonraki kelime' : 'Next word');
    } else {
      showCard((i + 1) % count);
    }
  };
  const buttons = document.querySelectorAll('[data-screen]');
  buttons.forEach(button => {
    button.onclick = () => {
      buttons.forEach(item => {
        const active = button === item;
        const name = item.dataset.screen;
        item.setAttribute('aria-pressed', String(active));
        $('#' + name).hidden = !active;
        $('[data-image="' + name + '"]').hidden = !active;
      });
    };
  });
}
if ($('#try')) initPractice();
