# Landing percorso ormonale: versioni di test Linda e Pamela

Landing per le campagne Meta sul dimagrimento in menopausa. Rifatta dalla versione HTML precedente (Tailwind via CDN, fuori da Shopify) seguendo l'analisi sulla coerenza tra ads e pagina. Esistono due versioni identiche per tutto il copy: cambia solo la front woman (foto, storia, titolo della sua scheda). Così il test A/B misura l'effetto della persona e nient'altro.

## Indirizzi

La parola "menopausa" non compare in nessun indirizzo, né delle landing né della pagina dopo l'invio.

| Pagina | Indirizzo | Template |
| --- | --- | --- |
| Versione Linda | `/pages/percorso-linda` | `page.oasi-linda` |
| Versione Pamela | `/pages/percorso-pamela` | `page.oasi-pamela` |
| Pagina dopo l'invio (TYP) | `/pages/typ-richiesta-info` | GemPages |

Il vecchio indirizzo `/pages/typ-pa-menopausa` reindirizza (301) a quello nuovo. `/pages/menopausa` non esiste più. Le due landing sono `noindex`.

## File

| File | Cosa fa |
| --- | --- |
| `templates/page.oasi-linda.json`, `templates/page.oasi-pamela.json` | Template di pagina: layout `theme.oasi-legal` (senza header e footer del sito, con gli script dell'app GTM), una sezione, tutte le impostazioni della front woman e i cinque video |
| `sections/oasi-landing-menopausa.liquid` | Markup, modulo e JavaScript. Generato: non si modifica a mano |
| `assets/oasi-lp-percorso.css` | CSS compilato (utility Tailwind usate + stile personalizzato). Generato |
| `assets/oasi-host-linda.webp`, `assets/oasi-host-pamela.webp` | Foto delle due front woman, ritagliate in 4:5 |
| `tools/landing-menopausa/` | Sorgenti e build: `section.tpl.liquid` (markup), `custom.css`, `tailwind.config.js`, `build.py` |

Per cambiare un testo del copy comune: modificare `tools/landing-menopausa/section.tpl.liquid`, poi dalla stessa cartella `npm install` (una volta) e `python3 build.py`, quindi commit di sezione e CSS. Le storie delle due donne stanno invece nei template JSON o nell'editor del tema, senza build.

## Impostazioni della front woman (editor del tema, sezione "Oasi: landing menopausa" o file del template)

| Impostazione | Uso |
| --- | --- |
| `variant_id` | `linda` o `pamela`. Finisce nel dataLayer e nel payload verso il CRM, per separare i risultati del test |
| `host_name`, `host_role` | Nome e ruolo, usati nel chip dell'hero ("Con Linda, nutrizionista") e nel titolo "Ti presento Linda." |
| `host_photo` / `host_photo_asset` | Foto caricata dall'editor oppure nome del file in `assets/`. Vince la prima |
| `host_face_x`, `host_face_y`, `host_zoom` | Punto del volto e ingrandimento per il ritaglio circolare dell'avatar nell'hero |
| `host_story_title`, `host_story`, `host_facts` | Titolo della scheda, testo (rich text) ed elenco di fatti (uno per riga) |
| `typ_url` | Pagina dopo l'invio. Predefinito `https://oasiormonale.com/pages/typ-richiesta-info` |
| `webhook_url` | Webhook GoHighLevel. Il campo `source` resta "Landing Page Menopausa": le automazioni del CRM potrebbero dipendere da quel valore |

Se un host non è impostato, la sezione mostra il blocco precedente con la storia della madre. Le due versioni di test non lo usano.

## Video testimonianza

I video sono blocchi di tipo "Video testimonianza" (massimo 8): ID del file Drive, didascalia, flag verticale. L'incorporamento usa `https://drive.google.com/file/d/ID/preview`. Se non ci sono blocchi, la sezione sparisce.

| Persona | Formato | ID Drive |
| --- | --- | --- |
| Marcela | 16:9 | `1umn33A4gPk00gCtFRmdTIImgoxCS5hXt` |
| Luisa | 9:16 | `1Py8Cc6gt2MAmYWcXghACi0TmmRspg4W5` |
| Simona | 9:16 | `1bX9vFbxHeGODtueeiQ7iGuhT6vqh66mZ` |
| Lauda (nome da confermare, viene dal nome del file) | 9:16 | `1IHCq1BUYwm3dNPIHBP9l0tKSE8KctIJ5` |
| Monica | 9:16 | `11zWgP84eaeOLALy1lYgpQISWEZ9RhfPz` |

Drive non è pensato per servire video a una landing con traffico a pagamento: i file pesano da 100 a 368 MB, il caricamento è lento e la riproduzione può essere limitata da Google. Per la versione definitiva conviene caricarli su YouTube (non in elenco), Vimeo o Shopify Files.

## Struttura (secondo l'analisi)

| Blocco | Contenuto |
| --- | --- |
| Hero | Titolo in positivo ("Puoi sentirti Donna come non mai, anche in menopausa."), sub-titolo con riprova sociale, chip con la front woman, testimonianza scritta di Erika, CTA "Richiedi informazioni", fascia stampa |
| 1. Dolore fisico | Prima e oggi: gonfiore, chili, vestiti, stanchezza |
| 2. Espansione del dolore | Frustrazione, tentativi falliti, solitudine, le frasi che si sentono |
| 3. Ribaltamento | La menopausa come seconda giovinezza, la femminilità ancora viva, foto di donne |
| 4. Promessa | Quattro risultati nella vita di ogni giorno |
| 5. Meccanismo unico | Perché diete e allenamenti classici spesso non bastano, firma ormonale |
| 6. Soluzione e community | "Ti presento Linda/Pamela." con foto e storia, team di specialiste, community, tre passaggi, garanzia |
| Prove e chiusura | Cinque video testimonianza, richiesta finale, FAQ |

## Fonte delle storie

Le storie di Linda e Pamela usano solo ciò che è scritto nelle loro interviste, senza aggiunte.

- **Linda**: 52 anni, nata a Catania, vive a Viterbo, sposata, una figlia di 11 anni, ex farmacista, seconda laurea in Nutrizione, specializzata in nutrizione al femminile, oltre 100 donne aiutate, rubrica mensile su Tusciaweb da tre anni, studio a Viterbo, insulino-resistenza. Il passaggio sui disturbi alimentari dell'intervista è stato lasciato fuori di proposito (tema sensibile, serve il suo consenso esplicito). I nomi di marito, figlia e cane non compaiono.
- **Pamela**: 44 anni, sarda, mamma da 15 anni, Bersaglieri, ginnastica ritmica a 7 anni, personal trainer specializzata in allenamento al femminile, corso di riabilitazione funzionale, istruttrice di pilates mat, laureanda in Scienze motorie (non è "dottoressa"), lavora one to one e in piccoli gruppi, attenzione a postura e mobilità.

L'abbinamento foto-nome è stato dedotto: camice bianco e occhiali = Linda, canotta bianca = Pamela. Va confermato. Per invertire basta scambiare `host_photo_asset` nei due template.

## Cosa è cambiato rispetto alla versione precedente

- **CTA**: tutte "Richiedi informazioni" (prima "Voglio Rinascere Ora", "Torna a piacerti", "Inizia Ora"...), da nove a cinque, senza effetto lampo né pulsazione.
- **Titolo e sub-titolo**: in positivo, con riprova sociale. L'eyebrow "Quando hai smesso di provarci…" è tolto.
- **Promessa generica** ("Già dalla prima settimana vedrai un addome più piatto…") sostituita dalla frase di Erika, parola per parola come nella trascrizione.
- **Sezioni tolte**: "Non è solo una fase, non è solo l'età", la griglia dei sei benefici (ormone della crescita, rughe, libido), la linea del tempo "dopo 7-10 giorni… dal 21° giorno", "Niente farmaci o pillole", "tonicità muscolare come a 30 anni". Erano promesse sanitarie e di tempi molto forti.
- **Storia della madre** (51 kg): sostituita nelle due versioni di test dalla storia della front woman.
- **Video**: i testimonial YouTube sono sostituiti dai cinque video Drive. Tolta la testimonianza sull'endometriosi (cita una patologia e un esito).
- **Garanzia**: non dice più "100% senza domande": rimanda alla garanzia "Soddisfatti o Rimborsati" e alle condizioni.
- **FAQ**: tolti i rischi cardiovascolari, osteoporosi e declino cognitivo dalla risposta sui 50 anni.
- **Footer**: tolto il link ai Termini e condizioni. Restano Privacy e Cookie Policy.
- **Tecnica**: CSS compilato (40 KB, prima Tailwind compilato nel browser a ogni visita), icone SVG incorporate (prima libreria da unpkg), `maximum-scale` e `user-scalable=no` tolti (impedivano lo zoom), reindirizzamento dopo l'invio con `location.assign` (prima `window.open('_top')`, che i browser possono bloccare), invio che prosegue dopo 3 secondi anche se il CRM è lento.
- **Tracciamento**: eventi `oo_form_open` e `oo_form_submit` nel dataLayer, entrambi con il campo `variant`. Al CRM arrivano anche `variant`, `fbclid`, `fbp` e `fbc`, oltre a UTM e indirizzo.

## Da sapere prima di far partire il traffico

1. **Foto di Erika**: non c'era in nessun file del negozio. Si carica dall'editor, solo con il suo consenso scritto. Le immagini "PrimaDopo1-3" in Shopify Files mostrano una donna giovane e non sono sue: non sono state usate.
2. **Garanzia e Termini**: la landing prometteva il rimborso al 100%; l'articolo 7 dei Termini V3 prevede revisioni gratuite e poi un rimborso parziale e proporzionato. Vanno allineati prima di tornare a promettere il 100%.
3. **Meta e GTM**: gli script arrivano dal container GTM dell'app XO Insert Code come sulle altre pagine. I tag Meta devono avere come trigger i nuovi indirizzi (`/pages/percorso-linda`, `/pages/percorso-pamela`, oppure una regola `/pages/percorso-`) e un evento sulla pagina dopo l'invio (`/pages/typ-richiesta-info`).
4. **Pagina dopo l'invio**: è la versione GemPages della TYP, con il copyright 2025 ancora nel piè di pagina.
5. **Affermazioni da validare**: "primo percorso in Italia", "oltre 4.000 donne" (già sul sito), i risultati di Erika. Sono dichiarazioni verificabili da chi controlla la pubblicità (AGCM, provider di pagamento): serve documentazione. Vale anche per "più di 100 donne aiutate" di Linda.
