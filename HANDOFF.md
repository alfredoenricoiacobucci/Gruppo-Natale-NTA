# Passaggio di consegne (2026-12-08)

**Attenzione:** questa cartella viene cancellata in automatico il 22/12/2026 (attività `it.alfredo.autodistruzione-natale`; copia in `~/Documents/Backup-Gruppo-Natale-NTA.zip`, che non contiene questo file).

## Obiettivo
1. Festa «Il Grande Giuoco di Natale».
2. Regalo per il fratello di Alfredo: manuale di Alto Valiriano in PDF (cartella `~/Downloads/Manuale-Valiriano/`, fuori da questo progetto).

## Fatto
- Festa: documento https://claude.ai/artifact/Guw7Lt77qozEP2HqfFv6Br (storia, giochi, materiali, dubbi, suggerimenti). Conto alla rovescia in `kit-festa.html`.
- Manuale: 152 pagine, libro antico + versione testo. Sorgente unica: `Manuale-Alto-Valiriano.md`. Contiene pronuncia, grammatica, lessico, poesia e musica, 24 miti, antologia delle serie, dizionario A-Z e per argomenti.

## Cosa ha funzionato
- Impaginazione: Python (`build.py`) → Chrome headless → PDF; due passate per l'indice; `notes.swift` disegna le note a margine sul PDF finito.
- Fonti: wiki.languageinvention.com; xilografie del Metropolitan Museum e draghi da Wikimedia Commons (`fonti/xilografie/`).
- Font Michelangelus: `~/Desktop/Michelangelus Fonts` (non ha ȳ né i simboli fonetici: già gestito in `build.py`).

## Cosa non ha funzionato
- Note a margine in CSS: Chrome taglia ciò che esce dal riquadro del testo.
- API di Wikimedia con `curl`: blocco per troppe richieste; usare il browser.
- Iniziali disegnate in SVG: ad Alfredo sembravano generiche.

## Prossimi passi
- Alfredo rilegge il manuale; eventuali cornice o copertina.
- Per rigenerare il PDF: gli script in `Manuale-Valiriano/strumenti/` puntano ancora alla vecchia cartella temporanea (non più disponibile). Correggere i percorsi in `make.sh`, `build.py`, `gen_*.py` e ricreare la cartella `fonts` copiando il font. Se si modifica il testo, modificare direttamente il `.md` (i pezzi separati non sono stati salvati).
- Festa: restano le voci «Dubbi» nel documento.

## Regole di Alfredo emerse
- Testo incollato da sistemare: rispondere in chat, non toccare il documento.
- La trama della festa non richiama i temi dei giochi.
- Il manuale non deve sembrare scritto da un'AI.
