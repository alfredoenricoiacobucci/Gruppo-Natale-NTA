# Passaggio di consegne (2026-12-18)

## Obiettivo
`estrazione-squadre.html`, da proiettare alla festa di Natale del Lab: modifiche chieste da Alfredo, una alla volta, senza toccare il resto.

## Fatto
- Base = versione di Giulia (file riformattato su più righe): Boss fight (squadre 10 vita e 10 Energie; Franz 9, Assia 8, Veronica 9, Fabrizio 10) e Scontro finale (primo cliccato 4°, ultimo 1°).
- Tre tasti uguali ovunque, in basso a destra, visibili solo col cursore (`#angolo`): reset totale (due pressioni), schermo intero, «ricomincia schermata» (nei giochi azzera quel gioco). Tutti gli altri tasti nascosti: avanti = Invio/→, indietro = ←, urli = U. «Riprendi la serata» in basso a sinistra.
- Pausa sigaretta 10 min tra Divisione interna e Asta (`#pausa`): buio, punta vista di fronte accesa dall'accendino (`scena`, su tela), rotazione, tempo; alla fine suono e «Si ricomincia». Prova: «Pausa: ultimo secondo».
- Titolo: «Il **glande** Giuoco di Natale» (chiesto; avvisato che è termine anatomico), scritta dopo ~5 s, grilli in sottofondo.
- Testi della trama corretti (John Gaeta, rifugio, seguiti Boss fight e Scontro finale «scoprono la posizione esatta del nascondiglio»).
- Persone estratte una alla volta; «+ Nome» fuori dalla griglia, in alto accanto al contatore; schermata squadre rifatta; angoli a 28; «Boss liberato»; quadratini su una riga.
- Bolla bollente: dietro al titolo filmato YouTube `XyA5h6ADW7c` (bambino e palla blu; `corto/video.py`).

## Ultima sessione (18/12, sera)
- Titolo: al posto dei grilli c'è il suono di notte di Alfredo (dentro la pagina). Non ancora ascoltato.
- Testi: 4° gioco ammorbidito, 5° con piccoli indizi, finali aprono con «trovano la posizione precisa del nascondiglio».
- Domattina: gettoni doppi, Boss fight, Scontro finale, prova generale; chiedere se urlo e video finale sono per tutti o solo per chi vince.
- Caricato su GitHub col sì di Alfredo (la sezione sotto sul «non caricato» è superata).

## GitHub
- Repo **pubblica** (scelta di Alfredo, con nomi veri): https://github.com/alfredoenricoiacobucci/Gruppo-Natale-NTA
- Su GitHub c'è solo fino a `382fa53`. Sul Mac c'è 1 salvataggio in più (`d27ce4d`): **non caricato**. Caricare solo col sì («aggiorna su git»).
- Giulia (`giulia-genovese`) ha una copia con gioco in `index.html` e sito Pages; deve ripartire dalla nostra versione. Controllare la sua copia prima di lavorare.

## Cosa ha funzionato
- Modifiche con script Python a sostituzioni con `assert count==1`; CSS nuovo subito prima del `</style>` che precede `<div id="angolo"`. File di 20 MB: mai stampare righe intere.
- Prove: Chrome headless muto (`NODE_PATH=$HOME/.npm/_npx/9833c18b2d85bc59/node_modules`), `?prova`, click sulle voci di `#provaL`; `st(n,asta,tab)` richiamabile.
- Anteprima: `python3 -m http.server 8765 --bind 127.0.0.1` → http://127.0.0.1:8765/estrazione-squadre.html?prova (Alfredo usa Safari).

## Cosa non ha funzionato / attenzione
- Dire «fatto» senza vedere l'effetto: le persone uscivano tutte insieme (`fitG` riscriveva l'elenco) e Alfredo ha dovuto ripetere le richieste. Verificare sempre il risultato.
- I tasti erano stati messi solo nei giochi: «servono solo questi» voleva dire ovunque.
- Suoni mai ascoltati (accendino, grilli, fine pausa, `bolla.mp3`): chiederlo ad Alfredo. In Safari ha già lamentato «niente audio» (usare Chrome).
- I messaggi a comparsa sono nascosti dal CSS (`.toast{display:none}`): la conferma del reset è solo un suono.

## Prossimi passi
1. Alfredo prova ingresso pausa e grilli (inteso per il titolo: se li voleva nella pausa, spostarli).
2. Gettoni doppi: 1° 2 ostie (8), 2° 2 croci (6), 3° 2 mani (4), 4° 2 pesci (2). Asta invariata.
3. Boss fight, resta: classifica in ordine di chi batte prima il boss (chi perde 0); abilità richieste: Assia «Tre mani, zero passi», Fabrizio «Una mano, riposizionamento dopo attacco senza passi», Veronica «Una mano, due passi», Franz «Due mani, un passo».
4. Scontro finale: verificare punteggio (1° = 8 punti) e uso delle abilità vinte.
5. Urlo in classifica e video finale: per tutti o solo chi vince? Chiedere.
6. Ricaricando, riprendere da dove si era.
7. PDF crediti da rifare (`corto/crediti_pdf.py`: ancora «Turista», manca il nuovo filmato).

## Note
- La cartella non va cancellata il 22/12. Nomi studenti in `ELENCO`.
- Audio: `musica.m4a` nasce da `corto/veri.py` + `corto/tagli.py`; NON lanciare `corto/musica.py`. Dopo modifiche al cortometraggio: `monta.py`.
- Vecchia pagina pubblicata (ferma al 12/12): https://claude.ai/artifact/8UWT96HwYVPjj1XUdHvDg7 · documento festa: https://claude.ai/artifact/Guw7Lt77qozEP2HqfFv6Br
- Regole e testi: [documento Google](https://docs.google.com/document/d/1g9A7iMk1STlj8LrFcm5KAckcgHVU_xkWp2ZNi89ybf0/edit?tab=t.4gjrkgnjgarm) (parti vecchie).
- La trama non richiama i temi dei giochi.

## Manuale di Alto Valiriano (regalo, fuori da questa cartella)
Spostato in `~/Desktop/Manuale-Valiriano/` (con `mappe-scaricate`); percorsi aggiornati, `bash strumenti/make.sh` rigenera (provato). Ultima pagina: «Rilegatura Margherita Sirotti», poi «Testi Alfredo Enrico Iacobucci». PDF definitivo (208 pagine) anche sul Desktop. Resta la rilettura di Alfredo.
