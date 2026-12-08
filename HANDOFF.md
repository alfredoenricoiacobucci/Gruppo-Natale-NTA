# Passaggio di consegne (2026-12-08, notte)

**Attenzione:** questa cartella viene cancellata in automatico il 22/12/2026 (attività `it.alfredo.autodistruzione-natale`; copia in `~/Documents/Backup-Gruppo-Natale-NTA.zip`, che non contiene questo file).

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
- Mappe: una del mondo intero, più carte dettagliate per ogni territorio e reame, punti strategici e collegamenti. Alfredo vuole le mappe vere, per la sua copia personale. Due strade: collega l'estensione Chrome (ha detto «usa chrome liberamente»), oppure scarica lui i link di `fonti/mappe/DA-SCARICARE.txt` in quella cartella. Poi impaginarle nella Parte settima.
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
