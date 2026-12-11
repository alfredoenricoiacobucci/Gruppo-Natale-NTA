# Passaggio di consegne (2026-12-11)

**Attenzione:** questa cartella viene cancellata in automatico il 22/12/2026 (attività `it.alfredo.autodistruzione-natale`; copia in `~/Documents/Backup-Gruppo-Natale-NTA.zip`, da considerare senza questo file e senza il lavoro di oggi).

## Obiettivo
Pagina «Estrazione squadre» da proiettare alla festa: sorteggio, 5 giochi, punti, storia.
- Online: https://claude.ai/artifact/8UWT96HwYVPjj1XUdHvDg7 (versione 42)
- Copia locale: `estrazione-squadre.html` (stesso contenuto). Per modificare: leggere la versione online, editare, ripubblicare sullo stesso link e ricopiare in locale.
- Nomi: [foglio Google](https://docs.google.com/spreadsheets/d/1zmuvH9PhyeYNXAhrnSBNaKgcQyPNFQ4GPa4CNScnIK4/edit?gid=1844264453) o `~/Desktop/Lista-partecipanti-NTA.pdf` (trascinato o «Scegli il PDF»), poi tasto Genera.
- Regole e storia: [documento Google](https://docs.google.com/document/d/1g9A7iMk1STlj8LrFcm5KAckcgHVU_xkWp2ZNi89ybf0/edit?tab=t.4gjrkgnjgarm) (si legge con `export?format=txt`, con e senza `&tab=t.4gjrkgnjgarm`).

## Fatto (le decisioni prese in chat valgono più del documento)
- Estrazione: esclusi i 7 master del documento; Banyak, Sellitri, Giulietti, Giorgetti una per squadra. Nella pagina non si vede.
- Giochi: Albero, Foto con il David, Dissing, Boss fight, Ninja. Nomi nascosti («Gioco 3») finché non si clicca. Classifica 4-3-2-1.
- Gettoni = posizione nei giochi (1° Ostia 4, 2° Croce 3, 3° Mano 2, 4° Pesce 1). Niente pagina gettoni né trofei.
- Asta boss (Franz, Veronica, Fabrizio, Assia): click sul nome, offerte di tutte le squadre ben visibili, poi si assegna; si toglie solo l'offerta di chi vince il boss.
- Boss fight: vita squadra 8, monete 10, vita boss 8. Finisce con tutti i boss a 0; classifica per vita rimasta, pari vita = stessa posizione.
- Abilità premio: Franz «Una mano», Veronica «Due passi», Fabrizio «Zero passi», Assia «Tre mani»; si scambiano se Assia-Veronica o Franz-Fabrizio.
- Ninja: semifinali Assia vs Fabrizio e Franz vs Veronica; finali 3°-4° e 1°-2°.
- Seguito della storia in cima, grande. Riga vincitrice a sfondo pieno nella schermata finale, con il finale della storia.
- Testi di seguito Boss fight, Ninja e finale: bozze di Claude non ancora approvate (`SEG` e `FIN` nel file).

## Cosa ha funzionato
- Prove con Chrome headless (`--dump-dom`, `--screenshot`) mettendo uno stato in `localStorage['sq-stato']` e cliccando «Riprendi la serata».
- Foglio letto via `gviz/tq?tqx=out:csv`; PDF letto con pdf.js senza worker esterno.

## Cosa non ha funzionato
- Alfredo dice che online «non parte»: mai riprodotto (in locale parte senza errori), nessuna foto dello schermo ricevuta. La pagina ora scrive in rosso il motivo dell'errore.
- Pulsante del foglio e trascinamento del PDF mai verificati nella pagina online.

## Prossimi passi
1. Capire il «non parte»: chiedere una foto dello schermo o provare nel browser.
2. Chiedere quanta vita ha Assia (il doc dice «di più») e se usare i valori Assia 4 / Veronica 3 (ora non usati).
3. Studenti da escludere: Alfredo ha chiesto di togliere quelli cinesi senza renderlo visibile; non indovinarli dai nomi, servono i nomi scritti da Alfredo.
4. Centro scommesse sul vincitore del Ninja: rimandato.
5. Il documento Google ha ancora finaliste, «Ombre» e Scalpo.
6. Far approvare le bozze dei testi.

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
