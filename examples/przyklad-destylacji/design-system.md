# Design system - Activy x KLIENT

> Finalny, semantyczny design system marki Activy (deck Activy x KLIENT, 16 slajdow).
> Liczby pochodza z destylacji prezentacji (tokens.json), a role zostaly POTWIERDZONE
> na zbudowanych slajdach referencyjnych (klient-s1 / s4 / s6). To jest zrodlo prawdy
> dla nowych slajdow - uzywaj nazw rol i zmiennych ponizej, nie wymyslaj wlasnych kolorow.

---

## 1. Paleta (role potwierdzone na slajdach)

Activy to jasna, optymistyczna marka: bialy slajd, zielen jako sygnatura, ciepla szarosc
jako tekst i wachlarz zywych akcentow do kategoryzowania trescie i danych.

### Kolory glowne (rdzen marki)

| rola | hex | gdzie wystepuje na slajdach |
|---|---|---|
| `--brand` | `#26C16F` | GLOWNY kolor marki. Eyebrow/nadtytul, tytuly sekcji, tlo pigulki (s4), CTA, highlighty, washe tla. Najmocniejszy akcent - uzywaj go na "co najwazniejsze". |
| `--brand-strong` | `#27B767` | Ciemniejszy wariant zieleni do obrysow/linii (np. wykresy, separatory) gdy `--brand` jest za jasny na cienkiej linii. |
| `--ink` | `#444444` | GLOWNY kolor tekstu naglowkow i tresci (tytuly s1/s6, listy bullet). Cieple, miekkie "czarne" marki. |
| `--ink-muted` | `#545454` | Tekst drugorzedny / dluzsze akapity opisowe (body, podpisy paragrafow). |
| `--ink-soft` | `#737373` | Tekst pomocniczy: captiony, metki, jednostki ("25 PLN", "6 miesiecy"). |
| `--ink-contrast` | `#000000` | Mocny kontrast dla kluczowego body na bialym (np. glowny akapit s4). Uzywaj oszczednie. |
| `--paper` | `#FFFFFF` | Tlo slajdu i kart. Domyslnie wszystko siedzi na bieli. |

### Akcenty kategorii / danych (kolorowy kod)

Uzywane do pigulek nawigacyjnych, znacznikow bullet, wykresow i odroznienia watkow.
Nie sa to "tla slajdu" - to akcenty na bialym.

| rola | hex | typowe uzycie |
|---|---|---|
| `--accent-purple` | `#A038F6` | Pigulki kategorii w topnavie (INTEGRACJA / ZDROWIE...), znaczniki bullet, dekoracyjny blob (s1). Najczestszy akcent po zieleni. |
| `--accent-orange` | `#FF8600` | Highlighty liczb, wyroznienia w danych, akcent cieply. |
| `--accent-blue` | `#5479F7` | Alternatywny kolor tytulu/sekcji, serie na wykresach, watek "dane/raporty". |

### Powierzchnie i tinty (delikatne tla dekoracyjne)

| rola | hex | typowe uzycie |
|---|---|---|
| `--surface-mint` | `#A8E6C5` | Pelne organiczne bloby/luki tla (za telefonem s1, arch s6). Mocniejszy zielony tint. |
| `--surface-mint-soft` | `#DEF7EA` | Subtelne washe / wypelnienia kart i kafli (lzejszy zielony tint). |
| `--surface-sand` | `#F2EFE8` | Ciepla kremowa powierzchnia dekoracyjna (arch / panel za grafika, s6). |
| `--surface-cloud` | `#F7F9FC` | Chlodne, prawie biale tlo pomocnicze (subtelne sekcje/kafle). |
| `--line` | `#C4C9CF` | Cienkie linie/obrysy neutralne, ramki kart. |

Zasada hierarchii kolorystycznej: zielen = marka i "to wazne", szarosc `--ink` = tresc,
fiolet/pomarancz/niebieski = kategorie i akcenty, mint/sand = dekoracja tla. Na jednym
slajdzie zwykle 1 dominujacy akcent + zielen, reszta to neutrale.

---

## 2. Typografia

