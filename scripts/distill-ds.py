#!/usr/bin/env python3
# distill-ds.py <folder-z-layoutami> [folder-wyjsciowy]
# DESTYLUJE design system z prezentacji: czyta wszystkie layout-*.json (z dump-layout.py)
# i agreguje palete kolorow, fonty, skale typografii i powtarzalne assety (= loga marki).
# Wynik: _ds/tokens.json (maszynowe) + _ds/design-system.md (szkic dla agenta do dopracowania).
# Deterministyczne, zero zaleznosci poza stdlib. To jest "twarda" warstwa - semantyke
# (ktory kolor = akcent, ktory rozmiar = tytul) agent dopracowuje czytajac slajdy + tokens.json.
import sys, json, os, glob, re
from collections import Counter, defaultdict

SRC = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = sys.argv[2] if len(sys.argv) > 2 else SRC
DS = os.path.join(OUT, '_ds')
os.makedirs(DS, exist_ok=True)

files = sorted(glob.glob(os.path.join(SRC, 'layout-*.json')),
               key=lambda p: int(re.search(r'layout-(\d+)', p).group(1)))
if not files:
    print(f"BLAD: brak layout-*.json w {SRC}. Najpierw: python3 dump-layout.py prezka.pptx {SRC}")
    sys.exit(1)

layouts = [json.load(open(f, encoding='utf-8')) for f in files]
ppp = layouts[0].get('px_per_pt', 1.3333)

# ---------- helpers ----------
def norm_hex(h):
    if not h:
        return None
    h = h.strip().upper()
    if not h.startswith('#'):
        h = '#' + h
    return h if re.fullmatch(r'#[0-9A-F]{6}', h) else None

def rgb(h):
    return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

def classify(h):
    r, g, b = rgb(h)
    mx, mn = max(r, g, b), min(r, g, b)
    if mn > 236:  return 'white'
    if mx < 36:   return 'black'
    if mx - mn <= 18:  return 'gray'
    return 'chromatic'

WEIGHTS = [('extra bold', 800), ('extrabold', 800), ('black', 900), ('heavy', 900),
           ('semi-bold', 600), ('semibold', 600), ('demibold', 600),
           ('medium', 500), ('bold', 700), ('light', 300), ('thin', 100),
           ('regular', 400), ('normal', 400)]
def split_font(name):
    if not name:
        return (None, 400, 'Regular')
    low = name.lower()
    fam, w, label = name, 400, 'Regular'
    for key, num in WEIGHTS:
        if key in low:
            fam = re.sub(key, '', low, flags=re.I)
            fam = re.sub(r'[\s\-]+', ' ', fam).strip().title()
            w, label = num, key.title()
            break
    fam = fam or name
    return (fam.strip().title() if fam else name, w, label)

def role_for(px):
    if px >= 64: return 'display'
    if px >= 44: return 'h1'
    if px >= 32: return 'h2'
    if px >= 24: return 'body-lg'
    if px >= 18: return 'body'
    return 'caption'

# ---------- aggregate ----------
col_count = Counter(); col_src = defaultdict(set)
font_fam = Counter(); fam_weights = defaultdict(set); fam_for_text = Counter()
size_count = Counter(); size_sample = {}; size_color = {}
asset_slides = defaultdict(set); asset_count = Counter()
lefts = []; rights = []; tops = []; bottoms = []; title_y = []; title_x = []; two_col = 0

def add_color(h, src):
    h = norm_hex(h)
    if h:
        col_count[h] += 1
        col_src[h].add(src)

