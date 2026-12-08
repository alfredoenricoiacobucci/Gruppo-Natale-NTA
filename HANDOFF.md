# Passaggio di consegne (2026-12-08)

**Attenzione:** questa cartella viene cancellata in automatico il 22/12/2026 (attività `it.alfredo.autodistruzione-natale`; copia in `~/Documents/Backup-Gruppo-Natale-NTA.zip`, che non contiene questo file).

## Obiettivo
1. Festa «Il Grande Giuoco di Natale».
2. Regalo per il fratello di Alfredo: manuale di Alto Valiriano in PDF (cartella `~/Downloads/Manuale-Valiriano/`, fuori da questo progetto).

## Fatto
- Festa: documento https://claude.ai/artifact/Guw7Lt77qozEP2HqfFv6Br (storia, giochi, materiali, dubbi, suggerimenti). Conto alla rovescia in `kit-festa.html`.
- Manuale: 171 pagine (riimpaginato l'8/12 sera sul modello degli erbari del Mattioli: riferimenti in ~/Desktop, file 43841_1, 35808_2, 192349_4, images*, IMG_0034), libro antico + versione testo. Sorgente unica: `Manuale-Alto-Valiriano.md`. Contiene pronuncia, grammatica, lessico, poesia e musica, 24 miti, antologia delle serie, dizionario A-Z e per argomenti.

## Cosa ha funzionato
- Impaginazione: Python (`build.py`) → Chrome headless → PDF; due passate per l'indice; `notes.swift` disegna le note a margine sul PDF finito.
- Fonti: wiki.languageinvention.com; xilografie del Metropolitan Museum e draghi da Wikimedia Commons (`fonti/xilografie/`).
- Font Michelangelus: `~/Desktop/Michelangelus Fonts` (non ha ȳ né i simboli fonetici: già gestito in `build.py`).

- Iniziali miniate: alfabeto francese del Walters Art Museum (Wikimedia), ritagliate a mano in `fonti/miniate/` (fonti in `FONTI.txt`). Draghi nel testo: Aldrovandi 1640 in `fonti/xilografie/d_*.jpg`; si inseriscono nel .md con `@@FIGURA file|Didascalia;file|Didascalia`.
- Introduzioni dell'antologia: righe `@@INTRO ...` nel .md (testo in `strumenti/intro_antologia.py`). Dizionario italiano-valiriano: `strumenti/gen_itval.py` (lo ricava dalla Parte ottava).
- Richiami a fondo pagina tolti su richiesta (custodi.swift resta ma make.sh non lo usa). Crenatura disattivata (font-kerning:none): con la crenatura Chrome mandava alcune righe oltre il margine.

## Cosa non ha funzionato
- Note a margine in CSS: Chrome taglia ciò che esce dal riquadro del testo.
- API di Wikimedia con `curl`: blocco per troppe richieste; usare il browser.
- Iniziali disegnate in SVG: ad Alfredo sembravano generiche.

## Prossimi passi
- Alfredo rilegge il manuale; eventuali cornice o copertina.
- Per rigenerare il PDF: `bash ~/Downloads/Manuale-Valiriano/strumenti/make.sh` (percorsi già sistemati, font in `strumenti/fonts`; fa più passate per numeri dell'indice e pagine bianche). Anteprime: `swift strumenti/foglio.swift <pdf> <png> <da> <a>`. Il testo si modifica direttamente nel `.md`.
- Festa: restano le voci «Dubbi» nel documento.

## Regole di Alfredo emerse
- Niente note a margine; il titolo di ogni Parte sta a sinistra, di fronte alla prima pagina del testo.
- Nessuna parola spezzata a fine riga; niente righe o voci sole in cima o in fondo alle pagine.
- Testo incollato da sistemare: rispondere in chat, non toccare il documento.
- La trama della festa non richiama i temi dei giochi.
- Il manuale non deve sembrare scritto da un'AI.