Jeden font dla calej marki: **Poppins** (Google Fonts). Wagi w uzyciu:

- **400 Regular** - body, opisy, captiony.
- **600 SemiBold** - tytuly slajdow (waga "title" w decku).
- **700 Bold** - eyebrow/nadtytuly wersalikami, pigulki, mocne wyroznienia.

Italics pojawia sie raz - traktuj jako wyjatek, nie token.

### Skala (slajd = 1920x1080, px liczone dla tej sceny)

| rola | px | waga | kolor domyslny | uzycie |
|---|---|---|---|---|
| `display` | 84-92 | 600 | `--ink` | Tytul slajdu otwierajacego (jeden duzy headline, s1). |
| `h1` | 53 | 600 / 700 | `--brand` lub `--ink` | Glowny tytul slajdu trescowego. Zielen gdy chcesz brand, `--ink` gdy spokojniej (s6). |
| `h2` | 39 | 600 | `--ink` | Podtytul / naglowek bloku w obrebie slajdu. |
| `eyebrow` | 26-27 | 700 | `--brand` | Nadtytul WERSALIKAMI nad h1, letter-spacing ~0.15-0.18em (np. "ACTIVY NA CALYM SWIECIE"). |
| `body-lg` | 27-31 | 400 | `--ink` / `--ink-contrast` | Glowny akapit / wyrozniona tresc, listy bullet. |
| `body` | 22-25 | 400 | `--ink` / `--ink-muted` | Standardowy tekst, listy, opisy pod grafikami. |
| `caption` | 16-19 | 400 / 700 | `--ink-soft` / `--paper` | Metki, jednostki, tekst w pigulkach (700, bialy na zieleni). |

Wskazowki: naglowki maja ciasny line-height (1.1-1.18) i lekko ujemny letter-spacing
(-1px na display/h1). Eyebrow zawsze wersaliki + dodatni tracking. Body line-height 1.3-1.5.

---

## 3. Komponenty marki

Slownie, jak wygladaja na slajdach (do odtworzenia w HTML lub z components.html):

- **Pigulka-kategoria** - mocno zaokraglony "stadion" (border-radius 22-60px), tekst
  WERSALIKAMI Poppins 700, bialy. Dwa warianty tla: fioletowy (`--accent-purple`) jako
  pigulki nawigacyjne kategorii w topnavie (s1) oraz zielony (`--brand`) jako pigulki
  z teza/cecha (s4). Wysokosc ~43px dla nawigacji, wieksze bloki dla tez. Padding boczny ~26px.

- **Karta / kafel** - prostokat na `--paper` (lub `--surface-cloud` / `--surface-mint-soft`),
  zaokraglone rogi, delikatny obrys `--line`. Trzyma dane, wykres albo mini-statystyke
  (np. karta "Liczba zarejestrowanych 494", karty charytatywne). Tekst `--ink`, liczby
  moga byc wyroznione akcentem.

- **Sekcja-naglowek** - blok startowy slajdu: eyebrow (`--brand`, wersaliki, 26-27px/700)
  bezposrednio nad h1 (53px/600-700). Nad nim oddech, pod nim body. To powtarzalny rytm
  otwarcia kazdego slajdu trescowego (s4, s6).

- **Stopka / logo** - logo Activy (`assets/image7.png`) w prawym gornym rogu,
  ~9% szerokosci slajdu, ok. top 3.4%. Na slajdach klienckich logo partnera (KLIENT,
  `assets/image13.png`) po lewej od logo Activy. To staly element brandujacy kazdy slajd.
  Sciezki sa zawsze WZGLEDNE do pliku slajdu (folder `assets/` obok HTML), nie od roota repo.
  Szczegoly w sekcji "Manifest assetow".

- **KPI / liczba** - duza liczba (Poppins 700, 53px+, zwykle `--brand` lub `--accent-*`)
  z mniejszym podpisem pod spodem (`--ink-soft`, 16-22px). Czesto na karcie albo obok
  donut/bar chartu. Sluzy do "twardego dowodu" (np. "ponad 400 firm", "494").

