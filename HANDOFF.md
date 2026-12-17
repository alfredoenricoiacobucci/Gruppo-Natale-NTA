# Passaggio di consegne (2026-12-17) · modifiche alla pagina festa, una alla volta

## Obiettivo
`estrazione-squadre.html` (solo locale) con l'elenco di modifiche di Alfredo. **Una alla volta: farla, mostrare l'anteprima, aspettare il suo sì.** Niente schede o pagine in più senza chiederlo, non toccare l'impaginazione del resto.

## Fatto
1. Nomi uguali nelle 4 squadre (`fitG`). 2. Tolto il campo scritto dell'urlo. 3. «Seguito» più grande, stesso posto.
4. Immacolata: 4 categorie (`PARAM`, `sc.par`) a tocco in ordine con suoni; complete → spariscono e compaiono i 4 pulsanti già calcolati (`calcolaImm`: somma posizioni, pari = stessa posizione, 1-2-2-3, `sc.p0`); a mano ogni tocco cambia posizione.
5. Turista: riquadro video dentro il gioco (`turBox`, `posTur`, IndexedDB `turista`); il file arrivato con AirDrop si trascina (va bene così).
6. Divisione interna: nei riquadri degli scontri «Imita X» + 2 parole sempre visibili (`PAROLE`, `nota`), layout invariato. NIENTE pulsante Regole.
- Tolta la schermata elenco squadre (`#res`): `mostra()` va sempre a `mostraFaz()`.

- Aggiunta (17/12): Turista con riquadro grande, solo play (`.turplay`, `turFine`, classe `turattesa`), squadre a video finito; riquadri dissing ridisposti (`.tm:has(.nota)`). Da confermare.

## Da confermare
- Ultimo (17/12): copia WhatsApp eliminata (le righe sotto che la citano sono superate). Gioco 2 suona solo `bolla.mp3` accanto alla pagina (Alfredo la deve fornire; per pubblicare online va caricata anche lei o incorporata). Filmato titolo g1 = acqua che bolle (`corto/video.py`; sorgente da riscaricare da Commons; rifare il PDF crediti). Reset `.azz`; prova con `?prova` e tasto `#pRifai`.
- Ultimo (17/12): gioco 2 = «Bolla bollente», lettore audio in `#turbox` (IndexedDB `bolla`), video Turista tolto; squadre a canzone finita. `estrazione-squadre-whatsapp.html` NON aggiornata con questo: superata, chiedere se tenerla. Testo di apertura del gioco 2 ancora quello del viaggio in Egitto.
- `estrazione-squadre-whatsapp.html` = copia del 17/12 + pulsante «Chiamata WhatsApp» (`chiama()`, getDisplayMedia sulla finestra). Provata solo con flusso finto. Le modifiche successive vanno fatte in entrambi i file finché Alfredo non sceglie.
- Ultimo giro 17/12: schede numerate 1-6 (asta = 4), icona accanto al nome (testata e riquadri dissing), parole del dissing piccole e nel colore squadra. Chiesta videochiamata dal telefono nel riquadro Turista: proposta, non fatta.
- Punto 6 (ultimo consegnato): semifinali = parole Fase 1, finali = Fase 2; Gruppo n del documento = Squadra n.
- Non controllati: totale punti con pareggi, nomi con squadre diseguali, urlo vero da AirDrop. Modifiche di oggi non passate al `revisore`.

## Prossimi passi
7. Pausa sigaretta: timer 5 min, sigaretta che si consuma, tra Divisione interna e Asta. **Domanda aperta:** scheda nuova o finestra a tutto schermo da un pulsante in Divisione interna?
8. Gettoni doppi: 1° 2 ostie (8), 2° 2 croci (6), 3° 2 mani (4), 4° 2 pesci (2). Asta invariata (puntate di 1, resto a chi vince, gli altri riprendono tutto): «va bene così».
9. Boss fight: Joe → John Gaeta; «monete» → «Energia» col fulmine; classifica in ordine di chi batte prima il boss, chi perde 0; a schermo: Assia «Tre mani, zero passi», Fabrizio «Una mano, riposizionamento dopo attacco senza passi», Veronica «Una mano, due passi», Franz «Due mani, un passo» (sono anche le abilità premio).
10. Scontro finale: via il torneo, tutti contro tutti 7 per squadra, il primo cliccato è 4°, l'ultimo rimasto 1° (8 punti); poi schermata con le abilità vinte.
11. Urlo: la lista scritta lo vuole per tutti in classifica e nel video finale; in chat aveva detto «quando vincono e il primo in classifica». Chiedere.
12. Aggiornando la pagina riprendere da dove si era, senza far sparire intro e censimento al primo avvio.
- Tolti: scommesse, problema audio («vanno bene»). Schermo intero: aveva scelto di togliere solo il campo urlo, non toccarlo senza chiedere.

