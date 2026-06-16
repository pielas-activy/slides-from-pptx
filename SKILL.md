---
name: slides-from-pptx
description: Prowadzi uzytkownika przez dostosowanie skilla frontend-slides do JEGO WLASNEJ prezentacji. Glowny tryb: wierne odwzorowanie firmowego PowerPointa (.pptx) jako edytowalny HTML - wyciaga prawdziwe assety z pliku, odtwarza uklad i ksztalty, i iteruje z porownaniem screenshotow (SSIM) az zgadza sie z wzorcem. Potem DESTYLUJE z prezki design system (paleta, fonty, skala typografii, loga, komponenty) do reuzywalnego folderu, dzieki czemu user robi KOLEJNE, nowe slajdy z AI zamiast w PowerPoincie. Drugi tryb: dopasowanie do marki przez design.md / repo / strone www / logo. Uzywaj gdy user mowi: "zrob z mojego PowerPointa HTML", "wierne odwzorowanie prezentacji", "moja prezka jako kod", "wyciagnij design system z mojej prezki", "zrob nowy slajd w stylu mojej firmy", "dopasuj slajdy do mojej marki", "pptx na html", "slides from pptx", "/slides-from-pptx". Wspolpracuje ze skillem frontend-slides (oryginalnym), nie zastepuje go.
---

# slides-from-pptx (wierna prezka)

Cel: pomoc nie-koderowi zrobic prezentacje w HTML, ktora wyglada **jak jego wlasna** - albo wiernie jak istniejacy firmowy PowerPoint, albo zgodnie z jego marka. Skill jest **przewodnikiem + automatem**: prowadzi uzytkownika krok po kroku i sam uruchamia narzedzia.

Mow do uzytkownika **po polsku**, prosto, bez zargonu. Tlumacz "dlaczego" przed "co".

## Zaleznosc

Ten skill steruje oryginalnym skillem [`frontend-slides`](https://github.com/zarazhangrui/frontend-slides) (konwencje HTML: staly stage 1920x1080, jeden samodzielny plik, `:root` ze zmiennymi). Jesli `frontend-slides` jest zainstalowany, korzystaj z jego `viewport-base.css` i `html-template.md`. Jesli nie - i tak dziala, bo boilerplate jest ponizej.

## Skrypty (w `scripts/`)

| Skrypt | Co robi |
| --- | --- |
| `setup.sh` | Instaluje zaleznosci trybu wiernej kopii (python-pptx, playwright, scikit-image). Raz. |
| `extract-assets.sh <pptx> <folder>` | Wyciaga WSZYSTKIE grafiki z .pptx do folderu (pptx to zip). |
| `dump-layout.py <pptx> <folder>` | Zrzuca dokladny uklad kazdego slajdu (pozycje %, tekst, font, kolor tekstu, kolor wypelnienia/gradientu/obrysu, obraz) do `layout-N.json`. |
| `distill-ds.py <folder-z-layoutami> [out]` | DESTYLUJE design system: czyta `layout-*.json` i agreguje palete, fonty, skale typografii, powtarzalne loga -> `_ds/tokens.json` + `_ds/design-system.md`. To zamienia jednorazowa kopie w reuzywalny system do nowych slajdow. |
| `score.sh <html> <wzorzec.png> <render.png> [--structure]` | Renderuje slajd HTML i liczy SSIM vs wzorzec. |

---

## Faza 0: Wykryj tryb

Zapytaj uzytkownika (uzyj natywnego UI pytan, jesli jest):

**"Co chcesz zrobic?"**
- **A) Mam gotowy PowerPoint i chce go wiernie odtworzyc w HTML** (najczestszy przypadek)
- **B) Chce robic nowe prezki w stylu mojej marki** (mam logo / strone / design system, nie konkretny plik do skopiowania)
- **C) Mam juz przerobiona prezke i chce robic KOLEJNE, nowe slajdy z AI** (po Trybie A)

Tryb A -> sekcja "Tryb A". Tryb B -> sekcja "Tryb B". Tryb C -> sekcja "Tryb C".

**Pelny luk wartosci (do tego dazymy):** Tryb A (wierna kopia pptx) -> **Faza 3: Destyluj** (wyciagnij design system z prezki) -> Tryb C (rob dowolne nowe slajdy gadajac z AI, bez PowerPointa). User dostaje nie tylko kopie swojej prezki w HTML, ale **reuzywalny system** do produkowania kolejnych slajdow.