def med(xs):
    xs = sorted(x for x in xs if x is not None)
    return round(xs[len(xs) // 2], 1) if xs else None

for L in layouts:
    sn = L['slide']
    seen_img = set()
    boxes = []          # (x, y, w, h) realnych elementow tresci do liczenia marginesow
    biggest = None      # najwiekszy tekst na slajdzie = tytul
    for e in L['elements']:
        add_color(e.get('fill'), 'fill')
        add_color(e.get('line'), 'line')
        for g in (e.get('grad') or []):
            add_color(g, 'grad')
        if e.get('text'):
            add_color(e.get('color'), 'text')
            fam, w, label = split_font(e.get('font'))
            if fam:
                font_fam[fam] += 1; fam_weights[fam].add((w, label)); fam_for_text[fam] += 1
            pt = e.get('pt')
            if pt:
                px = round(pt * ppp)
                size_count[px] += 1
                if px not in size_sample:
                    txt = ' '.join(e['text'].split())
                    size_sample[px] = (txt[:48] + ('...' if len(txt) > 48 else ''))
                    size_color[px] = norm_hex(e.get('color'))
                if e.get('depth', 0) == 0 and (biggest is None or pt > biggest[0]):
                    biggest = (pt, e.get('x'), e.get('y'))
        img = e.get('img')
        if img and img not in seen_img:
            seen_img.add(img)
            asset_slides[img].add(sn); asset_count[img] += 1
        # bbox do liczenia marginesow: TYLKO elementy slajdowe (depth 0; dzieci grup maja
        # wspolrzedne wzgledem grupy), tresc (tekst/grafika), bez pelnoekranowych teł.
        x, y, w, h = e.get('x'), e.get('y'), e.get('w'), e.get('h')
        if (e.get('depth', 0) == 0 and None not in (x, y, w, h) and (e.get('text') or img)
                and 0 <= x <= 100 and 3 <= w < 95 and 1.5 <= h < 88):
            boxes.append((x, y, w, h))
    if boxes:
        lefts.append(min(b[0] for b in boxes))
        rights.append(max(b[0] + b[2] for b in boxes))
        tops.append(min(b[1] for b in boxes))
        bottoms.append(max(b[1] + b[3] for b in boxes))
        # 2 kolumny: cos zaczyna sie w prawej polowie (>52%) ORAZ cos siedzi w lewej (<45%)
        if any(b[0] > 52 for b in boxes) and any(b[0] < 45 for b in boxes):
            two_col += 1
    if biggest:
        title_y.append(biggest[2]); title_x.append(biggest[1])

# ---------- shape outputs ----------
colors = []
for h, c in col_count.most_common():
    colors.append({'hex': h, 'count': c, 'sources': sorted(col_src[h]), 'kind': classify(h)})

chromatic = [c for c in colors if c['kind'] == 'chromatic']
inks = [c for c in colors if c['kind'] in ('black', 'gray')]
papers = [c for c in colors if c['kind'] == 'white']

palette = {}
if chromatic:
    palette['primary'] = chromatic[0]['hex']
    for i, c in enumerate(chromatic[1:5], start=1):
        palette[f'accent-{i}'] = c['hex']
palette['ink'] = (inks[0]['hex'] if inks else '#222222')
palette['paper'] = (papers[0]['hex'] if papers else '#FFFFFF')

fonts = []
for fam, c in font_fam.most_common():
    ws = sorted(fam_weights[fam])
    fonts.append({'family': fam, 'count': c,
                  'weights': [{'num': w, 'label': lbl} for w, lbl in ws]})

scale = []
for px, c in sorted(size_count.items(), key=lambda x: -x[0]):
    scale.append({'px': px, 'pt': round(px / ppp, 1), 'role': role_for(px),
                  'count': c, 'color': size_color.get(px), 'sample': size_sample.get(px, '')})

assets_recurring = [{'img': k, 'slides': sorted(asset_slides[k]), 'on_slides': len(asset_slides[k])}
                    for k, _ in asset_count.most_common() if len(asset_slides[k]) >= 2]
assets_all = [{'img': k, 'on_slides': len(asset_slides[k])} for k, _ in asset_count.most_common()]

# ---------- uklad / safe-area (z pozycji elementow) ----------
m_left = med(lefts)
m_right = (round(100 - med(rights), 1) if rights else None)
m_top = med(tops)
m_bottom = (round(100 - med(bottoms), 1) if bottoms else None)
layout = {
    'margin_left_pct': m_left, 'margin_right_pct': m_right,
    'margin_top_pct': m_top, 'margin_bottom_pct': m_bottom,
    'margin_left_px': (round(m_left / 100 * 1920) if m_left is not None else None),
    'margin_top_px': (round(m_top / 100 * 1080) if m_top is not None else None),
    'title_y_pct': med(title_y), 'title_x_pct': med(title_x),
    'two_column_slides': two_col, 'total_slides': len(layouts),
    'note': 'Marginesy = mediana skrajnych pozycji elementow tresci. Trzymaj tresc w tej safe-area.'
}

tokens = {
    'source': {'slides': len(layouts), 'folder': os.path.abspath(SRC), 'px_per_pt': ppp},
    'palette_suggested': palette,
    'colors': colors,
    'fonts': fonts,
    'type_scale': scale,
    'layout': layout,
    'assets': {'recurring': assets_recurring, 'all': assets_all},
    'note': 'palette_suggested = heurystyka (najczestszy chromatyczny = primary). '
            'Agent: potwierdz role patrzac na slajdy/wzorce PNG i nazwij semantycznie.'
}
json.dump(tokens, open(os.path.join(DS, 'tokens.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)

# ---------- design-system.md (szkic) ----------
def primary_text_font():
    return (fam_for_text.most_common(1)[0][0] if fam_for_text else (fonts[0]['family'] if fonts else 'Inter'))

pf = primary_text_font()
disp = next((s for s in scale if s['role'] == 'display'), scale[0] if scale else None)
body = next((s for s in scale if s['role'] == 'body'), None) or \
       next((s for s in scale if s['role'] in ('body-lg', 'caption')), None)

root_lines = []
if palette.get('primary'):
    root_lines.append(f"  --brand: {palette['primary']};        /* dominujacy kolor marki */")
i = 1
for k, v in palette.items():
    if k.startswith('accent'):
        root_lines.append(f"  --accent-{i}: {v};")
        i += 1
root_lines.append(f"  --ink: {palette['ink']};          /* glowny kolor tekstu */")
root_lines.append(f"  --paper: {palette['paper']};       /* tlo slajdu */")
root_lines.append(f"  --font-display: '{pf}', sans-serif;")
root_lines.append(f"  --font-body: '{pf}', sans-serif;")
if disp: root_lines.append(f"  --fs-display: {disp['px']}px;")
if body: root_lines.append(f"  --fs-body: {body['px']}px;")

md = []
md.append(f"# Design system (destylat z {len(layouts)} slajdow)\n")
md.append("> Szkic wygenerowany przez `distill-ds.py` z TWOJEJ prezentacji. "
          "To jest punkt startowy: liczby sa prawdziwe (wyciagniete z plikow), "
          "ale **role sa zgadniete** - przejrzyj i popraw nazwy/przeznaczenie patrzac na slajdy.\n")

md.append("## Paleta (proponowane role)\n")
md.append("| rola | hex |")
md.append("|---|---|")
for k, v in palette.items():
    md.append(f"| {k} | `{v}` |")
md.append("\n### Wszystkie kolory (wg czestosci)\n")
md.append("| hex | ile razy | zrodlo | typ |")
md.append("|---|---|---|---|")
for c in colors[:20]:
    md.append(f"| `{c['hex']}` | {c['count']}x | {', '.join(c['sources'])} | {c['kind']} |")

md.append("\n## Typografia\n")
md.append(f"**Glowny font tekstu:** `{pf}`\n")
md.append("| font | wystapienia | wagi |")
md.append("|---|---|---|")
for f in fonts:
    ws = ', '.join(f"{w['label']}({w['num']})" for w in f['weights']) or 'Regular(400)'
    md.append(f"| {f['family']} | {f['count']}x | {ws} |")

md.append("\n### Skala rozmiarow (px = pt * px_per_pt, slajd = 1920px)\n")
md.append("| rola | px | pt | ile razy | przyklad |")
md.append("|---|---|---|---|---|")
for s in scale:
    md.append(f"| {s['role']} | {s['px']} | {s['pt']} | {s['count']}x | {s['sample']} |")

md.append("\n## Powtarzalne assety (= loga / stale elementy marki)\n")
if assets_recurring:
    md.append("| plik | na ilu slajdach |")
    md.append("|---|---|")
    for a in assets_recurring:
        md.append(f"| `{a['img']}` | {a['on_slides']} |")
else:
    md.append("_Brak grafik powtarzajacych sie na >=2 slajdach (albo prezka 1-slajdowa)._")

md.append("\n## Uklad / safe-area (z pozycji elementow)\n")
md.append("Mediana skrajnych pozycji tresci na slajdach - trzymaj nowe slajdy w tych marginesach:\n")
md.append("| margines | % slajdu | px (na 1920x1080) |")
md.append("|---|---|---|")
md.append(f"| lewy | {m_left} | {layout['margin_left_px']} |")
md.append(f"| prawy | {m_right} | - |")
md.append(f"| gorny | {m_top} | {layout['margin_top_px']} |")
md.append(f"| dolny | {m_bottom} | - |")
md.append(f"\nTytul (najwiekszy tekst) zwykle startuje ok. **x={layout['title_x_pct']}%, y={layout['title_y_pct']}%**. "
          f"Ukladow 2-kolumnowych (tresc lewo / wizual prawo): **{two_col} z {len(layouts)}** slajdow.\n")

md.append("\n## Gotowy blok `:root` (wklej do kazdego nowego slajdu HTML)\n")
md.append("```css\n:root{\n" + "\n".join(root_lines) + "\n}\n```\n")

md.append("## Jak uzywac (Tryb C: nowy slajd)\n")
md.append("1. Wklej blok `:root` powyzej do nowego pliku HTML (stage 1920x1080 z frontend-slides).\n"
          "2. Skladaj slajd z **komponentow** z `templates/components.html` (pigulka, karta, sekcja, stopka), "
          "uzywajac zmiennych `var(--brand)` itd.\n"
          "3. Loga / stale grafiki bierz z `assets/` (lista powyzej).\n"
          "4. Powiedz agentowi CO ma byc na slajdzie - on uzyje TYCH tokenow, nie generycznych.\n")

open(os.path.join(DS, 'design-system.md'), 'w', encoding='utf-8').write("\n".join(md))

# ---------- konsola ----------
print(f"Zdestylowano z {len(layouts)} slajdow -> {DS}/")
print(f"  tokens.json + design-system.md")
print(f"  Paleta: " + ', '.join(f"{k}={v}" for k, v in palette.items()))
print(f"  Font tekstu: {pf}  |  rozmiarow w skali: {len(scale)}  |  kolorow: {len(colors)}")
print(f"  Powtarzalne assety (loga): {len(assets_recurring)}")
