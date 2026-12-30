"""Monta la copertina piatta sul libro senza scritte che Linda tiene in mano.
Uso: python libro_in_mano.py linda-libro-bianco.jpg copertina.png uscita.png   (serve Pillow, numpy, scipy)
copertina.png: copertina.html a 720x930, scala 3 (dorso e fronte).
ANGOLI sono i quattro angoli del piatto nella foto (alto sx, alto dx, basso dx, basso sx): se cambia la foto, vanno rimisurati."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
ANGOLI = [(146.3, 324.7), (807.9, 329.8), (806.2, 1250.9), (155.7, 1253.7)]
MARCA = np.array([75., 28., 34.])           # bordeaux del brand
P = Image.open(sys.argv[1]).convert('RGB'); C = Image.open(sys.argv[2]).convert('RGB'); s = C.height / 930
# il libro della foto è un po' più largo del nostro: si rifila il margine sopra e sotto, così le lettere non si deformano
largo, alto = ANGOLI[1][0] - ANGOLI[0][0], ANGOLI[3][1] - ANGOLI[0][1]
taglio = (930 - 640 * alto / largo) / 2
C = C.crop((round(80 * s), round(taglio * s), C.width, round((930 - taglio) * s)))
def omografia(dst, src):
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; b += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(b, float))
k = 3                                       # si lavora più in grande, poi si riduce: bordi delle lettere puliti
x0, y0 = int(min(p[0] for p in ANGOLI)) - 8, int(min(p[1] for p in ANGOLI)) - 8
x1, y1 = int(max(p[0] for p in ANGOLI)) + 9, int(max(p[1] for p in ANGOLI)) + 9
M = omografia([((x - x0) * k, (y - y0) * k) for x, y in ANGOLI], [(0, 0), (C.width, 0), (C.width, C.height), (0, C.height)])
dim, fin = ((x1 - x0) * k, (y1 - y0) * k), (x1 - x0, y1 - y0)
arte = np.asarray(C.transform(dim, Image.PERSPECTIVE, M, Image.BICUBIC, fillcolor=tuple(int(v) for v in MARCA)).resize(fin, Image.LANCZOS), float)
dentro = np.asarray(Image.new('L', C.size, 255).transform(dim, Image.PERSPECTIVE, M, Image.NEAREST, fillcolor=0).resize(fin, Image.LANCZOS), float) / 255
foto = np.asarray(P, float).copy(); F = foto[y0:y1, x0:x1].copy()
lum = lambda a: a @ np.array([.299, .587, .114])
R, G, B = F[..., 0], F[..., 1], F[..., 2]
# dito: verde sopra il blu (sul bordeaux è il contrario). Si tengono solo le zone grandi della metà bassa, con un filo di sfumatura
pelle = nd.binary_opening((G > B + 5) & (R > 84), iterations=2); pelle[: pelle.shape[0] // 2] = False
et, n = nd.label(pelle); aree = nd.sum(pelle, et, range(1, n + 1)); pelle = np.isin(et, 1 + np.where(aree > 1500)[0])
pelle = nd.gaussian_filter(nd.binary_dilation(nd.binary_fill_holes(pelle), iterations=2).astype(float), .9)
piatto = (dentro > .99) & (pelle < .02)
BASE = np.median(F[piatto], axis=0); print('bordeaux nella foto', BASE.round())
r = np.clip(lum(F) / lum(BASE), .12, 1.6)   # luce, ombra del pollice e grana della copertina
scritta = np.clip((lum(arte) - 55) / 90, 0, 1)
r_scritta = nd.gaussian_filter(r * piatto, 9) / np.maximum(nd.gaussian_filter(piatto.astype(float), 9), .05)
r_scritta = .45 + .55 * r_scritta + .07 * (r - r_scritta)   # lettere pulite, con appena un po' di grana
nuovo = np.clip(arte * (r * (1 - scritta) + r_scritta * scritta)[..., None], 0, 250)
# sull'orlo non si dipinge dove la foto è chiara: il filo di luce del bordo resta quello vero
orlo = 1 - nd.binary_erosion(dentro > .5, iterations=5).astype(float)
a = (dentro * (1 - pelle) * (1 - orlo * np.clip((lum(F) - 95) / 40, 0, 1)))[..., None]
# il resto del libro (dorso, angoli) prende lo stesso bordeaux
bord = nd.gaussian_filter(((R - G > 20) & (R < 165) & (B >= G - 4) & (R - B > 8)).astype(float), .7)[..., None] * (1 - pelle)[..., None]
resto = F * (1 - bord) + F * (MARCA / BASE) * bord
foto[y0:y1, x0:x1] = nuovo * a + resto * (1 - a)
Image.fromarray(foto.clip(0, 255).round().astype('uint8')).save(sys.argv[3])