---

## Tryb A: Wierne odwzorowanie PowerPointa

Najwazniejszy use case. Cel: HTML, ktory wyglada **identycznie** jak slajdy z `.pptx`, ale jest edytowalny, lekki i moze miec zywe/interaktywne elementy.

### A0. Co user musi dostarczyc (powiedz mu to wprost)
1. **Plik `.pptx`** - z niego bierzemy prawdziwe grafiki i dokladne pozycje.
2. **Wzorzec do porownan: slajdy jako PNG (albo PDF) wyeksportowane z PowerPointa.**
   Poprowadzi go: w PowerPoincie `Plik > Eksportuj > Zmien typ pliku > PNG > Wszystkie slajdy` (albo `Zapisz jako > PDF`).
   - **Dlaczego user, a nie my:** to jest **prawdziwy render PowerPointa**, bez strat. Gdybysmy renderowali wzorzec sami (LibreOffice), podstawia fonty i przesuwa elementy - wzorzec klamie. Eksport od usera = zlota prawda. Bonus: nie trzeba instalowac LibreOffice.
   - Jesli user nie moze wyeksportowac: fallback - zainstaluj fonty firmowe i wyrenderuj `.pptx` przez LibreOffice (`soffice --headless --convert-to pdf` + `pdftoppm -png`), ale uprzedz, ze wzorzec bedzie mniej wierny.

### A1. Setup (raz)
`bash scripts/setup.sh`

### A2. Wyciagnij prawdziwe assety
`bash scripts/extract-assets.sh "prezentacja.pptx" "robocze/assety"`
Wszystkie zdjecia, loga, screeny, ikony, QR laduja do folderu. Skopiuj je obok docelowego HTML (np. `assety/`), bo HTML bedzie je referencjowac wzglednie.

### A3. Wyciagnij uklad
`python3 scripts/dump-layout.py "prezentacja.pptx" "robocze"`
Powstaja `layout-1.json ... layout-N.json`. Kazdy element: `x/y/w/h` (PROCENT slajdu), `text`, `font`, `pt`, `color`, `img` (nazwa pliku grafiki). To jest mapa montazowa.

### A4. Zloz HTML slajdu (boilerplate stalego stage)

```html
<!DOCTYPE html><html lang="pl"><head><meta charset="UTF-8">
<!-- Wczytaj realny font slajdu. Jesli to Arial/Calibri (fonty systemowe) -
     albo uzyj ich wprost dla idealnej zgodnosci, albo web-odpowiednika: Arial->Arimo, Calibri->Inter. -->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:100%;height:100%;overflow:hidden;background:#fff;font-family:'Poppins',sans-serif}
.stage{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;background:#fff;overflow:hidden}
.el{position:absolute}
img.el{object-fit:contain}
</style></head>
<body><div class="stage" id="stage">
  <!-- KAZDY element: position:absolute; left/top/width w % (z layout JSON).
       Obraz:   <img class="el" src="assety/imageX.png" style="left:X%;top:Y%;width:W%">
       Tekst:   <div class="el" style="left:X%;top:Y%;width:W%;font:600 92px Poppins;color:#444">...tekst...</div>
       Ksztalt: <div class="el" style="left:X%;top:Y%;width:W%;height:H%;background:#26C16F;border-radius:99px"></div> -->
</div>
<script>const s=document.getElementById('stage');function f(){const k=Math.min(innerWidth/1920,innerHeight/1080);s.style.transform=`translate(${(innerWidth-1920*k)/2}px,${(innerHeight-1080*k)/2}px) scale(${k})`}f();addEventListener('resize',f)</script>
</body></html>
```

Zasady montazu:
- **Grafiki (`img` w JSON) = ZAWSZE prawdziwy plik z assetow.** Nigdy nie odrysowuj zdjecia/loga, ktore istnieje jako plik.
- **Ksztalty wektorowe bez `img`** (tla, bloby, pigulki, karty, linie) - odtworz w CSS na ich pozycji. Kolor wyssij z wzorca PNG.
- **Tekst** - dokladny `text` + waga fontu z JSON. Rozmiar px = `pt * px_per_pt` (z JSON). Kolor z `color` albo z PNG.
- `left/top/width` biora sie wprost z procentow w JSON.

### A5. PETLA "loop + goal" (rdzen metody)

