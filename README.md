# slides-from-pptx

Skill dla kursantow AI Builder Camp, ktory prowadzi przez **dostosowanie skilla [frontend-slides](https://github.com/zarazhangrui/frontend-slides) do Twojej wlasnej prezentacji**.

Glowny use case: **masz firmowy PowerPoint, nie lubisz w nim pracowac - robisz z niego wierny, edytowalny HTML**, ktory wyglada tak samo, a powstaje szybciej i moze miec zywe elementy. A potem **z tej samej prezki wyciagasz design system i robisz KOLEJNE, nowe slajdy z AI - juz bez PowerPointa.**

## Pelny luk wartosci

```
Twoj firmowy .pptx
   -> A. Wierna kopia w HTML        (Twoja prezka, edytowalna, lekka)
   -> Faza 3. Destyluj design system (paleta + fonty + skala + loga + komponenty)
   -> C. Nowe slajdy z AI           (10. i 50. slajd gadajac z agentem, on-brand)
```

Sedno: nie dostajesz tylko jednorazowej kopii. Dostajesz **reuzywalny system**, ktorym produkujesz dowolne nowe slajdy wygladajace jak z Twojej firmowej prezki.

## Trzy tryby

- **A. Wierna kopia PowerPointa** (najwazniejszy). Wyciaga prawdziwe grafiki z `.pptx`, odtwarza uklad i ksztalty, i iteruje porownujac screenshoty z Twoim wzorcem, az sie zgadza. Petla "loop + goal" z obiektywna bramka.
- **C. Nowy slajd z design systemu.** Po Trybie A `distill-ds.py` destyluje z prezki palete, fonty, skale typografii i loga do `_ds/`. Potem mowisz agentowi CO ma byc na slajdzie - on uzywa TWOICH tokenow i komponentow, nie generycznych.
- **B. Dopasowanie do marki** bez konkretnego pliku: przez `design.md`, repo z design systemem, strone www albo logo + kolory.

## Instalacja (jedna linia)

```bash
git clone https://github.com/pielas-activy/slides-from-pptx.git ~/.claude/skills/slides-from-pptx
```

Potem w Claude Code: `/slides-from-pptx` i powiedz, czy masz PowerPointa do odtworzenia, czy chcesz robic w stylu marki.

Do trybu A (wierna kopia) raz uruchom zaleznosci:
```bash
bash ~/.claude/skills/slides-from-pptx/scripts/setup.sh
```
(Tryb B niczego nie wymaga.)

## Co dostarczasz w trybie A

1. Plik `.pptx` (z niego bierzemy prawdziwe assety i pozycje).
2. **Slajdy jako PNG wyeksportowane z PowerPointa** (`Plik > Eksportuj > PNG > Wszystkie slajdy`). To jest wzorzec do porownan.

Dlaczego Ty eksportujesz PNG, a nie my renderujemy: to **prawdziwy render PowerPointa, bez strat**. Gdyby wzorzec renderowala obca biblioteka, podstawi fonty i poprzesuwa elementy - i pomiar klamie. Twoj eksport = zlota prawda (no i nie musisz nic instalowac do renderowania).

## Jak rozwiazany jest problem "kiedy to jest wierne" (subiektywnosc)

- **Bramka = checklista 5/5**: teksty, kolory, assety, uklad, brak nakladek. Konkretne TAK/NIE, nie "9/10 na oko".
- **SSIM (porownanie pikseli, 0-1) = kompas, nie prog**: mowi ktora czesc poprawic, czy nie ma regresji i kiedy plateau.
- **Sufit SSIM:** kopie renderuje Chrome, wzorzec PowerPoint - inny antialiasing liter. Na gestym tekscie / siatce logo pelny SSIM plateauje ~0.7-0.85 NAWET gdy wizualnie jest 1:1. Dlatego checklista jest prawdziwa bramka.
- **Chcesz progu 0.9?** `score.sh ... --structure` mierzy UKLAD, nie piksele (znosi antialiasing) - tam `>= 0.9` ma sens.

## Sprawdzone na realnym decku

Metoda zwalidowana na trudnej, zlozonej prezentacji B2B (marka Activy, 16 slajdow):
- **Tryb A:** 7 slajdow odtworzonych z prawdziwych assetow, checklista 5/5 na kazdym.
- **Faza 3 + Tryb C:** z prezki zdestylowano design system (paleta z fill/text, Poppins ze skala typografii, marginesy/siatka, 6 powtarzalnych logo, 13 komponentow), a z niego zlozono **3 zupelnie nowe slajdy** - kazdy przechodzi var-lint (wszystkie `var()` rozwiazane) i jest on-brand.

Pelny worked example (destylat + 3 nowe slajdy + rendery) jest w [`examples/przyklad-destylacji/`](examples/przyklad-destylacji/). Pelny przepis siedzi w `SKILL.md`.

## Pliki

| Plik | Co |
| --- | --- |
| `SKILL.md` | Przewodnik (czyta go Claude Code) - trzy tryby krok po kroku. |
| `scripts/extract-assets.sh` | Wszystkie grafiki z .pptx do folderu (pptx to zip). |
| `scripts/dump-layout.py` | Dokladny uklad slajdow (pozycje %, tekst, font, kolor wypelnienia/obrysu, obraz) -> JSON. |
| `scripts/distill-ds.py` | Destyluje design system (paleta, fonty, skala, loga) z layoutow -> `_ds/tokens.json` + `_ds/design-system.md`. |
| `scripts/score.sh` + `shot.mjs` + `ssim.py` | Render slajdu + obiektywny SSIM vs wzorzec. |
| `scripts/setup.sh` | Instalacja zaleznosci trybu A. |
| `templates/brand-block.md` | Szablon "design.md mini" do wypelnienia (tryb B). |
| `templates/components.html` | Biblioteka komponentow marki (pigulka, karta, KPI, stopka) na zmiennych `:root` (tryb C). |

## Ograniczenia

- Slajdy sztywne 16:9 (jak prezentacja), na telefonie z pasami; do czytania na telefonie lepszy PDF.
- Tryb A wymaga `python-pptx`, Node + Playwright, scikit-image (instaluje `setup.sh`).
- Ilustracje/zdjecia z PowerPointa wchodza jako prawdziwe pliki (dlatego ekstrakcja); ksztalty wektorowe odtwarzane sa w CSS.

## Relacja do frontend-slides

To **dodatek** do oryginalnego `frontend-slides` (MIT, Zara Zhang), nie zamiennik. `frontend-slides` generuje deck; `slides-from-pptx` prowadzi, jak dopasowac go do Twojej prezentacji/marki i jak zmierzyc, czy odwzorowanie jest wierne.
