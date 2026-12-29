# Landing del libro gratuito (Linda)

Pagina: `/pages/libro-linda`, template `page.oasi-libro-linda`, sezione `oasi-landing-libro`, stile `assets/oasi-lp-libro.css`.
Testi presi parola per parola dal Google Doc "Promo Oasi Ormonale", scheda "Landing Libro Menopausa".

## Da compilare prima di mandare traffico

Personalizza > pagina "Libro Linda" > sezione "Oasi: landing libro".

| Impostazione | A cosa serve | Finché è vuota |
|---|---|---|
| Ultimo giorno gratis (`2027-01-10`) e ora di fine | Aggiorna tutti i testi con la data e il conto alla rovescia, in ora italiana | La pagina mostra `[DATA]` e trattini |
| Webhook GoHighLevel | Fa partire il workflow che manda il libro via email | Il modulo avvisa che non è attivo e non invia nulla |
| Nome e cognome | Riga "Di Linda Cognome, biologa nutrizionista…" | Compare solo "Linda" |
| Foto, firma, copertina, libro aperto | Sostituiscono le immagini provvisorie | Restano quelle del tema |

## Comportamento

- **Titoli A, B, C**: quello in uso si sceglie nelle impostazioni. Negli annunci si può forzare con `?h=a`, `?h=b`, `?h=c`. La versione vista arriva al CRM nel campo `headline`.
- **Scadenza**: uguale per tutte. Nelle ultime 8 ore il testo diventa "Ancora gratis per N ore". Passata la data i bottoni si spengono e compare il testo a scadenza passata.
- **Barra in basso**: compare quando non c'è un altro bottone a vista.
- **Telefono**: spento. Si accende con "Chiedi anche il telefono", scrivendo accanto a cosa serve.
- **Dopo l'invio**: conferma nel pop-up, oppure reindirizzamento se è compilata "Pagina dopo l'invio" (i parametri UTM vengono portati avanti).

## Dati inviati al webhook (JSON)

`first_name`, `name`, `email`, `phone`, `source` (Landing Libro Menopausa), `funnel` (libro-linda), `variant` (linda), `headline` (a, b, c), `privacy_consent`, `marketing_consent`, `page_url`, `utm_*`, `fbclid`, `gclid`, `fbp`, `fbc`, `submitted_at`.

Eventi nel dataLayer, con `form_name: landing_libro`: `oo_form_open`, `oo_form_submit`, `oo_form_success`, `oo_form_error`. Per contare i contatti usare `oo_form_success`.

## Immagini provvisorie

- `oasi-libro-copertina.webp`, `oasi-libro-aperto.webp`: mockup disegnati da noi (`tools/landing-libro/`), in attesa della copertina vera.
- `oasi-linda-foto.webp`, `oasi-linda-sorriso.webp`: fotogrammi dai video di Linda.
- `oasi-linda-braccia-conserte.webp`: scontorno di `oasi-host-linda.webp`.
- `oasi-firma-linda.svg`: firma provvisoria (font La Belle Aurore).