Iteruj kazdy slajd:
1. `bash scripts/score.sh slajd-N.html robocze/wzorzec-N.png robocze/render-N.png`
   -> wypisze `SSIM=0.xxx` i zapisze render do `render-N.png`.
2. **Obejrzyj** `render-N.png` OBOK `wzorzec-N.png`. Znajdz najwieksze roznice: zla pozycja, zly rozmiar, zly kolor, brakujacy element, nadmiarowy, nakladka, ucięcie, zla waga fontu.
3. Popraw HTML pod najwieksza roznice.
4. Wroc do 1.

**Kiedy STOP (bramka - to jest klucz, bo "9/10" jest subiektywne):**
- **Bramka = CHECKLISTA 5/5** (konkretne TAK/NIE, ocenione z render vs wzorzec):
  1. teksty - wszystkie obecne i zgodne,
  2. kolory - zgodne,
  3. assety - kazda prawdziwa grafika obecna i na wlasciwej pozycji,
  4. uklad - proporcje i pozycje zgodne z wzorcem,
  5. brak nakladek / uciec.
- **SSIM = kompas, nie prog.** Uzywaj go do: (a) ktora czesc poprawic, (b) czy moja zmiana nie pogorszyla (regresja), (c) czy przestal rosnac (plateau = osiagnieto sufit, koniec).
- **Wazne o sufitach SSIM:** kopie renderuje Chrome, wzorzec PowerPoint - rozny antialiasing liter. Na gestym tekscie / siatce logo SSIM (pelny) plateauje ok. 0.68-0.85 NAWET gdy wizualnie jest 1:1. Nie gon 0.9 na sile - zaufaj checkliscie.
- **Chcesz jednej twardej liczby z progiem 0.9?** Uzyj `score.sh ... --structure` (mierzy uklad, nie piksele - znosi antialiasing). Wtedy `>= 0.9` jest sensownym progiem. Mow uzytkownikowi obie liczby.

### A6. Dostawa
Samodzielny plik `.html` per slajd (albo jeden plik z wieloma `.slide`, wg konwencji frontend-slides). To jego, offline, edytowalny, w git.

---

## Faza 3: Destyluj design system (po Trybie A - to jest druga polowa wartosci)

Po wiernym odtworzeniu prezki user ma kupe plikow HTML. Ale prawdziwa wartosc to **moc robienia KOLEJNYCH slajdow z AI zamiast w PowerPoincie**. Do tego destylujemy z prezki jego design system - raz.

### F3.1. Wygeneruj tokeny (deterministycznie)
Masz juz `layout-*.json` z A3. Odpal:
```
python3 scripts/distill-ds.py "robocze" "robocze"
```
Powstaje `robocze/_ds/`:
- **`tokens.json`** - maszynowo: paleta (kolory wg czestosci, z fill/text/grad/line), fonty + wagi, skala typografii (px + rola), powtarzalne assety (= loga).
- **`design-system.md`** - czytelny szkic z gotowym blokiem `:root`.

`distill-ds.py` daje TWARDE liczby (wyciagniete z plikow), ale **role zgaduje heurystyka** (najczestszy chromatyczny kolor = primary itd.).

### F3.2. Dopracuj semantyke (agent + oczy)
Przejrzyj `tokens.json` i 2-3 zbudowane slajdy, i dopisz/popraw w `design-system.md`:
- **Nazwy rol palety** - ktory kolor to akcent CTA, ktory to kategorie, ink, paper (potwierdz patrzac na slajdy, nie ufaj samej heurystyce).
- **Komponenty marki** - wyciagnij powtarzalne wzorce z gotowych slajdow do `templates/components.html` (pigulka-kategoria, karta, naglowek-sekcji, stopka z logo, KPI/liczba). Kazdy komponent uzywa `var(--brand)` itd., NIE hardcodowanych hexow - dzieki temu dziala z dowolnym `:root`.
- **Loga** - skopiuj powtarzalne assety (z `tokens.json -> assets.recurring`) do `assets/` obok nowych slajdow.

Wynik Fazy 3 = folder, ktory wystarcza do robienia nowych slajdow bez oryginalnego pptx:
```
_ds/design-system.md     # tokeny + :root + jak uzywac
_ds/tokens.json          # maszynowo
templates/components.html # biblioteka klockow
assets/                  # loga marki
```

---

## Tryb C: Nowy slajd z design systemu (bez PowerPointa)

