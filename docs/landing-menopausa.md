# Landing Protocollo menopausa (`/pages/menopausa`)

Landing per le campagne Meta sulla menopausa. Rifatta dalla versione HTML precedente (Tailwind via CDN, ospitata fuori da Shopify) seguendo l'analisi sulla coerenza tra ads e pagina.

## File

| File | Cosa fa |
| --- | --- |
| `templates/page.oasi-landing-menopausa.json` | Template della pagina: layout `theme.oasi-legal` (senza header e footer del sito, ma con gli script dell'app GTM) e una sola sezione |
| `sections/oasi-landing-menopausa.liquid` | Tutto il markup, il modulo e il JavaScript. Generato: non si modifica a mano |
| `assets/oasi-lp-menopausa.css` | CSS compilato (utility Tailwind usate + stile personalizzato). Generato |
| `tools/landing-menopausa/` | Sorgenti e build: `section.tpl.liquid` (markup), `custom.css`, `tailwind.config.js`, `build.py` |

Per cambiare un testo: modificare `tools/landing-menopausa/section.tpl.liquid`, poi dalla stessa cartella `npm install` (una volta) e `python3 build.py`, quindi commit di sezione e CSS.

Dall'editor del tema (sezione "Oasi: landing menopausa") si cambiano senza codice: foto prima e dopo di Erika, tre foto di donne in forma, pagina dopo l'invio, indirizzo del webhook.

## Struttura (secondo l'analisi)

| Blocco | Contenuto |
| --- | --- |
| Hero | Titolo in positivo ("Puoi sentirti Donna come non mai, anche in menopausa."), sub-titolo con riprova sociale (primo percorso specializzato in dimagrimento in menopausa, oltre 4.000 donne), testimonianza scritta di Erika al posto della promessa, CTA "Richiedi informazioni", fascia stampa |
| 1. Dolore fisico | "Prima ti piacevi. Oggi, forse, davanti allo specchio non ti piaci più": prima e oggi (gonfiore, chili, vestiti, stanchezza) |
| 2. Espansione del dolore | Frustrazione, tentativi falliti, solitudine, le frasi che si sentono ("ho già provato di tutto") |
| 3. Ribaltamento | "La menopausa può essere la tua seconda giovinezza", "dentro di te la tua femminilità è ancora viva", foto di donne |
| 4. Promessa | Quattro risultati nella vita di ogni giorno: silhouette, energia, caldane rare, tornare a piacersi |
| 5. Meccanismo unico | Solo qui entrano gli ormoni: perché diete e allenamenti classici spesso non bastano, firma ormonale |
| 6. Soluzione e community | Perché nasce Oasi Ormonale (la storia di mia madre), team di specialiste, community, i tre passaggi, garanzia |
| Prove e chiusura | Cinque video testimonianza, richiesta finale, FAQ |

## Cosa è cambiato rispetto alla versione precedente

- **CTA**: tutte "Richiedi informazioni" (prima "Voglio Rinascere Ora", "Torna a piacerti", "Inizia Ora"...), da nove a cinque, senza effetto lampo né pulsazione.
- **Titolo e sub-titolo**: in positivo, con riprova sociale. L'eyebrow "Quando hai smesso di provarci…" è tolto.
- **Promessa generica** ("Già dalla prima settimana vedrai un addome più piatto…") sostituita dalla frase di Erika, parola per parola come nella trascrizione.
- **Sezione "Non è solo una fase, non è solo l'età"** tolta; gli ormoni compaiono solo nel blocco 5.
- **Sezioni tolte**: la griglia dei sei benefici (ormone della crescita, rughe, libido, "più sensuale"), la linea del tempo "dopo 7-10 giorni… dal 21° giorno", il blocco "Niente farmaci o pillole" e "tonicità muscolare come a 30 anni". Erano promesse sanitarie e di tempi molto forti.
- **Video**: tolta la testimonianza sull'endometriosi (cita una patologia e un esito).
- **Garanzia**: non dice più "100% senza domande": rimanda alla garanzia "Soddisfatti o Rimborsati" e alle condizioni (vedi nota sotto).
- **FAQ**: tolti i rischi cardiovascolari, osteoporosi e declino cognitivo dalla risposta sui 50 anni.
- **Footer**: tolto il link ai Termini e condizioni (la decisione era di non mostrarli nel sito). Restano Privacy e Cookie Policy.
- **Tecnica**: CSS compilato (38 KB, prima Tailwind compilato nel browser a ogni visita), icone SVG incorporate (prima libreria da unpkg), `maximum-scale` e `user-scalable=no` tolti (impedivano lo zoom), reindirizzamento dopo l'invio con `location.assign` (prima `window.open('_top')`, che i browser possono bloccare), invio che prosegue dopo 3 secondi anche se il CRM è lento.
- **Tracciamento**: eventi `oo_form_open` e `oo_form_submit` nel dataLayer; al CRM arrivano anche `fbclid`, `fbp` e `fbc`, oltre a UTM e indirizzo, per l'attribuzione Meta.

## Da sapere prima di pubblicare

1. **Pagina dopo l'invio**: `typ-pa-menopausa` risulta in bozza. Va pubblicata o cambiata nelle impostazioni della sezione, altrimenti chi invia il modulo finisce su una pagina non trovata.
2. **Garanzia e Termini**: la landing prometteva il rimborso al 100%; l'articolo 7 dei Termini V3 prevede revisioni gratuite e poi un rimborso parziale e proporzionato. Le due cose vanno allineate prima di tornare a promettere il 100%.
3. **Foto di Erika**: non c'era in nessun file del negozio. Si carica dall'editor, solo con il suo consenso scritto.
4. **Meta e GTM**: gli script arrivano dal container GTM dell'app XO Insert Code come sulle altre pagine. I tag Meta devono avere come trigger anche `/pages/menopausa` (o un'espressione regolare che copra le landing) e un evento sulla pagina dopo l'invio.
5. **Affermazioni da validare**: "primo percorso in Italia", "oltre 4.000 donne" (già sul sito), "ha perso 51 kg" (storia della madre) e i risultati di Erika. Sono dichiarazioni verificabili da chi controlla la pubblicità (AGCM, provider di pagamento): serve documentazione.
