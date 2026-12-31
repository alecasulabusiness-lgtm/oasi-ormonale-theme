# Landing percorso ormonale: versioni di test Linda, Pamela e Mafalda

Landing per le campagne Meta sul dimagrimento in menopausa. Rifatta dalla versione HTML precedente (Tailwind via CDN, fuori da Shopify) seguendo l'analisi sulla coerenza tra ads e pagina. Esistono tre versioni identiche per tutto il copy: cambia solo la front woman (foto, storia, titolo della sua scheda). Così il test A/B misura l'effetto della persona e nient'altro.

**Testimonianze tolte il 30/12/2026.** Per motivi legali i video e le foto prima e dopo sono stati eliminati dalle tre pagine e dal tema: non vanno reinseriti senza un nuovo ok. Le parti di questa guida che li descrivono (file, impostazioni, video, carrellata, struttura) restano come memoria di com'erano fatte le pagine.

## Indirizzi

La parola "menopausa" non compare in nessun indirizzo, né delle landing né della pagina dopo l'invio.

| Pagina | Indirizzo | Template |
| --- | --- | --- |
| Versione Linda | `/pages/percorso-linda` | `page.oasi-linda` |
| Versione Mafalda | `/pages/percorso-mafalda` | `page.oasi-mafalda` |
| Versione Pamela | `/pages/percorso-pamela` | `page.oasi-pamela` |
| Pagina dopo l'invio (TYP) | `/pages/typ-richiesta-info` | GemPages |

Il vecchio indirizzo `/pages/typ-pa-menopausa` reindirizza (301) a quello nuovo. `/pages/menopausa` non esiste più. Le tre landing sono `noindex`: lo fa il metafield di pagina `seo.hidden` = 1 (tipo intero), che va impostato anche su ogni nuova versione. Le pagine si creano con titolo "Percorso <nome>", handle `percorso-<nome>` e suffisso di template `oasi-<nome>`.

## File

