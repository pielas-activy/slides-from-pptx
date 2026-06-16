# Przyklad: destylacja design systemu + nowe slajdy

Pelny efekt **Fazy 3 (Destyluj)** i **Trybu C (Nowy slajd)** na realnej prezce (marka Activy, deck B2B 16 slajdow; nazwa klienta usunieta).

## Co tu jest

| Plik | Co to |
| --- | --- |
| `tokens.json` | Maszynowy destylat z `distill-ds.py`: paleta (z fill/text/grad), fonty, skala typografii, uklad (marginesy), powtarzalne loga. |
| `design-system.md` | Czytelny, dopracowany design system: role kolorow, typografia, komponenty, `:root`, siatka/safe-area, manifest assetow, "jak instruowac AI". |
| `root.css` | Kanoniczny blok `:root` (zrodlo prawdy nazw tokenow) - ten sam w DS i w `templates/components.html`. |
| `slide-1.html` .. `slide-3.html` | Trzy **nowe** slajdy, ktorych NIE bylo w oryginale - zlozone wylacznie z design systemu (Tryb C). |
| `slide-1.png` .. `slide-3.png` | Rendery tych slajdow (Playwright, 1920x1080). |
| `assets/image7.png` | Logo Activy uzyte w stopkach (jedyny asset potrzebny tym slajdom). |

## Slajdy zrobione "z glowy" z design systemu

- **slide-1** - okladka "Jak to dziala w 3 krokach" (komponent `c-steps`, numery w `--brand`).
- **slide-2** - "Activy w liczbach", 4 karty KPI, kazda w innym akcencie palety (zielen / niebieski / pomarancz / fiolet).
- **slide-3** - CTA "Zacznij wyzwanie sportowe", pigulki kategorii (`c-pill`) + przycisk na tle `--brand`.

Kazdy slajd przechodzi var-lint: wszystkie uzyte `var(--x)` istnieja w `:root`. Zero hexow spoza palety, zero em-dash, font Poppins, tresc w safe-area.

## Jak to powstalo (skrot)

```
deck.pptx
  -> dump-layout.py   (uklad + kolory wypelnien -> layout-*.json)
  -> distill-ds.py    (paleta + fonty + skala + uklad + loga -> tokens.json + szkic)
  -> dopracowanie     (semantyczne role + komponenty -> design-system.md + components.html)
  -> Tryb C           (brief slajdu + design system -> slide-N.html)
```

To jest dokladnie to, przez co skill prowadzi uzytkownika. Podmien `:root` na swoja marke, a komponenty i slajdy przejma Twoj styl.
