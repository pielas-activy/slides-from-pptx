#!/usr/bin/env python3
# ssim.py <render.png> <wzorzec.png> [--structure]
# Obiektywna miara zgodnosci dwoch obrazow (0..1, wyzej = lepiej).
# Domyslnie: 1280x720 + lekki blur (pixelowo-strukturalna).
# --structure: 640x360 + mocniejszy blur -> mierzy UKLAD, nie piksele.
#   Znosi cross-rendererowy antialiasing (PowerPoint vs Chrome), wiec progi typu 0.9 sa osiagalne.
import sys
from PIL import Image, ImageFilter
import numpy as np
from skimage.metrics import structural_similarity as ssim

struct = '--structure' in sys.argv
size = (640, 360) if struct else (1280, 720)
blur = 1.4 if struct else 0.6

def load(p):
    return np.asarray(Image.open(p).convert('RGB').resize(size).filter(ImageFilter.GaussianBlur(blur)))

print(f"{ssim(load(sys.argv[1]), load(sys.argv[2]), channel_axis=2):.3f}")
