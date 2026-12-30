"""Unisce libro e ombra: ombra color bordeaux scuro, che sfuma prima dei bordi, e ritaglio.
Uso: python libro_componi.py r-solo.png r-ombra.png uscita.webp [aperto]   (serve Pillow e numpy)
"aperto" è per il libro aperto visto dall'alto: l'ombra resta tutta attorno.
Toglie anche il velo grigio del riflesso: la correzione è tarata sul bordeaux, con una copertina di un altro colore va rimisurata o tolta."""
import sys, numpy as np
from PIL import Image
solo = Image.open(sys.argv[1]).convert('RGBA'); omb = Image.open(sys.argv[2]).convert('RGBA')
x0, y0, x1, y1 = solo.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
bw, bh = x1 - x0, y1 - y0
H, W = solo.height, solo.width
yy, xx = np.mgrid[0:H, 0:W].astype(float)
def liscio(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
aperto = len(sys.argv) > 4
sinistra, destra, sotto = (.05, .09, .09) if aperto else (.16, .46, .13)     # margini dell'ombra, in frazioni del libro
f = liscio((xx - (x0 - sinistra * bw)) / (sinistra * bw)) * liscio(((x1 + destra * bw) - xx) / (destra * bw * .9))
f *= liscio(((y1 + sotto * bh) - yy) / (sotto * bh * .8)) * (liscio((yy - (y0 - .02 * bh)) / (.12 * bh)) if aperto else liscio((yy - (y0 + .42 * bh)) / (.30 * bh)))
a_o = np.asarray(omb.getchannel('A'), float) / 255; a_l = np.asarray(solo.getchannel('A'), float) / 255
ombra = np.clip(a_o * f * .82, 0, 1)
rgb = np.asarray(solo.convert('RGB'), float); tinta = np.array([52, 20, 25], float)
if not aperto:                                                               # toglie il velo grigio del riflesso: il bordeaux torna quello del brand
    velo = np.array([0, 11, 9], float); rgb = np.clip(rgb - velo, 0, None) * 255 / (255 - velo)
A = a_l + ombra * (1 - a_l)
C = (rgb * a_l[..., None] + tinta * (ombra * (1 - a_l))[..., None]) / np.maximum(A, 1e-6)[..., None]
out = Image.fromarray(np.dstack([C, A * 255]).clip(0, 255).astype('uint8'), 'RGBA')
box = (max(0, int(x0 - sinistra * bw)), max(0, y0 - 6), min(W, int(x1 + destra * bw)), min(H, int(y1 + sotto * bh)))
out = out.crop(box); print('ritaglio', out.size, 'libro', [round(v, 4) for v in ((x0 - box[0]) / out.width, (y0 - box[1]) / out.height, bw / out.width, bh / out.height)])
out.save(sys.argv[3], quality=88, method=6)