Gdy user ma juz design system z Fazy 3 (albo z Trybu B) i chce zrobic NOWY slajd, ktorego nie bylo w oryginale.

1. **Wczytaj kontekst:** przeczytaj `_ds/design-system.md` (paleta, typografia, `:root`) i `templates/components.html` (klocki).
2. **Zapytaj o tresc slajdu:** co ma byc (tytul, punkty, liczby, CTA?). To jedyne czego brakuje - reszta jest w systemie.
3. **Zloz slajd:**
   - Boilerplate stalego stage 1920x1080 + skrypt skalujacy (jak w Trybie A / w design-system.md).
   - Wklej blok `:root` z `design-system.md`. Import fontu (np. Poppins z Google Fonts).
   - **Kolory WYLACZNIE z palety** (`var(--brand)`, `var(--accent-*)`, `var(--ink)`, `var(--paper)`). Zero obcych hexow - to jest gwarancja on-brand.
   - Skladaj z **komponentow** z `components.html`, nie generycznych divow.
   - Logo marki w stopce z `assets/`.
   - Typografia wg skali (display na tytul, body na opis).
4. **Sprawdz on-brand (bramka):**
   - kazdy kolor z palety? (szukaj hardcodowanych hexow spoza `:root` - to blad),
   - font i rozmiary ze skali?,
   - uzyte komponenty marki, nie generyczne?,
   - logo w stopce?,
   - technicznie OK (stage + skalowanie, brak nakladek).
5. **Iteruj** jak w Trybie A, ale wzorcem nie jest konkretny slajd - jest **design system**. Renderuj (`shot.mjs`), ogladaj, poprawiaj pod spojnosc z systemem.

Tak user robi 10. i 50. slajd gadajac z AI, a kazdy wyglada jak z jego firmowej prezki.

---

## Tryb B: Dopasowanie do marki (bez konkretnego pliku do kopiowania)

Gdy user chce robic NOWE prezki w swoim stylu. Kolejnosc metod od najwierniejszej (z researchu):

1. **Repo z design systemem (najlepsze, jesli ma)** - wskaz Claude folder z kodem (zmienne CSS / Tailwind theme / komponenty). Reuzywa `var(--primary)` itd. wprost, zero strat. Najlepsze dla landingow; do slajdow przepisz wartosci do bloku `:root`.
2. **design.md / blok brandu (domyslne, gdy nie ma repo)** - jeden maly plik: tokeny (hexy, fonty, spacing) + krotki opis "do czego" (np. "akcent = CTA"). User wkleja go do kazdego promptu. Wzor: `templates/brand-block.md`. To jest najlepsza metoda przenosna.
3. **Stara prezka .pptx** - uzyj `extract-assets.sh` (paleta z fillow slajdow, nie z `theme1.xml` - ten czesto jest domyslny Office!) i fontow ze slajdow. Destyluj do bloku `:root`.
4. **Logo + 2-3 kolory + font** - minimum, ale wystarcza na on-brand. Dolacz logo jako plik (frontend-slides wkleja je do podgladow).
5. **Strona www** - zassij CSS strony po kolory/fonty (`curl` po pliku CSS, nie sam WebFetch, bo WebFetch zamienia strone na markdown i nie czyta realnego CSS). Starter palety -> potem popraw recznie.

Potem przekaz do frontend-slides: w jednym promptcie **nazwij kolory/fonty/klimat wprost** ("uzyj mojego brandu: tlo #..., akcent #..., display X, body Y"), dolacz logo, i poprzez "honor explicit overrides" frontend-slides zbuduje TWOJ system, nie generyczny preset.

---

## Pulapki (do przekazania uzytkownikowi)
- **`theme1.xml` w .pptx czesto klamie** - to domyslny motyw Office (niebieski, Calibri). Prawdziwy brand siedzi w fillach slajdow / na renderze. Ufaj fillom i wzorcowi PNG, nie motywowi.
- **Ilustracje/zdjecia = assety, nie kod.** Skill odtwarza uklad, kolory, typografie i ksztalty CSS. Konkretny rysunek bierzemy jako plik (dlatego ekstrakcja assetow).
- **Fonty firmowe Arial/Calibri** = systemowe. Dla zgodnosci uzyj ich wprost albo web-odpowiednika (Arimo/Inter).
- **Mobile / 16:9** - slajdy sa sztywne 16:9, na telefonie z pasami. Do czytania na telefonie lepszy PDF.
