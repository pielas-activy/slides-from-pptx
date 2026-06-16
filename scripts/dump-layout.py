#!/usr/bin/env python3
# dump-layout.py <prezentacja.pptx> [folder-wyjsciowy]
# Zrzuca DOKLADNY uklad kazdego slajdu do layout-N.json:
# dla kazdego elementu: pozycja x/y/w/h jako PROCENT slajdu, tekst, font, rozmiar (pt), kolor tekstu,
# KOLOR WYPELNIENIA / GRADIENT / OBRYS ksztaltu, oraz nazwa pliku obrazu (gdy element to grafika).
# To jest mapa do (a) wiernego zlozenia HTML i (b) destylacji design systemu (distill-ds.py).
import sys, json, os
from pptx import Presentation
from pptx.enum.dml import MSO_FILL_TYPE, MSO_COLOR_TYPE

PPTX = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else '.'
os.makedirs(OUT, exist_ok=True)
prs = Presentation(PPTX)
W, H = prs.slide_width, prs.slide_height
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'

def media(sh):
    try:
        for b in sh._element.iter(A + 'blip'):
            rid = b.get(R + 'embed')
            if rid:
                return sh.part.related_part(rid).partname.split('/')[-1]
    except Exception:
        return None
    return None

def pct(v, t):
    return None if v is None else round(v / t * 100, 2)

def hexof(c):
    """Bezpiecznie wyciagnij '#RRGGBB' z obiektu koloru. None gdy to kolor motywu (nie RGB) albo brak."""
    try:
        if c is not None and c.type == MSO_COLOR_TYPE.RGB:
            return '#' + str(c.rgb)
    except Exception:
        pass
    return None

def runinfo(sh):
    try:
        r = sh.text_frame.paragraphs[0].runs[0]
        col = hexof(r.font.color) if r.font.color is not None else None
        return (r.font.name, r.font.size.pt if r.font.size else None,
                col[1:] if col else None)  # tekst-kolor bez '#' (kompat ze starym formatem)
    except Exception:
        return (None, None, None)

def fillinfo(sh):
    """Kolor wypelnienia (solid), stopy gradientu, kolor obrysu. To jest zrodlo palety marki."""
    out = {}
    try:
        f = sh.fill
        t = f.type
        if t == MSO_FILL_TYPE.SOLID:
            h = hexof(f.fore_color)
            if h:
                out['fill'] = h
        elif t == MSO_FILL_TYPE.GRADIENT:
            stops = []
            try:
                for gs in f.gradient_stops:
                    h = hexof(gs.color)
                    if h:
                        stops.append(h)
            except Exception:
                pass
            if stops:
                out['grad'] = stops
    except Exception:
        pass
    try:
        ln = sh.line
        if ln.fill.type == MSO_FILL_TYPE.SOLID:
            h = hexof(ln.color)
            if h:
                out['line'] = h
    except Exception:
        pass
    return out

def walk(shapes, out, depth=0):
    # depth=0 -> element bezposrednio na slajdzie (pozycja w ukladzie slajdu).
    # depth>0 -> dziecko grupy; jego x/y sa WZGLEDEM grupy (PowerPoint chOff), nie slajdu,
    # wiec NIE uzywaj ich do liczenia marginesow/ukladu (tylko do tresci/kolorow).
    for sh in shapes:
        e = {'id': sh.shape_id, 'type': str(sh.shape_type).split(' ')[0], 'depth': depth,
             'x': pct(sh.left, W), 'y': pct(sh.top, H),
             'w': pct(sh.width, W), 'h': pct(sh.height, H), 'name': sh.name}
        if sh.has_text_frame and sh.text_frame.text.strip():
            e['text'] = sh.text_frame.text
            fn, sz, col = runinfo(sh)
            e['font'], e['pt'], e['color'] = fn, sz, col
        m = media(sh)
        if m:
            e['img'] = m
        e.update(fillinfo(sh))
        out.append(e)
        if sh.shape_type == 6:  # GROUP -> wejdz do srodka
            try:
                walk(sh.shapes, out, depth + 1)
            except Exception:
                pass

n = 0
for i, slide in enumerate(prs.slides):
    out = []
    walk(slide.shapes, out)
    data = {'slide': i + 1, 'slide_emu': [W, H], 'px_per_pt': round(1920 / (W / 914400 * 72), 4), 'elements': out}
    json.dump(data, open(f'{OUT}/layout-{i+1}.json', 'w'), ensure_ascii=False, indent=0)
    n += 1
print(f"Zapisane: layout-1.json .. layout-{n}.json ({n} slajdow) w {OUT}")
print("Wskazowka: px = pt * px_per_pt (slajd mapowany na 1920px szerokosci).")
print("Nowe pola na elemencie: fill (#hex), grad ([#hex,...]), line (#hex) - paleta marki dla distill-ds.py.")
