#!/usr/bin/env python3
"""Genera la landing "Protocollo menopausa" per il tema.

Uso (dalla cartella tools/landing-menopausa, dopo `npm install`):
    python3 build.py

Legge  section.tpl.liquid (markup, con le icone come <i class="ph-... ph-nome">), custom.css, tailwind.config.js
Scrive ../../sections/oasi-landing-menopausa.liquid   (markup con le icone come SVG incorporati)
       ../../assets/oasi-lp-menopausa.css             (utility Tailwind usate + stile personalizzato, minificato)
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
CORE = HERE / 'node_modules' / '@phosphor-icons' / 'core' / 'assets'
SECTION_OUT = REPO / 'sections' / 'oasi-landing-menopausa.liquid'
CSS_OUT = REPO / 'assets' / 'oasi-lp-menopausa.css'

# Icone usate solo dal JavaScript (non compaiono come <i> nel markup).
EXTRA_ICONS = [('bold', 'spinner')]

WEIGHTS = {'ph': 'regular', 'ph-fill': 'fill', 'ph-bold': 'bold', 'ph-light': 'light'}
ICON_TAG = re.compile(r'<i class="(ph(?:-fill|-bold|-light)?) (ph-[a-z0-9-]+)([^"]*)"></i>')


def svg_inner(weight, name):
    suffix = '' if weight == 'regular' else '-' + weight
    path = CORE / weight / f'{name}{suffix}.svg'
    if not path.exists():
        sys.exit(f'icona mancante: {path}')
    raw = path.read_text(encoding='utf-8')
    m = re.search(r'<svg[^>]*>(.*)</svg>', raw, re.S)
    return re.sub(r'\s+', ' ', m.group(1)).strip()


def main():
    tpl = (HERE / 'section.tpl.liquid').read_text(encoding='utf-8')
    used = {}

    def repl(m):
        weight = WEIGHTS[m.group(1)]
        name = m.group(2)[3:]
        used[(weight, name)] = True
        extra = m.group(3).strip()
        cls = ('ph-svg ' + extra).strip()
        return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#ph-{weight}-{name}"></use></svg>'

    body = ICON_TAG.sub(repl, tpl)
    for key in EXTRA_ICONS:
        used[key] = True
    if '<i class="ph' in body:
        sys.exit('icone Phosphor non convertite: ' + ', '.join(re.findall(r'<i class="ph[^"]*"', body)[:5]))

    symbols = ''.join(
        f'<symbol id="ph-{w}-{n}" viewBox="0 0 256 256">{svg_inner(w, n)}</symbol>' for (w, n) in sorted(used)
    )
    sprite = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">{symbols}</svg>'
    if '<!--SPRITE-->' not in body:
        sys.exit('segnaposto <!--SPRITE--> mancante')
    body = body.replace('<!--SPRITE-->', sprite)
    SECTION_OUT.write_text(body, encoding='utf-8')

    css_in = HERE / '_input.css'
    css_in.write_text('@tailwind base;\n@tailwind components;\n@tailwind utilities;\n' + (HERE / 'custom.css').read_text(encoding='utf-8'), encoding='utf-8')
    subprocess.run(
        [str(HERE / 'node_modules' / '.bin' / 'tailwindcss'), '-c', str(HERE / 'tailwind.config.js'), '-i', str(css_in), '-o', str(CSS_OUT), '--minify'],
        check=True, cwd=str(HERE),
    )
    css_in.unlink()
    print(f'icone: {len(used)}  sezione: {SECTION_OUT.stat().st_size // 1024} KB  css: {CSS_OUT.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main()
