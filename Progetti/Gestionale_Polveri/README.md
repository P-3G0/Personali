# Gestionale Polveri — tracciabilità dei filtri

**Caso studio professionale — Christian Pegoraro**

## Problema e obiettivo

Organizzare il ciclo operativo dei filtri usati nel campionamento e nell’analisi gravimetrica, mantenendo identificativi, lotti, campioni, misurazioni e stato in un flusso coerente.

## Contributo personale

Automazione del flusso di registrazione e identificazione, progettazione della maschera operativa, controlli di coerenza, supporto alla tracciabilità e alla stampa di etichette.

## Funzionalità dell’applicativo originale

- Generazione identificativi, anagrafiche e lotti.
- Sequenza tara, assegnazione campione e pesata.
- Calcolo della differenza, controlli di coerenza e stato.
- Archiviazione e collegamenti ai registri delle richieste.

## Tecnologie

Excel, VBA, UserForm, barcode, validazione di dati numerici e registri operativi.

## Materiale di portfolio

| File | Contenuto |
|---|---|
| [Manuale utente](docs/MANUALE_UTENTE.md) | Flusso e funzioni dell’applicativo originale, generalizzati. |
| [Scheda tecnica](docs/SCHEDA_TECNICA.md) | Modello funzionale, logica, controlli e limiti. |
| [Demo interattiva HTML](demo/index.html) | Ricostruzione autonoma, con dati sintetici. Scaricare e aprire il file nel browser. |

### Come provare la demo

Crea un filtro sintetico, inserisci manualmente la tara e il campione, registra la pesata e archivia. Il delta semplificato in mg è la differenza tra pesata e tara in grammi × 1000.

1. Scaricare `demo/index.html` dal repository.
2. Aprirlo con un browser desktop moderno; non richiede installazione, server o credenziali.
3. Modificare i dati sintetici e verificare i risultati. Ricaricando la pagina si ripristinano i dati iniziali.

## Competenze dimostrate

Tracciabilità operativa, logica a stati, validazione numerica, automazione Excel/VBA, qualità e prevenzione degli errori.

## Riservatezza e limiti

La demo è didattica e non valida procedure analitiche o risultati reali. L’originale Excel/VBA è stato esaminato staticamente; non sono state eseguite macro, bilance, stampe o integrazioni.

La demo è una nuova ricostruzione realizzata con supporto IA per il portfolio nel dicembre 2026; non è il software aziendale originale. Nessun dato reale, segreto, infrastruttura o codice aziendale è stato trasferito.
