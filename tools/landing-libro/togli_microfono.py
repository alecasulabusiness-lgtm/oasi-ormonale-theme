"""Toglie il microfono a clip dalla felpa di Linda: riempie la zona con i colori che ha intorno e ci rimette la trama del tessuto.
Uso: python togli_microfono.py foto.webp uscita.webp x0 y0 x1 y1   (rettangolo da coprire, ombra compresa; serve Pillow, numpy, scipy)
Usato con: oasi-linda-sorriso.webp 346 592 421 656   e   oasi-linda-foto.webp 358 602 428 663"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve
im = Image.open(sys.argv[1]); alfa = im.getchannel('A') if im.mode == 'RGBA' else None
A = np.asarray(im.convert('RGB'), float); x0, y0, x1, y1 = map(int, sys.argv[3:7])
m = 24; X0, Y0 = x0 - m, y0 - m; Z = A[Y0:y1 + m, X0:x1 + m].copy(); h, w = Z.shape[:2]
yy, xx = np.mgrid[0:h, 0:w]; r = 12                                    # rettangolo con gli angoli tondi
dx = np.maximum(np.maximum(m + r - xx, xx - (w - m - 1 - r)), 0); dy = np.maximum(np.maximum(m + r - yy, yy - (h - m - 1 - r)), 0)
buco = np.hypot(dx, dy) <= r
liscio = np.stack([nd.gaussian_filter(Z[..., c], 1.6) for c in range(3)], -1)   # bordo senza rumore, altrimenti lascia righe
n = np.full((h, w), -1); n[buco] = np.arange(buco.sum()); N = int(buco.sum())
M = lil_matrix((N, N)); b = np.zeros((N, 3))
for y, x in zip(*np.where(buco)):
    i = n[y, x]; M[i, i] = 4
    for v, u in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
        if buco[v, u]: M[i, n[v, u]] = -1
        else: b[i] += liscio[v, u]
M = csr_matrix(M); pieno = Z.copy(); pieno[buco] = np.stack([spsolve(M, b[:, c]) for c in range(3)], -1)
# trama: la grana della felpa subito sotto
giu = A[y1 + 14:y1 + 14 + h, X0:X0 + w]; grana = giu - np.stack([nd.gaussian_filter(giu[..., c], 2.2) for c in range(3)], -1)
pieno = np.where(buco[..., None], pieno + np.clip(grana, -5, 5), Z)
s = nd.gaussian_filter(nd.binary_erosion(buco, iterations=2).astype(float), 1.6)[..., None]
A[Y0:y1 + m, X0:x1 + m] = pieno * s + Z * (1 - s)
fuori = Image.fromarray(A.clip(0, 255).round().astype('uint8'))
if alfa: fuori.putalpha(alfa)
fuori.save(sys.argv[2], quality=92, method=6, alpha_quality=100, exact=False)
