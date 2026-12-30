# Landing del libro gratuito (Linda)

Pagina: `/pages/libro-linda`, template `page.oasi-libro-linda`, sezione `oasi-landing-libro`, stile `assets/oasi-lp-libro.css`.
Testi dal Google Doc "Promo Oasi Ormonale": scheda "Landing Libro Menopausa", poi "Landing v2 - Sostituzioni" (29/12/2026), che vale dove le due differiscono.

## Da compilare prima di mandare traffico

Personalizza > pagina "Libro Linda" > sezione "Oasi: landing libro".

| Impostazione | A cosa serve | Finché è vuota |
|---|---|---|
| Webhook GoHighLevel | Fa partire il workflow che registra il contatto e avvisa la specialista | Il modulo avvisa che non è attivo e non invia nulla |
| Foto, firma, copertina, libro aperto | Sostituiscono le immagini provvisorie | Restano quelle del tema |

Già compilati: ultimo giorno gratis (`2027-01-31`, fino alle 23:59 ora italiana; aggiorna tutti i testi con la data e il conto alla rovescia) e valore del libro (`39 €`, barrato).

## Comportamento

- **Titoli A, B, C**: quello in uso si sceglie nelle impostazioni. Negli annunci si può forzare con `?h=a`, `?h=b`, `?h=c`. La versione vista arriva al CRM nel campo `headline`.
- **Perché te lo regalo, A e B**: quello in uso si sceglie nelle impostazioni, per il test si forza con `?r=a` o `?r=b` (si può unire a `?h=`). Arriva al CRM nel campo `gift`.
- **Scadenza**: uguale per tutte. Nelle ultime 8 ore il testo diventa "Ancora gratis per N ore". Passata la data i bottoni si spengono e compare il testo a scadenza passata; chi ha già il modulo aperto può finire.
- **Barra in basso**: compare quando non c'è un altro bottone a vista.
- **Modulo**: nome, cognome, email e numero di telefono, tutti obbligatori, più la spunta sulla Privacy Policy. Il numero parte con il prefisso (+39 se manca). Sotto al telefono si può aggiungere una riga che spiega a cosa serve.
- **Dopo l'invio**: conferma nel pop-up, oppure reindirizzamento se è compilata "Pagina dopo l'invio" (i parametri UTM vengono portati avanti).

## Dati inviati al webhook (JSON)

`first_name`, `last_name`, `name`, `email`, `phone`, `phone_raw`, `source` (Landing Libro Menopausa), `funnel` (libro-linda), `variant` (linda), `headline` (a, b, c), `gift` (a, b), `privacy_consent`, `marketing_consent` (sempre `false`: il modulo non chiede il consenso alle offerte), `page_url`, `utm_*`, `fbclid`, `gclid`, `fbp`, `fbc`, `submitted_at`.

Eventi nel dataLayer, con `form_name: landing_libro`: `oo_form_open`, `oo_form_submit`, `oo_form_success`, `oo_form_error`. Per contare i contatti usare `oo_form_success`.

## Fondo pagina

Solo email, Privacy Policy, Cookie Policy e il disclaimer del sito. Il testo è una copia di quello del footer: se cambia lì, va aggiornato anche nelle impostazioni di questa sezione.

## Il libro in 3D

`oasi-libro-copertina.webp` è un vero render 3D, con ombra inclusa. Per rifarlo con la copertina definitiva (cartella `tools/landing-libro/`):

1. `copertina.html`: dorso e fronte piatti, da fotografare a 720x930 in scala 3. Con una copertina già pronta basta un PNG con le stesse proporzioni (dorso 80, fronte 640).
2. `libro_blender.py` (serve `pip install bpy`): si lancia due volte, normale e con `solo-libro` in fondo.
3. `libro_componi.py`: unisce libro e ombra e ritaglia. Se cambiano le misure stampate a video, aggiornare `.ol-libro` nel CSS.

Caricare un'immagine da "Copertina (mockup)" sostituisce il render ovunque: deve avere sfondo trasparente e proporzioni simili (980x1142).

Il libro aperto segue la stessa strada: `pagine.html` (le due pagine, a 1280x880 in scala 3), `libro_aperto_blender.py` due volte, `libro_componi.py` con `aperto` in fondo.

## Misure dei testi

Testo 20 px su telefono e 21 da 1000 px in su. Nessun testo sotto i 16 px, tranne il disclaimer (14). Tre impaginazioni: telefono, tablet (640-999), computer (da 1000). Nella prima schermata da telefono la foto di Linda si adatta all'altezza dello schermo per tenere il bottone a vista: se il titolo cambia numero di righe va ritoccato `--testi` in `.ol-hero`.

## Immagini provvisorie

- `oasi-libro-copertina.webp`, `oasi-libro-aperto.webp`: disegnate da noi, in attesa della copertina vera.
- `oasi-linda-foto.webp`, `oasi-linda-sorriso.webp`: fotogrammi dai video di Linda.
- `oasi-linda-braccia-conserte.webp`: scontorno di `oasi-host-linda.webp`.
- `oasi-firma-linda.svg`: firma provvisoria (font La Belle Aurore).

## Se una modifica non compare online

Il tema si aggiorna da GitHub, di solito in meno di un minuto. Se resta indietro, serve un nuovo commit che tocchi un file del tema (una modifica alla sola guida non basta), oppure si controlla il collegamento in Negozio online > Temi.

## Pagina di ringraziamento

Dopo l'invio il modulo porta a `/pages/typ-libro-linda` (template `page.oasi-typ-libro`, sezione `oasi-typ-libro`, non indicizzata). La guida non parte in automatico: la specialista contatta la persona e la invia. L'indirizzo si cambia nelle impostazioni della landing, campo "Pagina dopo l'invio".
