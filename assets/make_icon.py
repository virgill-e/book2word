"""Génère l'icône de l'app : livre ouvert devant un soleil levant (ASBL La Lumière).

Usage (depuis la racine du projet) : python assets/make_icon.py
Produit dans assets/ : icon.png (1024 px), icon.icns (macOS), icon.ico (Windows), et
book2word/static/favicon.png (onglet du navigateur + en-tête de l'interface web) et
docs/images/logo.png (en-tête du README).
Les fichiers générés sont versionnés : la build n'a pas besoin de relancer ce script.

Peu de formes, volontairement : ni rayons ni lignes de texte, illisibles à 16-32 px.
Toutes les coordonnées sont exprimées sur un gabarit de 1024 x 1024.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

S = 4  # sur-échantillonnage pour l'anticrénelage
W = 1024 * S
CX = 512
HERE = os.path.dirname(os.path.abspath(__file__))

GREEN_TOP, GREEN_BOTTOM = (41, 118, 97), (15, 54, 44)
SUN_TOP, SUN_BOTTOM = (255, 226, 128), (247, 181, 38)
COVER = (245, 184, 48)
PAGE, PAGE_SHADE = (255, 255, 255), (205, 221, 213)
SPINE = (14, 50, 41)
SHADOW = (5, 28, 22)


def bezier(p0, p1, p2, p3, n=60):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.array(p, float) for p in (p0, p1, p2, p3))
    return ((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t**2 * p2 + t**3 * p3).tolist()


def polygon(points, rounding=0):
    """Masque d'un polygone ; `rounding` arrondit les angles (flou puis seuil)."""
    mask = Image.new("L", (W, W))
    ImageDraw.Draw(mask).polygon([(x * S, y * S) for x, y in points], fill=255)
    if rounding:
        mask = mask.filter(ImageFilter.GaussianBlur(rounding * S)).point(lambda v: 255 if v > 127 else 0)
    return mask


def disc(x, y, r):
    mask = Image.new("L", (W, W))
    ImageDraw.Draw(mask).ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    return mask


def squircle(half=412, n=5):
    """Fond à courbure continue (gabarit macOS : 824 px utiles sur 1024)."""
    t = np.linspace(0, 2 * np.pi, 1440)
    x, y = (CX + half * np.sign(v) * np.abs(v) ** (2 / n) for v in (np.cos(t), np.sin(t)))
    return polygon(list(zip(x, y)))


def gradient(start, end, a, b, horizontal=False):
    """Dégradé linéaire de `start` (coordonnée a) à `end` (coordonnée b)."""
    t = np.clip((np.arange(W) / S - a) / (b - a), 0, 1)[:, None]
    line = (np.array(start) * (1 - t) + np.array(end) * t).round().astype("uint8")
    strip = Image.fromarray(line[None] if horizontal else line[:, None], "RGB")
    return strip.resize((W, W), Image.NEAREST)


def paint(img, mask, fill, opacity=1.0, clip=None):
    if clip is not None:
        mask = Image.composite(mask, Image.new("L", (W, W)), clip)
    if opacity < 1:
        mask = mask.point(lambda v: int(v * opacity))
    layer = (fill if isinstance(fill, Image.Image) else Image.new("RGB", (W, W), fill)).convert("RGBA")
    layer.putalpha(mask)
    img.alpha_composite(layer)


def page(sign, dy=0, top=528, bottom=782, width=322, lift=66, gap=8):
    """Une page du livre : sign=1 à droite, sign=-1 à gauche. `gap` : demi-largeur du dos."""
    x0, x1 = gap, width
    pts = (
        bezier((x0, top), (x0 + 66, top - lift), (x0 + 186, top - lift - 15), (x1, top - lift + 24))
        + bezier((x1, bottom - lift + 24), (x0 + 186, bottom - lift - 15), (x0 + 66, bottom - lift), (x0, bottom))
    )
    return [(CX + sign * x, y + dy) for x, y in pts]


def draw_icon():
    img = Image.new("RGBA", (W, W))
    background = squircle()
    paint(img, background, gradient(GREEN_TOP, GREEN_BOTTOM, 100, 924))

    # Lumière : deux anneaux francs plutôt qu'un halo flou, qui virait au kaki sur le vert.
    for radius, opacity in ((318, 0.07), (238, 0.10)):
        paint(img, disc(CX, 440, radius), (255, 246, 214), opacity, background)
    paint(img, disc(CX, 440, 164), gradient(SUN_TOP, SUN_BOTTOM, 276, 604))

    for sign in (-1, 1):
        shadow = polygon(page(sign, dy=36), 9).filter(ImageFilter.GaussianBlur(18 * S))
        paint(img, shadow, SHADOW, 0.45, background)
    # Dos : masque le bas du soleil, qui apparaîtrait sinon coupé net entre les deux pages.
    paint(img, polygon([(CX - 12, 548), (CX + 12, 548), (CX + 12, 790), (CX - 12, 790)]), SPINE)
    for sign in (-1, 1):
        paint(img, polygon(page(sign, dy=28), 9), COVER)
        # Ombre légère vers le dos : donne le volume des pages sans trait de séparation.
        paint(img, polygon(page(sign), 9), gradient(PAGE_SHADE, PAGE, CX, CX + sign * 110, horizontal=True))
    return img.resize((1024, 1024), Image.LANCZOS)


def main():
    img = draw_icon()
    img.save(os.path.join(HERE, "icon.png"))
    img.save(os.path.join(HERE, "icon.icns"))
    # Windows et navigateur n'ont pas la marge du gabarit macOS : l'icône occupe toute la surface.
    full = img.crop((96, 96, 928, 928))
    full.resize((256, 256), Image.LANCZOS).save(
        os.path.join(HERE, "icon.ico"),
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )
    full.resize((192, 192), Image.LANCZOS).save(os.path.join(HERE, "..", "book2word", "static", "favicon.png"))
    full.resize((512, 512), Image.LANCZOS).save(os.path.join(HERE, "..", "docs", "images", "logo.png"))


if __name__ == "__main__":
    main()