| File | Cosa fa |
| --- | --- |
| `templates/page.oasi-linda.json`, `templates/page.oasi-pamela.json`, `templates/page.oasi-mafalda.json` | Template di pagina: layout `theme.oasi-legal` (senza header e footer del sito, con gli script dell'app GTM), una sezione, tutte le impostazioni della front woman e i cinque video |
| `sections/oasi-landing-menopausa.liquid` | Markup, modulo e JavaScript. Generato: non si modifica a mano |
| `assets/oasi-lp-percorso.css` | CSS compilato (utility Tailwind usate + stile personalizzato). Generato |
| `assets/oasi-video-01.webp` … `oasi-video-05.webp` | Anteprime delle cinque testimonianze YouTube (fotogramma predefinito di ogni video, 960×540), ospitate nel tema così la pagina non contatta Google prima del clic |
| `assets/oasi-host-linda.webp`, `assets/oasi-host-pamela.webp`, `assets/oasi-host-mafalda.webp` | Foto delle tre front woman, ritagliate in 4:5 |
| `assets/oasi-risultato-01.webp` … `oasi-risultato-12.webp` | Le 12 immagini prima e dopo (900×1200), ritagliate dalle storie Instagram con logo e didascalia di consenso |
| `tools/landing-menopausa/` | Sorgenti e build: `section.tpl.liquid` (markup), `custom.css`, `tailwind.config.js`, `build.py` |

Per cambiare un testo del copy comune: modificare `tools/landing-menopausa/section.tpl.liquid`, poi dalla stessa cartella `npm install` (una volta) e `python3 build.py`, quindi commit di sezione e CSS. Le storie delle due donne stanno invece nei template JSON o nell'editor del tema, senza build.

## Impostazioni (editor del tema, sezione "Oasi: landing menopausa", o file del template)

| Impostazione | Uso |
| --- | --- |
| `variant_id` | `linda`, `pamela` o `mafalda`. Finisce nel dataLayer e nel payload verso il CRM, per separare i risultati del test |
| `host_name`, `host_role` | Nome e ruolo, usati nell'etichetta sopra il titolo della scheda ("Linda, nutrizionista") |
| `host_photo` / `host_photo_asset` | Foto caricata dall'editor oppure nome del file in `assets/`. Vince la prima |
| `host_section_title` | Titolo della sezione. Predefinito "Chi sono io per dirti tutto questo?" |
| `host_story_title`, `host_story`, `host_facts` | Titolo della scheda, testo in prima persona (rich text) ed elenco di fatti (uno per riga) |
| `hero_video_name`, `hero_video_url`, `hero_video_embed`, `hero_video_vertical` | Videotestimonianza nella prima schermata (vedi sotto) |
| `results_images` | Carrellata prima e dopo: un nome di file per riga, nell'ordine in cui compaiono (cartella `assets/`). Vuoto: la carrellata e l'ingrandimento non compaiono |
| `video_placeholders` | Casella per l'anteprima: mostra i riquadri dei blocchi video anche senza link, con la scritta "Video in arrivo". Oggi è spenta nei tre template, perché i riquadri hanno i video YouTube. Va spenta, o i link vanno inseriti, prima di mandare traffico |
| `hero_result_image` | Foto prima e dopo nella prima schermata, sopra il pulsante. Compare solo finché non c'è un video. Nei template è `oasi-risultato-02.webp` |
| `typ_url` | Pagina dopo l'invio. Predefinito `https://oasiormonale.com/pages/typ-richiesta-info`. Da non lasciare vuoto: senza valore il modulo usa il vecchio indirizzo `/pages/typ-pa-menopausa`, che reindirizza a quello nuovo |
| `webhook_url` | Webhook GoHighLevel di questa pagina. Ogni template lo imposta in modo esplicito, con un indirizzo diverso per Linda, Pamela e Mafalda. Da non lasciare vuoto: senza valore i contatti finiscono nel webhook di Pamela. Il campo `source` resta "Landing Page Menopausa": le automazioni del CRM potrebbero dipendere da quel valore |

Se `host_name` non è impostato, la sezione mostra il blocco precedente con la storia della madre. Le tre versioni di test non lo usano.

## Video testimonianza (YouTube e GoHighLevel, mai Google Drive)

Nessun video è incorporato da Google Drive: il player di Drive ha il tasto che porta fuori dalla pagina. I video stanno nella libreria media di GoHighLevel e si riproducono nella pagina con il player nativo del browser (`<video controls playsinline>`).

Le testimonianze per categoria stanno nella playlist YouTube "Testimonianze Oasi Ormonale" (canale Oasi Ormonale, 7 video). Nella sezione "Ho già provato di tutto" sono inseriti i cinque video per tema: Menopausa (CAtA63rWwBs, 25:39), Perdita di peso (QA3YsY100EM, 9:50), Fame emotiva (d4xvYo5HoBo, 7:02), Le avevano provate tutte! (ABASRSozoew, 4:57), Patologie ormonali (5-KkG6VhK1s, 14:53). Restano fuori "Introduzione Testimonianze" (4HdPmROkNoU, 1:22) e "Come funziona la Consulenza con la nostra Specialista" (V9A7gDzDfl0, 3:11). Ogni riquadro mostra l'anteprima del video (file nel tema, campo `thumb_asset`), il tasto play e la durata, senza titolo sotto. Il player si carica da `youtube-nocookie.com` solo al clic, così nessuna richiesta verso Google parte prima che la persona lo voglia. Per cambiare o aggiungere un video servono il codice di 11 caratteri (`youtube_id`), la durata (`duration`) e il file dell'anteprima, da scaricare da `https://i.ytimg.com/vi/<codice>/maxresdefault.jpg` e salvare in `assets/`. Il campo `caption` non compare sotto il video: serve all'accessibilità e al tracciamento. Evento nel dataLayer al clic: `oo_video_play` con `video_name`, `video_provider: youtube` e `variant`.

I video su GoHighLevel (usati per Marcela nella prima schermata) si impostano in uno di due modi:

- **Link diretto**: l'URL del file `.mp4` nella libreria media di GoHighLevel (formato `https://assets.cdn.filesafe.space/.../media/....mp4`). È la scelta consigliata, funziona bene anche su mobile.
- **Indirizzo da incorporare**: solo il valore `src` di un iframe fornito da GoHighLevel. Se compilato ha la precedenza sul link diretto.

Un video senza link né indirizzo non compare. Se non ce n'è nessuno la sezione sparisce, salvo che sia acceso `video_placeholders` (vedi sotto). Nella prima schermata, finché manca il video di Marcela, sopra il pulsante c'è una foto prima e dopo (`hero_result_image`); quando si inserisce il video, la foto sparisce da sola.

| Dove | Chi | Formato |
| --- | --- | --- |
| Prima schermata (`hero_video_*`) | Marcela | 16:9 |
| Sezione "Ho già provato di tutto" (blocchi "Video testimonianza") | Cinque categorie dalla playlist YouTube | 16:9, tre per riga su desktop, due su tablet, uno su mobile |

I file sorgente sono nella cartella Drive `01_MENOPAUSA` (da qui vanno caricati su GoHighLevel): `Marcela_Marambio_Editata_169.mp4`, `Luisa_Ghezzi_Editata_916.mp4`, `Simona_Maddalena_Editata_916.mp4`, `Lauda_Bassoli_Editata_916.mp4`, `Monica_Gambino_Editata_916.mov` (il `.mov` va convertito in `.mp4`). Il nome "Lauda" viene dal file e va confermato.

Evento nel dataLayer all'avvio di ogni video: `oo_video_play` con `video_name` e `variant`.

## Carrellata prima e dopo

Subito dopo la prima schermata: titolo "Guarda cosa hanno ottenuto altre donne come te", carosello orizzontale con scorrimento a scatti (dita su mobile, frecce su desktop) e pulsante "Richiedi informazioni". Toccando una foto si apre a schermo intero, con frecce, tasti freccia, Esc, swipe e ritorno del focus. Evento nel dataLayer all'apertura: `oo_result_zoom` con `result_index` e `variant`. Le immagini portano già nel file la dicitura "Foto condivise con consenso. I risultati variano da persona a persona.". Prima di pubblicare serve il consenso scritto di ogni persona fotografata, anche per l'uso in inserzioni Meta.

## Struttura (secondo l'analisi)

| Blocco | Contenuto |
| --- | --- |
| Hero | Titolo in positivo ("Puoi sentirti Donna come non mai, anche in menopausa."), sub-titolo, videotestimonianza (o foto prima e dopo finché manca il video), CTA "Richiedi informazioni", fascia stampa |
| Prove visive | Carrellata di 12 prima e dopo con ingrandimento e CTA |
| 1. Dolore fisico | Prima e oggi: gonfiore, chili, vestiti, stanchezza |
| 2. Espansione del dolore | Frustrazione, tentativi falliti, solitudine, le frasi che si sentono |
| 3. Ribaltamento | La menopausa come seconda giovinezza, la femminilità ancora viva, foto di donne |
| 4. Promessa | Quattro risultati nella vita di ogni giorno |
| 5. Meccanismo unico | Perché diete e allenamenti classici spesso non bastano, firma ormonale |
| 6. Soluzione | "Chi sono io per dirti tutto questo?": foto e storia in prima persona della front woman, "Come funziona il percorso" (1 firma ormonale delineata dal medico, 2 nutrizione ormonale con la biologa nutrizionista, 3 tracciamento delle fasi ormonali, anche in menopausa), garanzia "Soddisfatta o Rimborsata" in un riquadro grande, con poche righe di testo |
| Prove e chiusura | Quattro video testimonianza, richiesta finale, FAQ |

## Fonte delle storie

Le storie di Linda, Pamela e Mafalda usano solo i fatti scritti nelle loro interviste e schede. Il collegamento ai dolori della pagina è lavoro di copy e va approvato da loro.

- **Linda**: 52 anni, nata a Catania, vive a Viterbo, sposata, una figlia di 11 anni, ex farmacista, seconda laurea in Nutrizione, specializzata in nutrizione al femminile, oltre 100 donne aiutate, rubrica mensile su Tusciaweb da tre anni, studio a Viterbo, insulino-resistenza. Il passaggio sui disturbi alimentari dell'intervista è stato lasciato fuori di proposito (tema sensibile, serve il suo consenso esplicito). I nomi di marito, figlia e cane non compaiono.
- **Pamela**: 44 anni, sarda, mamma da 15 anni, Bersaglieri, ginnastica ritmica a 7 anni, specializzata in allenamento al femminile (non va presentata come personal trainer: nella pagina il ruolo è "professionista esperta di salute ormonale femminile", dicitura voluta dal cliente: le qualifiche elencate sono tutte legate al movimento, quindi servono i titoli reali in salute ormonale prima di usare la dicitura in pubblicità), corso di riabilitazione funzionale, istruttrice di pilates mat, laureanda in Scienze motorie (non è "dottoressa"), lavora one to one e in piccoli gruppi, attenzione a postura e mobilità.

- **Mafalda**: Mafalda De Vita, biologa nutrizionista iscritta all'Albo dei Biologi (sez. A), laurea in Biologia Generale e Applicata (Federico II, Napoli) e laurea magistrale in Scienze della Nutrizione Umana LM-61 (San Raffaele, Roma), biologa in un laboratorio di analisi cliniche dove fa anche consulenze nutrizionali con focus su perimenopausa e menopausa, mamma di un figlio, sintomi della perimenopausa dopo i 40 anni, master in Comunicazione Scientifica (Make It So e Aboca), articoli per Salutarmente e Microbiologia Italia, due volte ospite di "Sicilia in Diretta" (grasso addominale; menopausa e peso che cambia), ospite del podcast di Microbiologia Italia su Spotify. Fonte: la sua scheda di presentazione. Nella pagina l'età non compare (la scheda non la dà). La frase "non do solo una dieta" della scheda è stata riscritta in positivo ("insegno abitudini sane e sostenibili"). Restano fuori dalla pagina i corsi di aggiornamento (primi 1000 giorni, nefropatico, ristorazione collettiva) e le location (studio, casa, spazio all'aperto). Il nome è "Mafalda" come per le altre due; con "Dott.ssa Mafalda De Vita" il test non sarebbe più alla pari.

La foto di Mafalda è il ritaglio 4:5 della sua scheda grafica, senza altre modifiche da parte mia. Non so se l'immagine ricevuta sia una fotografia originale o già elaborata: va confermata l'origine e il consenso all'uso in pubblicità. Per Linda e Pamela, l'abbinamento foto-nome è stato dedotto: camice bianco e occhiali = Linda, canotta bianca = Pamela. La foto di Pamela è stata poi modificata con l'AI (camice bianco sopra una maglia bianca al posto della canotta, stessa posa, stesso volto e stesso sfondo): serve il consenso di Pamela e un controllo della somiglianza. Il camice suggerisce una qualifica sanitaria che lei non ha. Va confermato. Per invertire basta scambiare `host_photo_asset` nei due template.

## Cosa è cambiato rispetto alla versione precedente

- **CTA**: tutte "Richiedi informazioni" (prima "Voglio Rinascere Ora", "Torna a piacerti", "Inizia Ora"...), da nove a cinque, senza effetto lampo né pulsazione.
- **Titolo e sub-titolo**: in positivo, con riprova sociale. L'eyebrow "Quando hai smesso di provarci…" è tolto.
- **Promessa generica** ("Già dalla prima settimana vedrai un addome più piatto…") sostituita da una testimonianza (prima la frase di Erika, ora un video).
- **Sezioni tolte**: "Non è solo una fase, non è solo l'età", la griglia dei sei benefici (ormone della crescita, rughe, libido), la linea del tempo "dopo 7-10 giorni… dal 21° giorno", "Niente farmaci o pillole", "tonicità muscolare come a 30 anni". Erano promesse sanitarie e di tempi molto forti.
- **Storia della madre** (51 kg): sostituita nelle tre versioni di test dalla storia della front woman, scritta in prima persona come percorso (punto di partenza, studio, risultato) con un motivo che la lega ai dolori della pagina. Tolti città di nascita e di residenza, studio, età della figlia.
- **Prima schermata**: tolti la riga "Protocollo Oasi Ormonale per la menopausa" e il tondo con la presentatrice. La frase scritta di Erika è sostituita da una videotestimonianza.
- **Team**: tolta la sezione con le tre professioniste (Sara Pierucci, Rosa Irene, Alessia Migliore).
- **Video**: i testimonial YouTube e i player di Drive sono sostituiti da video ospitati su GoHighLevel. Tolta la testimonianza sull'endometriosi (cita una patologia e un esito).
- **Garanzia**: non dice più "100% senza domande". Il riquadro "Fatti, non opinioni" è diventato un blocco grande "Soddisfatta o Rimborsata", scritto al femminile e in poche righe: le dottoresse conoscono il costo di investire senza risultati, il rischio lo prende l'azienda, se si segue il percorso e i risultati non arrivano si rimborsa. Tolti i tre passaggi e l'elenco dei casi. Nessuna riga sulle condizioni.
- **Prima schermata**: tolta la didascalia sotto la foto prima e dopo e tolto "Senza impegno" sotto il pulsante (anche nelle FAQ).
- **Carrellata**: titolo e sottotitolo riscritti in stile risposta diretta, senza numeri o tempi inventati. La frase "I risultati variano da persona a persona" è tolta dai testi della pagina, ma resta scritta dentro le immagini della carrellata (nella striscia in basso di ogni foto).
- **Video testimonianze**: i quattro riquadri "Video in arrivo" sono sostituiti dai cinque video per categoria della playlist YouTube, con anteprima (primo fotogramma predefinito) e caricamento al clic, senza titolo sotto.
- **Voce**: la pagina è raccontata dalla front woman, quindi niente "noi" e "ti capiamo". "Ti capisco" in prima persona; dove la frase descrive un servizio del team (richiamata, supporto, rimborso) il testo è scritto in terza persona ("una specialista ti ricontatta", "il team ti accompagna", "vieni rimborsata"), per non far promettere alla front woman cose che fa un'altra persona.
- **Tolti**: il riquadro "Per questo il percorso parte dalla tua firma ormonale, delineata dal medico" con l'elenco degli esami, e la frase "Le condizioni ti vengono spiegate prima di iniziare" (nel riquadro della garanzia e nelle FAQ).
- **Leggibilità**: il corsivo con grazie (Playfair) resta solo nei titoli. I testi correnti (le tre frasi del ribaltamento, le frasi tra virgolette, le voci dell'elenco prima e oggi, i sottotitoli dei blocchi, le didascalie dei video) sono in Inter non corsivo, più grandi e con più contrasto. Nel CSS il peso `font-light` vale 400 invece di 300 per tutto il testo corrente della landing.
- **Sub-titolo della prima schermata**: tolta la frase "Oltre 4.000 donne hanno scelto Oasi Ormonale.".
- **Come funziona**: passaggio 1 "La tua firma ormonale" con il medico che la delinea, passaggio 2 "Nutrizione ormonale", passaggio 3 "Tracciamento delle tue fasi ormonali" (al posto di "Supporto continuo"). La chiusura del blocco "meccanismo" è allineata (firma ormonale delineata dal medico, piano costruito dalla biologa nutrizionista).
- **FAQ**: tolti i rischi cardiovascolari, osteoporosi e declino cognitivo dalla risposta sui 50 anni.
- **Footer**: tolto il link ai Termini e condizioni. Restano Privacy e Cookie Policy.
- **Tecnica**: CSS compilato (40 KB, prima Tailwind compilato nel browser a ogni visita), icone SVG incorporate (prima libreria da unpkg), `maximum-scale` e `user-scalable=no` tolti (impedivano lo zoom), reindirizzamento dopo l'invio con `location.assign` (prima `window.open('_top')`, che i browser possono bloccare), invio che prosegue dopo 3 secondi anche se il CRM è lento.
- **Tracciamento**: eventi `oo_form_open` e `oo_form_submit` nel dataLayer, entrambi con il campo `variant`. Al CRM arrivano anche `variant`, `fbclid`, `fbp` e `fbc`, oltre a UTM e indirizzo.

## Modulo e integrazione con GoHighLevel

Il modulo invia un POST JSON al `webhook_url` della pagina (trigger "Inbound Webhook" del workflow GHL). Campi inviati:

| Campo | Contenuto |
| --- | --- |
| `first_name`, `last_name`, `name` | Nome, cognome e nome completo (spazi ai bordi tolti) |
| `email` | In minuscolo, senza spazi ai bordi |
| `phone` | Normalizzato: via spazi, barre, trattini e segni invisibili dei numeri copiati, `00` diventa `+`, `39` scritto senza `+` viene riconosciuto come prefisso, senza prefisso si aggiunge `+39`. Il modulo accetta cellulari italiani di 9 o 10 cifre, fissi italiani da 6 a 11 cifre e numeri esteri con il prefisso. Stesse regole della landing del libro |
| `phone_raw` | Il numero come scritto dalla persona |
| `source` | Sempre "Landing Page Menopausa" |
| `funnel` | `percorso-linda`, `percorso-pamela` o `percorso-mafalda`: è il campo con cui il workflow distingue le pagine |
| `variant` | `linda`, `pamela` o `mafalda` |
| `url`, `page_url` | Indirizzo della pagina, parametri compresi |
| `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content` | Dall'indirizzo della pagina |
| `fbclid`, `gclid`, `fbp`, `fbc` | Identificativi delle campagne Meta e Google |
| `submitted_at` | Data e ora dell'invio (ISO 8601, UTC) |

Comportamento dell'invio:

- **Risposta positiva**: porta alla TYP (`typ_url`) con `utm_*`, `fbclid` e `gclid` aggiunti all'indirizzo.
- **CRM lento**: dopo 3 secondi porta alla TYP comunque (la richiesta continua in background con `keepalive`). Un errore che arriva più tardi non viene mostrato.
- **Errore del CRM (risposta non 2xx) o rete caduta**: resta sul modulo, riabilita il pulsante, mostra "Non siamo riusciti a inviare la richiesta. Controlla la connessione e riprova." e registra `oo_form_error` nel dataLayer. I dati scritti restano. Se intanto la persona ha chiuso il modulo, si riapre con il messaggio e la pagina resta dov'è. Prima l'errore veniva ignorato e la persona arrivava alla TYP senza che il lead fosse arrivato.
- **Campo trappola `website`** (nascosto): se compilato, porta alla TYP senza chiamare il CRM.
- **Doppio invio**: il pulsante resta disabilitato mentre la richiesta è in corso.
- **Controlli dei campi**: nome e cognome di soli spazi, email senza dominio completo (`maria@gmail`) e numeri con cifre in più o in meno vengono fermati prima dell'invio, con un messaggio sotto i campi e l'avviso del browser sul primo da correggere.
- **Doppio clic su "Richiedi informazioni"**: per 600 millisecondi dall'apertura il modulo ignora gli altri clic, anche se il telefono è lento e il modulo compare in ritardo. Lo stesso quando si riapre da solo per un errore. Prima il secondo clic poteva richiuderlo, spostare il cursore su un altro campo o premere il pulsante di invio, a seconda dello schermo.
- **Tasto indietro dopo l'invio**: se dalla TYP si torna indietro e il browser ridà la pagina com'era, il modulo è chiuso, vuoto e con il pulsante attivo. Se il CRM non aveva ancora confermato (per esempio la rete è caduta prima che la TYP si aprisse) i dati restano nei campi, pronti per un altro invio. Prima restava aperto e bloccato su "Invio in corso...".
- **Richiesta in corso**: se la pagina finisce di caricarsi dopo l'invio, o la persona va indietro e poi avanti e il browser ridà la pagina com'era, il modulo resta aperto con i dati e l'invio si conclude come al solito (TYP o messaggio di errore).
- **Cookie Meta malformati**: `_fbc` e `_fbp` che non si riescono a decodificare partono così come sono. Prima bloccavano l'invio.

Webhook separato per pagina: la sezione è la stessa, ma ogni template ha il suo `webhook_url`, oggi tre indirizzi diversi. Per cambiarne uno si incolla il nuovo indirizzo del trigger "Inbound Webhook" nel template della pagina e si fa il push. Le tre pagine si distinguono anche dal campo `funnel`.

Verifiche fatte: prova locale con webhook simulato, invio su tutte e tre le pagine e il resto su una (il codice è lo stesso): risposte 200, 422 e 500, rete caduta, risposta in 7 secondi, campo trappola, telefoni ed email buoni e sbagliati, cookie malformati, doppio clic e doppio tocco a nove misure di schermo, pagina bloccata per quasi un secondo, pagina che finisce di caricarsi a richiesta partita, tasti indietro e avanti con e senza cache del browser, TYP che non si apre perché cade la rete. I casi principali sono ripetuti in Chrome, in Firefox e in WebKit, il motore di Safari (versione per Linux, non un iPhone). Il preflight CORS (`OPTIONS`) è stato provato il 13/12/2026 sull'indirizzo che oggi usa Pamela e risponde `access-control-allow-origin: *` con `POST` e intestazioni consentiti. Gli indirizzi di Linda e Mafalda, arrivati dopo, non sono stati provati. Non è stato inviato nessun lead di prova al CRM.

## Spazi tra le sezioni

Spazi verticali ridotti per la lettura da telefono: sezioni da 64 a 48 px sopra e sotto (mobile), da 96 a 80 px (desktop), margini dei titoli e dei pulsanti in proporzione. Altezza della pagina a 390 px: da 14093 a 13577 px; a 1440 px: da 11678 a 11190 px.

## Da sapere prima di far partire il traffico

1. **Testimonianze**: tolte il 30/12/2026 (nota in alto). Non ci sono video da caricare.
2. **Garanzia e Termini**: "Soddisfatta o Rimborsata, se i risultati non arrivano ti rimborsiamo" promette più di quanto dica l'articolo 7 dei Termini V3, che prevede revisioni gratuite del piano (fino a 2) e poi un rimborso parziale e proporzionato, solo per i casi oggettivi elencati. Chi controlla la pubblicità (AGCM, Meta, provider di pagamento) può contestare la differenza. Va allineato l'articolo 7 (o il testo della pagina) prima di spendere in inserzioni. Anche l'articolo 7 porta ancora il titolo "Soddisfatti o Rimborsati".
3. **Meta e GTM**: gli script arrivano dal container GTM dell'app XO Insert Code come sulle altre pagine. I tag Meta devono avere come trigger i nuovi indirizzi (`/pages/percorso-linda`, `/pages/percorso-pamela`, `/pages/percorso-mafalda`, oppure una regola `/pages/percorso-`) e un evento sulla pagina dopo l'invio (`/pages/typ-richiesta-info`).
4. **Pagina dopo l'invio**: è la versione GemPages della TYP, con il copyright 2025 ancora nel piè di pagina.
5. **Affermazioni da validare**: "primo percorso in Italia", "oltre 4.000 donne" (tolta da questa pagina, ma ancora altrove sul sito). Sono dichiarazioni verificabili da chi controlla la pubblicità (AGCM, provider di pagamento): serve documentazione. Vale anche per "più di 100 donne aiutate" di Linda.
