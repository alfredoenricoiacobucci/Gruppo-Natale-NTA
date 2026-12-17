# Passaggio di consegne (2026-12-17)

## Obiettivo
Pagina `estrazione-squadre.html` da proiettare alla festa di Natale: modifiche chieste da Alfredo, poche per volta, senza toccare il resto. Niente schede o pagine in più se non le chiede.

## Fatto (solo sul Mac, NON pubblicato)
- Immacolata a 4 categorie con classifica calcolata (`PARAM`, `calcolaImm`).
- Gioco 2 = **Bolla bollente**: lettore fisso di `bolla.mp3` (2:42, accanto alla pagina), play/pausa, barra, tempo mancante. Clic sul tempo = fine. A fine traccia il lettore sparisce e i 4 tasti squadra riempiono lo spazio (`turFine`, `turFinito`, `#turslot`). Dietro al titolo: acqua che bolle (`corto/video.py`, g1). Video Turista, trascinamento e copia WhatsApp eliminati.
- Divisione interna: icona sopra, nome al centro, «Imita X» e parole piccole nel colore squadra, in basso.
- Testata: icona accanto al nome. Schede numerate 1-6. Più spazio sopra e sotto il menu giochi. Riquadro Seguito/Apertura ad altezza fissa (`adattaStoria`).
- Estrazione fazioni: nomi grandi, uno alla volta, veloci. Scelta nome/urlo: spazi ridistribuiti, solo icona altoparlante.
- Censimento: Marika Moretti nel 1° biennio; «+ Nome» visibile solo col cursore sopra.
- Tasti in basso e freccia della classifica finale invisibili fino al passaggio del cursore. Tasto reset (`.azz`, due pressioni; tiene nomi aggiunti e urli).
- Classifica finale completa a tutto schermo. Tolta la schermata elenco squadre.
- Prova: `?prova` nell'indirizzo o tasto P; «↺ Gioco» (`#pRifai`) azzera il gioco visibile.

## Cosa ha funzionato
- Modifiche con script Python a sostituzioni con `assert count==1`. File di 16 MB: mai stampare righe intere. CSS nuovo subito prima di `</style>` seguito da `<canvas id="cielo"`.
- Prove: Chrome headless muto, `NODE_PATH=$HOME/.npm/_npx/9833c18b2d85bc59/node_modules`, `?prova`; `st(n,asta,tab)` richiamabile da `evaluate` (`$`, `ris`, `APE` no). Script lenti: stare sotto il minuto.
- Anteprima: `python3 -m http.server 8765 --bind 127.0.0.1` → http://127.0.0.1:8765/estrazione-squadre.html?prova

## Cosa non ha funzionato / attenzione
- Fare molte modifiche insieme con schede nuove: rompeva tutto (vecchio tentativo).
- Contenuto più alto fa rimpicciolire il pannello (`fitS`).
- Video libero di «bambino travolto da palla gigante»: non trovato (Commons, Internet Archive).
- AirDrop non trasmette una videochiamata dal vivo.
- Non provati: ascolto di `bolla.mp3`, «+ Nome» al passaggio, punti con pareggi, squadre diseguali, urlo vero. Nessuna modifica passata al `revisore`.

## Prossimi passi
0. **Domanda aperta:** titolo Bolla bollente con cartone disegnato (omino travolto da palla gigante, consigliato) o video fornito da Alfredo? Intanto resta la pentola.
7. Pausa sigaretta: timer 5 min, sigaretta che si consuma, tra Divisione interna e Asta. Chiedere: scheda nuova o tutto schermo da pulsante?
8. Gettoni doppi: 1° 2 ostie (8), 2° 2 croci (6), 3° 2 mani (4), 4° 2 pesci (2). Asta invariata.
9. Boss fight: Joe → John Gaeta; «monete» → «Energia» col fulmine; classifica in ordine di chi batte prima il boss, chi perde 0; a schermo: Assia «Tre mani, zero passi», Fabrizio «Una mano, riposizionamento dopo attacco senza passi», Veronica «Una mano, due passi», Franz «Due mani, un passo» (anche abilità premio).
10. Scontro finale: via il torneo, tutti contro tutti 7 per squadra, primo cliccato 4°, ultimo rimasto 1° (8 punti); poi le abilità vinte.
11. Urlo in classifica per tutti e nel video finale, o solo per chi vince? Chiedere.
12. Ricaricando, riprendere da dove si era, senza far sparire intro e censimento al primo avvio.
- Poi: PDF crediti da rifare (`corto/crediti_pdf.py`, ancora «Turista»). La frase di apertura sull'Egitto resta così.
- Pubblicare solo col sì di Alfredo: https://claude.ai/artifact/8UWT96HwYVPjj1XUdHvDg7 (online ferma al 12/12; caricare anche `bolla.mp3`).

## Note tecniche
- La cartella NON va cancellata il 22/12 (annullato il 16/12).
- Nomi studenti in `ELENCO`; presenti in `sq-appello`.
- Audio: `musica.m4a` nasce da `corto/veri.py` + `corto/tagli.py`; NON lanciare `corto/musica.py`. Dopo modifiche in `corto/` al cortometraggio: `monta.py`.
- Regole e testi: [documento Google](https://docs.google.com/document/d/1g9A7iMk1STlj8LrFcm5KAckcgHVU_xkWp2ZNi89ybf0/edit?tab=t.4gjrkgnjgarm) (ha parti vecchie).
- Alfredo usa Safari, dove lamentava «niente audio»: aprire con Chrome.
- La trama della festa non richiama i temi dei giochi. Testo incollato da sistemare: rispondere in chat.

## Altro, legato alla festa (fuori da questa cartella)
- Documento festa: https://claude.ai/artifact/Guw7Lt77qozEP2HqfFv6Br (restano i «Dubbi»). Conto alla rovescia: `kit-festa.html`.
- Manuale di Alto Valiriano (regalo): `~/Downloads/Manuale-Valiriano/`, rigenerare con `strumenti/make.sh`; resta la rilettura di Alfredo. Mappe e tavole fatte (A5): niente deve uscire dalla colonna o Chrome rimpicciolisce tutto il libro.