- **Dekoracja tla** - organiczne bloby i luki (arch) z duzym promieniem rogow,
  wypelnione `--surface-mint`, `--surface-mint-soft` albo `--surface-sand`. Siedza za
  trescia/grafika, nigdy nie konkuruja z tekstem. To "podpis wizualny" decku.

---

## 4. Gotowy blok `:root` (wklej do kazdego nowego slajdu)

```css
:root{
  /* === Rdzen marki === */
  --brand:         #26C16F;  /* glowny akcent: eyebrow, tytuly, CTA, pigulka, highlight */
  --brand-strong:  #27B767;  /* ciemniejsza zielen: obrysy, cienkie linie, hover */
  --on-brand:      #FFFFFF;  /* tekst/ikony na tle --brand */

  /* === Tekst (ink) === */
  --ink:           #444444;  /* glowny tekst naglowkow i tresci */
  --ink-muted:     #545454;  /* tekst drugorzedny / dlugie akapity, bullety */
  --ink-soft:      #737373;  /* captiony, metki, jednostki */
  --ink-contrast:  #000000;  /* mocny kontrast (oszczednie) */

  /* === Powierzchnie === */
  --paper:             #FFFFFF;  /* tlo slajdu i kart */
  --surface-mint:      #A8E6C5;  /* mocny zielony blob/arch tla */
  --surface-mint-soft: #DEF7EA;  /* subtelny zielony panel/kafel */
  --surface-sand:      #F2EFE8;  /* ciepla kremowa powierzchnia (arch) */
  --surface-cloud:     #F7F9FC;  /* chlodne prawie biale tlo pomocnicze */
  --line:              #C4C9CF;  /* neutralne obrysy / ramki kart */
  --line-soft:         #BFE6D2;  /* mietowy divider na tincie */

  /* === Akcenty kategorii / danych === */
  --accent-purple: #A038F6;  /* pigulki nawigacji, bullety, blob */
  --accent-orange: #FF8600;  /* highlighty liczb, cieply akcent */
  --accent-blue:   #5479F7;  /* alt tytul, serie wykresow, watek danych */

  /* === Typografia === */
  --font-display: 'Poppins', system-ui, sans-serif;  /* tytuly */
  --font-body:    'Poppins', system-ui, sans-serif;  /* tresc */
  --fw-regular: 400;
  --fw-semibold: 600;
  --fw-bold: 700;
  --fs-display: 88px;
  --fs-h1:      53px;
  --fs-h2:      39px;
  --fs-eyebrow: 27px;
  --fs-body-lg: 28px;
  --fs-body:    24px;
  --fs-caption: 18px;
  --eyebrow-track: 0.16em;  /* letter-spacing dla eyebrow / wersalikow */

  /* === Ksztalt === */
  --radius-pill: 60px;
  --radius-card: 18px;
  --radius-sm:   8px;
  --shadow-card: 0 10px 30px rgba(0,0,0,.08);
  --shadow-soft: 0 4px 16px rgba(0,0,0,.06);

  /* === Uklad / safe-area (z destylacji 16 slajdow) === */
  --margin-x:      5.6%;  /* lewy/prawy margines tresci */
  --margin-top:    3.4%;  /* gorny pas (logo) */
  --margin-bottom: 4%;    /* dolna stopka */
}
```

---

## Uklad / siatka (safe-area)

Geometria potwierdzona na destylacji 16 slajdow (scena `1920x1080`). Trzymaj tresc w tej
bezpiecznej strefie - daje to spojny rytm calego decku i miejsce na stale loga.

| strefa | wartosc | token | uzycie |
|---|---|---|---|
| Margines tresci (lewo/prawo) | `5.6%` | `--margin-x` | Lewa krawedz kolumny tekstu i prawa krawedz wizualu. Nic nie wchodzi blizej brzegu. |
| Gorny pas (logo) | `3.4%` | `--margin-top` | Pas na loga w gornych rogach (Activy prawo, klient lewo). Tytuly zaczynaja sie pod nim. |
| Dolna stopka | `~4%` | `--margin-bottom` | Dolny oddech / stopka (np. `activy.app`). Tresc nie schodzi nizej. |
| Start tytulu | ok. `x=5.6%` / `y=18.8%` | `--margin-x` + offset | Eyebrow/h1 startuja od lewego marginesu, ponizej gornego pasa z logo. |

