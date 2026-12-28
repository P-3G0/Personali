# ReaGest — gestione materiali e preparazioni

**Caso studio professionale — Christian Pegoraro**

## Problema e obiettivo

Centralizzare le informazioni sui materiali di riferimento, sostituendo registri eterogenei e riducendo il rischio di perdere il collegamento tra un lotto, un contenitore fisico e una preparazione.

## Contributo personale

Analisi del precedente flusso Excel, organizzazione dei dati in un gestionale relazionale, maschere per operatori, ricette, preparazioni, scadenze ed etichette; documentazione e supporto agli utenti.

## Funzionalità dell’applicativo originale

- Anagrafiche, lotti e aliquote identificabili.
- Inventario, scadenze, disponibilità e posizioni di stoccaggio.
- Ricette, ingredienti, preparazioni e tracciabilità delle quantità.
- Report, stampa etichette, consultazione di documentazione e integrazione con LIMS.

## Tecnologie

Microsoft Access, VBA, query relazionali, SQL, maschere, report, barcode, integrazione LIMS.

## Materiale di portfolio

| File | Contenuto |
|---|---|
| [Manuale utente](docs/MANUALE_UTENTE.md) | Flusso e funzioni dell’applicativo originale, generalizzati. |
| [Scheda tecnica](docs/SCHEDA_TECNICA.md) | Modello funzionale, logica, controlli e limiti. |
| [Demo interattiva HTML](demo/index.html) | Ricostruzione autonoma, con dati sintetici. Scaricare e aprire il file nel browser. |

### Come provare la demo

Registra un lotto sintetico, consulta l’inventario e crea una preparazione a partire da due lotti. La demo controlla la scadenza, i duplicati e le quantità disponibili; registra il consumo e il legame con la preparazione.

1. Scaricare `demo/index.html` dal repository.
2. Aprirlo con un browser desktop moderno; non richiede installazione, server o credenziali.
3. Modificare i dati sintetici e verificare i risultati. Ricaricando la pagina si ripristinano i dati iniziali.

## Competenze dimostrate

Modellazione relazionale, analisi del processo, tracciabilità, validazione dei dati, progettazione dell’interfaccia, documentazione.

## Riservatezza e limiti

L’originale Access dipende da configurazioni, anagrafiche e integrazioni aziendali. Gli export VBA e il manuale hanno consentito una ricostruzione statica; l’ACCDB non è stato eseguito. Nessun ACCDB, schema fisico o codice originale viene distribuito qui.

La demo è una nuova ricostruzione realizzata con supporto IA per il portfolio nel dicembre 2026; non è il software aziendale originale. Nessun dato reale, segreto, infrastruttura o codice aziendale è stato trasferito.
