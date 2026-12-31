# Landing del libro gratuito (Linda)

Pagina: `/pages/libro-linda`, template `page.oasi-libro-linda`, sezione `oasi-landing-libro`, stile `assets/oasi-lp-libro.css`.
Testi dal Google Doc "Promo Oasi Ormonale": scheda "Landing Libro Menopausa", poi "Landing v2 - Sostituzioni" (29/12/2026), che vale dove le due differiscono.

## Da compilare prima di mandare traffico

Personalizza > pagina "Libro Linda" > sezione "Oasi: landing libro".

| Impostazione | A cosa serve | Finché è vuota |
|---|---|---|
| Webhook GoHighLevel | Fa partire il workflow che registra il contatto e avvisa la specialista | Dopo il modulo si apre WhatsApp con la richiesta già scritta. In GHL non arriva niente |
| Foto, firma, copertina, libro aperto | Sostituiscono le immagini provvisorie | Restano quelle del tema |

Il webhook del libro è inserito dal 30/12/2026 ed è solo di questa pagina. Per abbinare i campi, il workflow in GHL ha bisogno di una prima richiesta di esempio.

Già compilati: ultimo giorno gratis (`2027-01-31`, fino alle 23:59 ora italiana; aggiorna tutti i testi con la data e il conto alla rovescia) e valore del libro (`39 €`, barrato).

## Comportamento

- **Titoli A, B, C**: quello in uso si sceglie nelle impostazioni. Negli annunci si può forzare con `?h=a`, `?h=b`, `?h=c`. La versione vista arriva al CRM nel campo `headline`.
- **Perché te lo regalo, A e B**: quello in uso si sceglie nelle impostazioni, per il test si forza con `?r=a` o `?r=b` (si può unire a `?h=`). Arriva al CRM nel campo `gift`.
- **Scadenza**: uguale per tutte. Nelle ultime 8 ore il testo diventa "Ancora gratis per N ore" e nell'ultima ora "per N minuti", sempre per difetto. Passata la data spariscono prezzo e bottoni e resta il testo a scadenza passata; chi ha già il modulo aperto può finire.
- **Barra in basso**: compare quando non c'è un altro bottone a vista. Fra l'offerta e la chiusura torna solo se c'è abbastanza pagina da scorrere, cioè con le risposte aperte.
- **Modulo**: nome, cognome, email e numero di telefono, tutti obbligatori, più la spunta sulla Privacy Policy. Il numero parte con il prefisso (+39 se manca). Sotto al telefono si può aggiungere una riga che spiega a cosa serve.
- **Dopo l'invio**: conferma nel pop-up, oppure reindirizzamento se è compilata "Pagina dopo l'invio" (i parametri UTM vengono portati avanti). Se dalla pagina di ringraziamento si torna indietro, il modulo è chiuso e pronto per un altro invio. È vuoto se il browser ridà la pagina com'era; se invece la ricarica, può rimettere da solo i dati scritti.
- **Richiesta in corso o fallita**: finché il CRM non risponde il modulo resta aperto con i dati, anche se la pagina finisce di caricarsi in quel momento. Se l'invio non riesce i dati restano e, se la persona aveva chiuso il modulo, si riapre con il messaggio.
- **Doppio clic**: per 600 millisecondi dall'apertura il modulo ignora gli altri clic, anche quando il telefono è lento e il modulo compare in ritardo, e quando si riapre da solo per un errore.

- **Senza webhook**: il modulo controlla i campi, poi propone di aprire WhatsApp con un messaggio pronto (nome, cognome e richiesta del libro). Email e telefono non vengono salvati da nessuna parte. Il numero è in "WhatsApp, finché manca il webhook"; appena c'è il webhook questo passaggio sparisce.

## Dati inviati al webhook (JSON)

`first_name`, `last_name`, `name`, `email`, `phone`, `phone_raw`, `source` (Landing Libro Menopausa), `funnel` (libro-linda), `variant` (linda), `headline` (a, b, c), `gift` (a, b), `privacy_consent`, `marketing_consent` (sempre `false`: il modulo non chiede il consenso alle offerte), `url` e `page_url` (stesso valore), `utm_*`, `fbclid`, `gclid`, `fbp`, `fbc`, `submitted_at`.

Eventi nel dataLayer, con `form_name: landing_libro`: `oo_form_open`, `oo_form_submit`, `oo_form_success`, `oo_form_error`, `oo_form_whatsapp` (solo senza webhook). Per contare i contatti usare `oo_form_success`.

## Fondo pagina

Solo email, Privacy Policy, Cookie Policy e il disclaimer del sito. Il testo è una copia di quello del footer: se cambia lì, va aggiornato anche nelle impostazioni di questa sezione.

Google Tag Manager aggiunge in fondo a ogni pagina del sito due link "Privacy Policy" e "Cookie Policy", fuori griglia. Nelle pagine con il layout `theme.oasi-legal` che hanno già i loro link una regola in fondo al layout li nasconde.