**Dominujacy uklad: 2 kolumny** (tresc po lewej / wizual po prawej). Tak zbudowanych jest
16/16 slajdow trescowych: lewa kolumna trzyma eyebrow -> h1 -> body / bullety / KPI,
prawa kolumna trzyma grafike, telefon, wykres albo zdjecie. Bloby dekoracyjne siedza ZA
prawa kolumna.

Jak uzyc tokenow w HTML:

```css
.slide {
  /* scena 1920x1080, tlo --paper */
  padding: var(--margin-top) var(--margin-x) var(--margin-bottom);
}
.slide__content {        /* lewa kolumna - tresc */
  margin-left: var(--margin-x);
  padding-top: 18.8%;    /* start tytulu pod gornym pasem logo */
}
.slide__visual {         /* prawa kolumna - wizual */
  margin-right: var(--margin-x);
}
.logo-activy {           /* stale, prawy gorny rog */
  position: absolute;
  top: var(--margin-top);
  right: var(--margin-x);
  width: 9%;
}
.logo-client {           /* podmienialne, po lewej od Activy */
  position: absolute;
  top: var(--margin-top);
  right: calc(var(--margin-x) + 11%);
}
```

---

## Manifest assetow

Assety bierzemy z folderu `assets/` OBOK pliku slajdu (sciezka wzgledna `assets/imageX.png`),
NIE z roota repo. Manifest mowi co dany plik znaczy semantycznie - dzieki temu wiadomo, co
jest stale brandem Activy, a co podmieniasz dla nowego klienta.

| plik | rola | podmienialny? |
|---|---|---|
| `assets/image7.png` | **Logo Activy** - stale, prawy gorny rog, ~9% szer., top ~3.4%. Na 9 slajdach. | NIE - zostaje zawsze |
| `assets/image13.png` | **Logo KLIENTA** (tu: KLIENT) - lewa strona gornego pasa, obok logo Activy. Na 3 slajdach klienckich. | TAK - podmieniasz na logo aktualnego klienta |
| `assets/image46.png` | Powtarzalny element sekcji (naglowek/marker grupy slajdow 6-9), nie logo marki. | nie dotyczy (element layoutu) |
| `assets/image19.png` | Powtarzalny element sekcji (np. ikona/marker, slajdy 4 i 10). | nie dotyczy (element layoutu) |
| `assets/image24.png` | Powtarzalny element sekcji (slajdy 4 i 10). | nie dotyczy (element layoutu) |
| `assets/image25.png` | Powtarzalny element sekcji (slajdy 4 i 10). | nie dotyczy (element layoutu) |

**Dla nowego klienta:** podmieniasz TYLKO logo klienta (`assets/image13.png` -> logo nowej
firmy), a logo Activy (`assets/image7.png`) ZOSTAJE bez zmian. Powtarzalne elementy sekcji
(`image46/19/24/25`) to czesc layoutu Activy, nie loga - ich nie ruszasz, chyba ze zmienia
sie tresc danej sekcji. Pozostale `imageX.png` (na 1 slajdzie) to grafiki tematyczne
konkretnego slajdu - bez stalej roli brandowej.

---

## 5. Jak zrobic nowy slajd (Tryb C)

1. **Scena.** Utworz plik HTML z frontend-slides ze scena `1920x1080` (stage skalowany
   skryptem fit-to-window). Tlo `--paper` (biale). Font Poppins ladowany z Google Fonts
   (link na gorze pliku).
2. **Tokeny.** Wklej blok `:root` z sekcji 4 do `<style>`. Od tego momentu uzywaj tylko
   `var(--brand)`, `var(--ink)` itd. - zero hardkodowanych hexow.
3. **Komponenty.** Skladaj slajd z komponentow z `components.html` (pigulka-kategoria,
   karta, sekcja-naglowek, KPI, stopka) - opisanych w sekcji 3. Trzymaj rytm otwarcia:
   eyebrow (`--brand`, wersaliki) -> h1 -> body.