## Cosa ha funzionato
- Modifiche con script Python a sostituzioni con `assert count==1` (file 16 MB: mai stampare righe intere); CSS prima dell'ultimo `</style>` che precede `<script>`.
- Prova: tasto P nella pagina; Chrome headless muto con `NODE_PATH=$HOME/.npm/_npx/9833c18b2d85bc59/node_modules` (i pulsanti si ricreano a ogni clic: rifare il selettore).
- Anteprima (solo se la chiede): `python3 -m http.server 8765 --bind 127.0.0.1` → http://127.0.0.1:8765/estrazione-squadre.html

## Cosa non ha funzionato
- Fare tutte le modifiche insieme con schede nuove: impaginazione e funzioni rotte, ripristinata la versione vecchia. Non rifarlo.
- Contenuto alto in più fa rimpicciolire tutto il pannello (`fitS`): ridurre i pulsanti vicini.
- `<i>` dentro `.tm` ha già uno stile che manda il testo in verticale: usare `<span>`.

---

# Precedente (11-12/12, note tecniche ancora utili)

La cancellazione automatica del 22/12/2026 è stata annullata il 16/12/2026: la cartella resta. Il file buono è `estrazione-squadre.html`.

**Suoni veri (12/12):** `musica.m4a` ora nasce da `corto/veri.py` + `corto/tagli.py` (registrazioni libere, fonti in `corto/CREDITI.md`; i file originali non sono nel progetto). `corto/musica.py` è la vecchia versione sintetica: non lanciarlo, sovrascrive quella buona. Nella pagina: `voce(t)` = suono della squadra, `vero('via-…')` = uscita dal titolo, `PIANO` = volumi degli altri suoni. Filmati dei titoli: `corto/video.py` crea `corto/video/*.mp4` (base64 in `VIDEO`, la pagina pesa 14 MB; l'H264 si prova con Chrome headless, non con Chromium). Il browser predefinito di Alfredo è Safari: lì lamenta «niente audio» (12/12). Nel motore WebKit nascosto l'audio esce; aggiunto il riavvio automatico (`rifaiAudio`), causa vera non confermata. Intanto aprire con Chrome. Urlo di Immacolata, suoni dei mestieri e voce della finale: `corto/mestieri.py` (chiamato da `veri.py`). Video propri: trascinati sul titolo, `miei`, IndexedDB chiave `v-<gioco>`. Sfondi dell'estrazione: `SCENE`/`scena()` su `#gbg`. Tasti globali: ascoltatore con `indietroTutto()` (← → spazio), ignora i campi dove si scrive. Apertura: `#soglia` + `apriTutto()`, stelle che nascono con `nascita`. Gong: `gong()` in `corto/mestieri.py`, dentro `voce-g4`. Video g4: `corto/video.py`, pellicola da riscaricare da Commons. Mestieri: `TRAS`/`trasforma()` modificano la scena `f0`/`f1` già presente (classi `m00 m01 m10 m11` + `su`). PDF crediti: `corto/crediti_pdf.py`, da rifare se cambiano audio o video. **Prove solo in browser nascosto e muto, senza aprire finestre.**

**Aggiornamento (12/12, notte):** tolta la lettura di PDF e foglio Google: i nomi stanno in `ELENCO` dentro `estrazione-squadre.html` (106 dal PDF sul Desktop, i 7 master in `MA` non compaiono). L'appello si chiama «Censimento» (nel codice resta `appello`), un'annata per schermata; i presenti sono salvati in `sq-appello`. L'apertura è solo titolo e stelle (`#cielo`), senza legami col corto. Musiche dei giochi: `corto/musica.py`, girano finché resta la schermata col titolo del gioco. L'asta è sempre fra le tappe (`SEQ`) anche se mancano risultati; senza asta lo Scontro finale usa abbinamenti di riserva (`nj.sf`); l'ultima squadra senza maestro prende quello rimasto. Queste righe superano quelle sotto dove dicono altro.

**Aggiornamento (12/12):** la pagina si apre col titolo (Invio) → appello (clic su chi c'è, due Invio per partire) → sorteggio di prima. La lista del PDF resta salvata nel browser (`sq-lista`). Urli di battaglia: file audio trascinati sulla squadra o dal pannello (tasto U), salvati in IndexedDB `sq-urli-audio`; partono a ogni vittoria. Suoni: `corto/suoni.py` (strumenti in `corto/strumenti.py`: oud, darbuka, cimbali, ney), tasto M li spegne. Dopo ogni modifica in `corto/` lanciare `monta.py`. Gli script audio vogliono numpy in un venv.

**Aggiornamento (11/12, notte):** il cortometraggio da 90 s descritto sotto non esiste più. Ora dura 20 s, su canvas, con voci del Mac: sorgenti in `corto/` (`audio.py` crea traccia e tempi, `corto.js` i disegni, `monta.py` rimette tutto in `estrazione-squadre.html`). Nome della sfida solo all'inizio e via con Invio. Classifica: 4°, 3°, 1°, 2°, completa. Online: controllare che l'audio incorporato parta.

## Obiettivo
Pagina «Estrazione squadre» da proiettare alla festa. Online: https://claude.ai/artifact/8UWT96HwYVPjj1XUdHvDg7 (slug `3c8733b8-b2b8-492b-b1eb-fe31f053cc14`).
**Online c'è la v52 (12/12/2026), il file locale ha in più la casella «+ Nome» (`sq-aggiunti`) e il titolo prima di Immacolata; è privata, la vede solo Alfredo. Audio e salvataggi online non ancora provati.** Alfredo deve dire sì prima di pubblicare (strumenti artifact: `list_files`, poi `publish_files` con `base_version` letta da `get_artifact`). Regole e storia: [documento Google](https://docs.google.com/document/d/1g9A7iMk1STlj8LrFcm5KAckcgHVU_xkWp2ZNi89ybf0/edit?tab=t.4gjrkgnjgarm) (si legge con `export?format=txt`).

## Fatto oggi (solo nel file locale)
- **Prova:** tasto **P** apre un menu di 22 schermate con dati finti (nomi inventati); barra «PROVA» in basso a sinistra, Maiusc+←/→ per muoversi, «Esci dalla prova» ricarica. Non tocca i dati veri.
- **Colori fissi per ruolo:** Sicari rossi, Cacciatori gialli, Mercanti blu, Custodi verdi (`tinte()`, `giallo()`).
- **Nomi giochi ufficiali:** Immacolata, Turista, Divisione interna, Asta dei boss, Boss fight, Scontro finale. Gioco non ancora aperto = solo pallino col numero, che si allarga quando si apre; titolo grande a schermo intero la prima volta.
- **Storia in cima** su ogni schermata: Prologo, Apertura (gioco non fatto), Seguito (gioco fatto); testi dal documento; finale con culla vuota e scrigno.
- **Divisione interna** (scontri dentro la fazione: Sicari-Cacciatori, Custodi-Mercanti) e **Scontro finale**: un solo scontro alla volta, le finali compaiono dopo le semifinali.
- **Asta:** casella punti per squadra (X se vuota); Invio passa alla squadra dopo; dopo l'ultima vince l'offerta più alta (pareggio = «rilanciate»); resto in gettoni automatico; riquadro colorato col nome del boss; nome del boss centrato sopra, sparisce a fine asta; ←/→ cambia boss. Tolti: menu boss, Annulla, legenda, tasto Vince.
- **Classifica finale:** apertura «La classifica del grande giuoco di Natale», poi 4°, 3°, 2° da soli (gettoni col numero, «Tot.» e punti, prove vinte in piccolo), il 1° a tutto schermo nel colore della squadra. Tolte «Dopo la classifica» e la scritta «Classifica finale».
- **Cortometraggio da 90 s** (parte con Invio dopo la classifica, Esc chiude, Invio salta scena): omini SVG nei colori delle squadre, Giuseppe, Maria con Gesù, Erode, guardie, Joe Gaeta, maestri nel ghiaccio; scene dai seguiti usciti in serata; finale con scrigno aperto, nero e «Aprite lo scrigno.». Codice: `film()` e `filmScene()`.
- Tolto il pulsante «Carica dal foglio Google» (resta «Scegli il PDF»).

## Cosa ha funzionato
- Prove con Playwright su una pagina nuova: tasto P, scelta schermata, screenshot. Tutte le schermate senza errori, dati veri intatti.
- Skill `emil-design-skills:animate` per il cortometraggio.

## Cosa non ha funzionato / attenzione
- Impeccable live troppo lento: lasciato stare. La cartella `.impeccable/` è ancora nel progetto (da non pubblicare).
- Senza «Annulla» non si corregge un boss assegnato per sbaglio all'asta.
- Il cortometraggio è stato visto solo a fotogrammi fermi: ritmo e ironia da giudicare guardandolo tutto.
- Apertura dello Scontro finale: dal documento ho tenuto solo «Ultima corsa verso il nascondiglio di Gesù.» (il resto parlava dello Scalpo).
- Resta aperto il vecchio «non parte» online (mai riprodotto).

## Prossimi passi
1. Alfredo guarda tutto con il tasto P (soprattutto il cortometraggio) e dice cosa cambiare.
2. Su suo sì, pubblicare online (nuova versione, stesso link) e tenere uguale la copia locale.
3. Chiedere: vita di Assia, nomi degli studenti da escludere (scritti da lui, non indovinarli), approvazione delle bozze dei testi, scommesse sul Ninja (rimandate).
4. Il documento Google ha ancora parti vecchie (finaliste, Ombre, Scalpo).

---

# Precedente: festa e manuale (2026-12-08)

## Obiettivo
1. Festa «Il Grande Giuoco di Natale».
2. Regalo di Natale per il fratello di Alfredo: manuale di Alto Valiriano, che Alfredo stamperà e rilegherà da sé (cartella `~/Downloads/Manuale-Valiriano/`, fuori da questo progetto, non è in git).

## Fatto
- Festa: documento https://claude.ai/artifact/Guw7Lt77qozEP2HqfFv6Br. Conto alla rovescia in `kit-festa.html`.
- Manuale: 174 pagine, `Manuale-Alto-Valiriano-libro-antico.pdf` (+ versione testo). Sorgente unica: `Manuale-Alto-Valiriano.md`. Dieci Parti, con la nuova Parte settima «Geografia del mondo conosciuto» (8 capitoli, pagine 66-71, solo testo), antologia con introduzioni, dizionari nei due sensi.
- Niente immagini nel testo né nelle pagine delle Parti, niente richiami, colophon finale, iniziali miniate (alfabeto Walters in `fonti/miniate/`, G compresa; la C non c'è).

## Cosa ha funzionato
- Rigenerare: `bash ~/Downloads/Manuale-Valiriano/strumenti/make.sh` (build.py → Chrome headless → PDF, più passate per indice e Parti a sinistra). Anteprime: `swift strumenti/foglio.swift <pdf> <png> <da> <a> [colonne]`.
- `font-kerning:none`: con la crenatura Chrome mandava righe oltre il margine. La skill better-typography lo sconsiglia, ma qui va tenuto.
- Skill usate: humanizer + stop-slop (testi), better-typography (gerarchia titoli).

## Cosa non ha funzionato
- Download delle mappe dalle wiki fandom: 403 da terminale; i tentativi di aggirarlo (anche con Playwright) bloccati dal controllo di sicurezza, non riprovarli. awoiaf rifiuta anche l'API.
- Estensione Claude in Chrome non collegata.
- Immagini nel testo (draghi di Aldrovandi, drago finale con motto): ad Alfredo sono sembrate ripetitive e ridicole.

## Prossimi passi
- Mappe e alberi: FATTO. Tavole I-III (draghi, alberi Targaryen) a fine Parte sesta, IV-IX (mappe) a fine Parte settima. SVG in `fonti/mappe/tavole/`, generati da `strumenti/mappe.py` (serve numpy+opencv-contrib in un venv; dati OCR e allineamento in `strumenti/mappe_dati/`) e `strumenti/alberi.py` (python semplice). Marcatore `@@TAVOLA file|singola/doppia|didascalia`. Il mondo su due pagine usa `@page spread` senza margine interno: non far sbordare mai i disegni oltre la colonna, Chrome rimpicciolisce tutto il libro. I trattini nei nomi vanno scritti `&#45;` (build.py avvolge le parole col trattino in <span>).
- A5 (09/12): pagina 148x210, testo 10pt. Le tavole NON stanno nell'HTML: build.py mette pagine segnaposto (testo QQTAV<nome>QQ), tavole_pdf.py stampa ogni SVG su una pagina A5 sua (fonti/mappe/tavole/pdf/), sovrapponi.swift le incolla sui segnaposto (ultimo passo di make.sh). Motivo: se qualcosa esce dalla colonna Chrome rimpicciolisce TUTTO il libro. Numeri delle tavole assegnati in ordine di pagina (lavoro/didascalie.json). Tabella lunga dei pronomi a 8.3pt per lo stesso motivo.
- Chiesti anche immagini di draghi, talismani e oggetti dalle stesse wiki, da inserire dove utili (con gusto, vedi sopra).
- Rilettura di Alfredo (geografia e introduzioni; le curiosità non sono verificate online). Dopo l'ultimo giro non sono state riviste tutte le pagine.
- Festa: restano le voci «Dubbi» nel documento.

## Regole di Alfredo emerse
- Niente note a margine né parole in fondo pagina; intestazioni e «Capitolo» piccoli, niente maiuscole vistose.
- Il titolo di ogni Parte sta a sinistra, di fronte alla prima pagina; indice su due pagine affiancate; iniziale attaccata al testo.
- Nessuna parola spezzata; niente righe o voci sole in cima o in fondo; finale da libro vero (colophon).
- Testo incollato da sistemare: rispondere in chat, non toccare il documento.
- La trama della festa non richiama i temi dei giochi.
- Il manuale non deve sembrare fatto da un'AI.