## Foto di Linda

- **In alto** (`oasi-linda-libro.webp`, 1316x1482, e `oasi-linda-libro-900.webp` per i telefoni, sfondo trasparente): Linda sorride e tiene il libro. Parte da un fotogramma di un suo video, con mano e libro aggiunti con l'AI (Higgsfield) e la nostra copertina montata sopra. Il libro è dentro la foto: se cambia la copertina va rifatta anche questa.
- **Nella storia e in chiusura** (`oasi-linda-foto.webp`, `oasi-linda-sorriso.webp`): fotogrammi dai video, con il microfono a clip tolto da `togli_microfono.py`. In quella di chiusura è stato lisciato anche il bordo della spalla.

Per rifare la foto in alto con un'altra copertina (cartella `tools/landing-libro/`; servono Pillow, numpy, scipy, pymatting e onnxruntime). `copertina.png` è la foto di `copertina.html`, primo passo di "Il libro in 3D" qui sotto.

1. `libro_in_mano.py linda-libro-bianco.jpg copertina.png foto.png`: mette la copertina sul libro senza scritte, con luce e pollice al loro posto.
2. `scontorna.py foto.png ../../assets/oasi-linda-libro.webp modello.onnx`: toglie lo sfondo, ritaglia e salva le due misure (serve anche il modello BiRefNet "portrait").

Con uno scatto vero basta caricarlo da "Foto in alto, Linda con il libro in mano": sfondo trasparente e proporzioni simili.

## Il libro in 3D

`oasi-libro-copertina.webp` è un vero render 3D, con ombra inclusa. Compare nell'offerta, nel modulo, in chiusura e nella pagina di ringraziamento. Per rifarlo con la copertina definitiva (cartella `tools/landing-libro/`):

1. `copertina.html`: dorso e fronte piatti (nome e cognome in alto, "45 falsi miti" sottolineato, logo in basso a destra perché in basso al centro passa il pollice), da fotografare a 720x930 in scala 3. Con una copertina già pronta basta un PNG con le stesse proporzioni (dorso 80, fronte 640).
2. `libro_blender.py` (serve `pip install bpy`): si lancia due volte, normale e con `solo-libro` in fondo.
3. `libro_componi.py`: unisce libro e ombra, toglie il velo grigio del riflesso e ritaglia. La correzione del velo è tarata sul bordeaux: con una copertina di un altro colore va rimisurata o tolta (`velo` nello script). Se cambiano le misure stampate a video, aggiornare `.ol-libro` nel CSS.

Caricare un'immagine da "Copertina (mockup)" sostituisce il render nell'offerta, nel modulo e in chiusura: deve avere sfondo trasparente e proporzioni simili (980x1142). La pagina di ringraziamento usa il file del tema, `oasi-libro-copertina.webp`; nella foto in alto il libro fa parte dell'immagine.

Il libro aperto segue la stessa strada: `pagine.html` (le due pagine, a 1280x880 in scala 3), `libro_aperto_blender.py` due volte, `libro_componi.py` con `aperto` in fondo.

## Misure dei testi

Testo 20 px su telefono e 21 da 1000 px in su. Nessun testo sotto i 16 px, tranne il disclaimer (14). Tre impaginazioni: telefono, tablet (640-999), computer (da 1000). Nella prima schermata da telefono la foto di Linda si adatta all'altezza dello schermo per tenere il bottone a vista: se il titolo cambia numero di righe va ritoccato `--testi` in `.ol-hero`.

## Immagini provvisorie

- `oasi-libro-copertina.webp`, `oasi-libro-aperto.webp`: disegnate da noi, in attesa della copertina vera.
- `oasi-linda-libro.webp`: in attesa di uno scatto di Linda con il libro stampato.
- `oasi-linda-foto.webp`, `oasi-linda-sorriso.webp`: fotogrammi dai video di Linda, ritoccati.
- `oasi-firma-linda.svg`: firma provvisoria (font La Belle Aurore).

## Indirizzi

La pagina si apre da `https://oasiormonale.com/pages/libro-linda`. Su `shop.oasiormonale.com` il tema rimanda tutto alla home, tranne gli indirizzi elencati in `excluded_paths` (`layout/theme.liquid` e `layout/theme.oasi-legal.liquid`): le due pagine del libro ci sono.

## Se una modifica non compare online

Il tema si aggiorna da GitHub, di solito in meno di un minuto. Se resta indietro, serve un nuovo commit che tocchi un file del tema (una modifica alla sola guida non basta), oppure si controlla il collegamento in Negozio online > Temi.

## Pagina di ringraziamento

Dopo l'invio il modulo porta a `/pages/typ-libro-linda` (template `page.oasi-typ-libro`, sezione `oasi-typ-libro`, non indicizzata). La guida non parte in automatico: la specialista contatta la persona e la invia. L'indirizzo si cambia nelle impostazioni della landing, campo "Pagina dopo l'invio".
