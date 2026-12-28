# Gestionale EDD — controllo e riconciliazione delle codifiche — Scheda tecnica

**Autore del progetto originale:** Christian Pegoraro. **Edizione portfolio:** dicembre 2026.

## Architettura funzionale originale (generalizzata)

Ridurre la ricerca manuale e gli errori nelle associazioni tra codici esterni e parametri interni nei tracciati elettronici dei risultati.

**Tecnologie dell’originale:** Excel, VBA, SQL, ADODB, UserForm, HTTP/JSON, sincronizzazione cloud e database relazionale.

```mermaid
flowchart LR
 A[Segnalazione] --> B[Da valutare]
 B -->|PUSH| C[File condiviso]
 C --> D[Valutazione PM o laboratorio]
 D -->|PULL| E[Codifica ricevuta]
 E --> F{Controllo}
 F -->|Valida| G[Upload DB]
 F -->|Non certa| B
 G --> H[Storico richieste]
```

## Modello concettuale

| Entità logica | Responsabilità |
|---|---|
| Segnalazione | Identificativo esterno e informazioni di contesto. |
| Mapping | Associazione fra valore esterno e parametro interno. |
| Richiesta | Stato della valutazione, esito e data. |
| Aggiornamento | Codifica validata e registrazione dell’intervento. |
| File condiviso | Scambio bidirezionale di dati tra ruoli. |

Non è una riproduzione dello schema fisico o di tabelle aziendali.

## Logica e controlli

Controlli preliminari, ricerca candidati, duplicati, eccezioni, conferme di scrittura. Il pulsante SINCRONIZZA esegue PULL e poi PUSH; UPLOAD DB + Richieste è separato, con transazione DB e conferme di archiviazione Excel: non rappresenta una transazione unica tra DB e fogli. La demo rende esplicito il passaggio da ricevuta a validata prima di una scrittura simulata.

## Demo autonoma

La demo HTML simula SINCRONIZZA (prima PULL, poi PUSH), risposta del valutatore, controllo e upload con storico.

La nuova demo è un singolo file HTML/CSS/JavaScript contenente solo dati inventati e logica dimostrativa, senza persistenza: i dati esistono solo in memoria. Non richiede installazione o dipendenze esterne. I campi di testo sono resi in modo sicuro e le transizioni di stato sono controllate; non è un'applicazione di produzione.

### Casi di verifica

1. Premere UPLOAD DB senza codifiche validate: il caricamento deve essere bloccato.
2. Inviare una richiesta, selezionare la codifica nel ruolo PM/laboratorio, riceverla e validarla; eseguire upload e verificare lo storico.
3. Registrare una risposta senza corrispondenza certa: deve rimanere da chiarire ed essere esclusa dal caricamento.

## Copertura e limiti

Originale Excel/VBA analizzato staticamente, senza connessioni esterne, test di produzione o accessi al database. La demo non contiene credenziali, query aziendali o dati del committente.

I casi della demo sono verificabili separatamente dalle funzionalità dell’originale; non certificano la sua qualità o le prestazioni. Nessun dato di produzione, credenziale, endpoint o sorgente aziendale viene pubblicato.

## Fonti della ricostruzione

- Manuale utente originale (DOCX e PDF): struttura delle schede, flusso giornaliero e procedure operative.
- Guida di setup originale (PDF): configurazione multiutente, struttura delle integrazioni, generalizzata per il portfolio.
- Workbook originale Excel/VBA rev. 2: verifica statica dei moduli, eventi e controlli; chiarimenti dell’autore su SINCRONIZZA e storicizzazione.

I manuali originali non vengono distribuiti; sono stati utilizzati come fonti insieme al codice. La demo HTML è una ricostruzione didattica separata.
