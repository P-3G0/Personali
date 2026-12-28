# Stampa Barcode — utilità per etichette di laboratorio

**Caso studio professionale — Christian Pegoraro**

## Problema e obiettivo

Sostituire la preparazione manuale e ripetitiva delle etichette di controllo con una coda strutturata di identificativi, quantità e descrizioni.

## Contributo personale

Progettazione dell’utility Excel/VBA, maschera per la configurazione delle etichette, logica di coda, gestione dei formati e supporto all’uso da parte degli operatori.

## Funzionalità dell’applicativo originale

- Selezione contesto, tipologie e informazioni di etichetta.
- Generazione della coda e numero di copie.
- Preparazione dei dati per la stampa e controllo dei riferimenti.
- Conferma/annullamento; correzione del ramo Annulla in una copia privata del workbook.

## Tecnologie

Excel, VBA, UserForm, barcode, gestione file di stampa, interfaccia operativa.

## Materiale di portfolio

| File | Contenuto |
|---|---|
| [Manuale utente](docs/MANUALE_UTENTE.md) | Flusso e funzioni dell’applicativo originale, generalizzati. |
| [Scheda tecnica](docs/SCHEDA_TECNICA.md) | Modello funzionale, logica, controlli e limiti. |
| [Demo interattiva HTML](demo/index.html) | Ricostruzione autonoma, con dati sintetici. Scaricare e aprire il file nel browser. |

### Come provare la demo

Aggiungi etichette sintetiche, modifica il numero di copie, osserva l’anteprima Code 39 e prova conferma/annullamento. Non invia nulla a stampanti reali.

1. Scaricare `demo/index.html` dal repository.
2. Aprirlo con un browser desktop moderno; non richiede installazione, server o credenziali.
3. Modificare i dati sintetici e verificare i risultati. Ricaricando la pagina si ripristinano i dati iniziali.

## Competenze dimostrate

Automazione operativa, gestione dati e output, validazione, progettazione UserForm e correzione di errori nella gestione degli eventi.

## Riservatezza e limiti

Nessun workbook originale né configurazione stampanti viene distribuita. Anteprima grafica Code 39 non collaudata con scanner; nessuna stampa fisica o driver viene invocato.

La demo è una nuova ricostruzione realizzata con supporto IA per il portfolio nel dicembre 2026; non è il software aziendale originale. Nessun dato reale, segreto, infrastruttura o codice aziendale è stato trasferito.
