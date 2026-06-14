# slides-from-pptx

Skill dla kursantow AI Builder Camp, ktory prowadzi przez **dostosowanie skilla [frontend-slides](https://github.com/zarazhangrui/frontend-slides) do Twojej wlasnej prezentacji**.

Glowny use case: **masz firmowy PowerPoint, nie lubisz w nim pracowac - robisz z niego wierny, edytowalny HTML**, ktory wyglada tak samo, a powstaje szybciej i moze miec zywe elementy.

## Dwa tryby

- **A. Wierna kopia PowerPointa** (najwazniejszy). Wyciaga prawdziwe grafiki z `.pptx`, odtwarza uklad i ksztalty, i iteruje porownujac screenshoty z Twoim wzorcem, az sie zgadza. Pętla "loop + goal" z obiektywna bramka.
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

Metoda zwalidowana na trudnej, zlozonej prezentacji (KIRCHHOFF Automotive x Activy): 3 slajdy odtworzone z prawdziwych assetow, checklista 5/5 na kazdym. Pelny przepis (ekstrakcja -> uklad -> montaz -> petla) siedzi w `SKILL.md`.

## Pliki

| Plik | Co |
| --- | --- |
| `SKILL.md` | Przewodnik (czyta go Claude Code) - oba tryby krok po kroku. |
| `scripts/extract-assets.sh` | Wszystkie grafiki z .pptx do folderu (pptx to zip). |
| `scripts/dump-layout.py` | Dokladny uklad slajdow (pozycje %, tekst, font, obraz) -> JSON. |
| `scripts/score.sh` + `shot.mjs` + `ssim.py` | Render slajdu + obiektywny SSIM vs wzorzec. |
| `scripts/setup.sh` | Instalacja zaleznosci trybu A. |
| `templates/brand-block.md` | Szablon "design.md mini" do wypelnienia (tryb B). |

## Ograniczenia

- Slajdy sztywne 16:9 (jak prezentacja), na telefonie z pasami; do czytania na telefonie lepszy PDF.
- Tryb A wymaga `python-pptx`, Node + Playwright, scikit-image (instaluje `setup.sh`).
- Ilustracje/zdjecia z PowerPointa wchodza jako prawdziwe pliki (dlatego ekstrakcja); ksztalty wektorowe odtwarzane sa w CSS.

## Relacja do frontend-slides

To **dodatek** do oryginalnego `frontend-slides` (MIT, Zara Zhang), nie zamiennik. `frontend-slides` generuje deck; `slides-from-pptx` prowadzi, jak dopasowac go do Twojej prezentacji/marki i jak zmierzyc, czy odwzorowanie jest wierne.