4. **Logo i assety.** Logo Activy i stale grafiki bierz z folderu `assets/` OBOK pliku
   slajdu (sciezka wzgledna `assets/imageX.png`, nie od roota repo). Logo Activy
   (`assets/image7.png`) w prawym gornym rogu, ~9% szer., top ~3.4%; logo klienta
   (`assets/image13.png`) po lewej od Activy. Dla nowego klienta podmieniasz TYLKO logo
   klienta - logo Activy zostaje (patrz "Manifest assetow").
5. **Dekoracja.** Tlo wzbogacaj blobami/arch z `--surface-mint` / `--surface-mint-soft` /
   `--surface-sand`, zawsze ZA trescia. Jeden dominujacy akcent na slajd plus zielen,
   reszta neutralna.
6. **Powiedz agentowi CO ma byc na slajdzie** (tresc, dane, hierarchia) - on ulozy to
   z TYCH tokenow i komponentow, zgodnie z marka Activy.

---

## Jak instruowac AI (Tryb C)

### a) Szablon promptu do agenta

Skopiuj i uzupelnij `[...]`:

```text
Zrob slajd [typ: otwierajacy / trescowy / dane / CTA] o [temat].
Tresc:
- eyebrow (nadtytul wersalikami): [...]
- h1 (glowny tytul): [...]
- body / bullety: [...]
- dane / KPI (jesli sa): [...]
- wizual po prawej: [opis grafiki / wykresu / telefonu]

Uzyj design systemu Activy:
- paleta TYLKO z bloku :root (sekcja 4) - var(--brand), var(--ink) itd., zero nowych hexow
- font Poppins + skala (--fs-h1, --fs-body...) z tej skali
- komponenty z components.html (pigulka-kategoria, karta, sekcja-naglowek, KPI, stopka)
- uklad 2 kolumny w safe-area (var(--margin-x) / --margin-top / --margin-bottom)
- logo Activy (assets/image7.png) w prawym gornym rogu; logo klienta (assets/image13.png) po lewej
- dekoracja (bloby mint/sand) ZA trescia
```

### b) Checklista on-brand (6 punktow)

1. **Kolory tylko z palety** - wylacznie tokeny z `:root` (`var(--brand)`, `var(--ink)`,
   `var(--accent-*)`...). Zero hexow spoza listy.
2. **Font Poppins + skala** - jeden font (Poppins 400/600/700), rozmiary z `--fs-*`
   (display/h1/h2/eyebrow/body-lg/body/caption).
3. **1 dominujacy akcent + zielen** - na slajdzie zielen `--brand` plus maks. jeden akcent
   kategorii (fiolet / pomarancz / niebieski), reszta to neutrale.
4. **Dekoracja ZA trescia** - bloby/arch (`--surface-mint` / `--surface-sand`) siedza pod
   trescia, nigdy nie konkuruja z tekstem ani go nie zaslaniaja.
5. **Rytm otwarcia: eyebrow -> h1 -> body** - kazdy slajd trescowy zaczyna eyebrow
   (`--brand`, wersaliki, tracking `--eyebrow-track`), pod nim h1, pod nim body.
6. **Logo w rogu** - Activy (`assets/image7.png`) prawy gorny rog ~9% szer.; logo klienta
   po lewej od niego. Tresc trzyma sie safe-area (`--margin-x` / `--margin-top` / `--margin-bottom`).

### c) Anty-wzorce (czego NIE robic)

- **NIE wymyslaj hexow spoza palety** - zaden kolor, ktorego nie ma w `:root`.
- **NIE dark theme** - tlo zawsze biale (`--paper`). Activy jest jasna i optymistyczna.
- **NIE em-dash** ani en-dash (`-`, `-`) - zawsze zwykly myslnik ASCII `-`.
- **NIE wiecej niz 1-2 akcenty na slajd** - zielen plus maks. jeden akcent kategorii;
  tecza akcentow lamie hierarchie marki.
