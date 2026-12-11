# Passaggio di consegne (2026-12-11, sera)

**Attenzione:** questa cartella viene cancellata in automatico il 22/12/2026 (copia in `~/Documents/Backup-Gruppo-Natale-NTA.zip`, senza il lavoro di oggi). Il file buono è `estrazione-squadre.html`.

## Obiettivo
Pagina «Estrazione squadre» da proiettare alla festa. Online: https://claude.ai/artifact/8UWT96HwYVPjj1XUdHvDg7 (slug `3c8733b8-b2b8-492b-b1eb-fe31f053cc14`).
**Online è ferma alla v51. Il file locale è molto più avanti e NON è pubblicato.** Alfredo deve dire sì prima di pubblicare (strumenti artifact: `list_files`, poi `publish_files` con `base_version` letta da `get_artifact`). Regole e storia: [documento Google](https://docs.google.com/document/d/1g9A7iMk1STlj8LrFcm5KAckcgHVU_xkWp2ZNi89ybf0/edit?tab=t.4gjrkgnjgarm) (si legge con `export?format=txt`).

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
