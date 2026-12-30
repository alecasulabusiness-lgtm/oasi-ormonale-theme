"""Scontorna Linda con il libro in mano e prepara l'immagine per la pagina.
Uso: python scontorna.py foto-con-copertina.png uscita.webp modello.onnx [alfa.png]
Serve Pillow, numpy, pymatting, onnxruntime e il modello BiRefNet "portrait" (file .onnx, licenza MIT).
Con alfa.png (maschera già calcolata) il modello non serve: al suo posto si scrive un trattino."""
import sys, os, numpy as np
from PIL import Image, ImageDraw
from pymatting import estimate_foreground_ml
ALTO = 1600                                                       # altezza di lavoro
RITAGLIO = (92, 118, 1408, 1600)                                  # x0, y0, x1, y1 a quell'altezza
SPORCO = [(400, 882.6), (434.5, 882.6), (427, 897), (420, 913), (416, 920), (404, 920)]   # sfondo rimasto tra mano e camice
im = Image.open(sys.argv[1]).convert('RGB'); alfa = sys.argv[4] if len(sys.argv) > 4 else ''
if alfa and os.path.exists(alfa): a = Image.open(alfa).convert('L')
else:
    import onnxruntime as ort
    s = ort.InferenceSession(sys.argv[3], providers=['CPUExecutionProvider'])
    x = (np.asarray(im.resize((1024, 1024), Image.LANCZOS), np.float32) / 255 - [.485, .456, .406]) / [.229, .224, .225]
    y = s.run(None, {s.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[-1][0, 0]
    y = 1 / (1 + np.exp(-y)) if y.min() < 0 or y.max() > 1 else y
    a = Image.fromarray(((y - y.min()) / (y.max() - y.min()) * 255).round().astype('uint8')).resize(im.size, Image.LANCZOS)
    if alfa: a.save(alfa)
w = round(im.width * ALTO / im.height)
im = im.resize((w, ALTO), Image.LANCZOS); a = np.clip((np.asarray(a.resize((w, ALTO), Image.LANCZOS), float) / 255 - .03) / .94, 0, 1)
via = Image.new('L', (w * 4, ALTO * 4)); ImageDraw.Draw(via).polygon([(x * 4, y * 4) for x, y in SPORCO], fill=255)
a = a * (1 - np.asarray(via.resize((w, ALTO), Image.LANCZOS), float) / 255)
colore = estimate_foreground_ml(np.asarray(im, float) / 255, a)   # toglie il grigio dello sfondo dai capelli
fuori = Image.fromarray((np.dstack([colore, a]).clip(0, 1) * 255).round().astype('uint8'), 'RGBA').crop(RITAGLIO)
piccola = fuori.resize((900, round(fuori.height * 900 / fuori.width)), Image.LANCZOS); nome = os.path.splitext(sys.argv[2])[0] + '-900.webp'   # per i telefoni
for f, i, q, qa in ((sys.argv[2], fuori, 78, 85), (nome, piccola, 80, 90)): i.save(f, quality=q, method=6, alpha_quality=qa); print(f, i.size, os.path.getsize(f))
