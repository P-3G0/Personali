# Stampa Barcode — utilità per etichette di laboratorio — Scheda tecnica

**Autore del progetto originale:** Christian Pegoraro. **Edizione portfolio:** dicembre 2026.

## Architettura funzionale originale (generalizzata)

Sostituire la preparazione manuale e ripetitiva delle etichette di controllo con una coda strutturata di identificativi, quantità e descrizioni.

**Tecnologie dell’originale:** Excel, VBA, UserForm, barcode, gestione file di stampa, interfaccia operativa.

```mermaid
flowchart LR
 A[Seleziona contesto] --> B[Configura etichetta]
 B --> C[Valida e accoda]
 C --> D{Conferma}
 D -->|Annulla| C
 D -->|OK| E[Output di stampa]
 E --> F[Controllo esito]
```

## Modello concettuale

| Entità logica | Responsabilità |
|---|---|
| Configurazione | Tipologia e informazioni di etichetta. |
| Identificativo | Codice associato all’elemento da riconoscere. |
| Coda stampa | Record, copie e ordine. |
| Conferma | Decisione utente prima dell’output. |

Non è una riproduzione dello schema fisico o di tabelle aziendali.

## Logica e controlli

Campi obbligatori, quantità positive, identificativi non duplicati nella demo, conferma esplicita. Il difetto originale del ramo Annulla è stato corretto in una copia privata mediante uscita anticipata dalla Sub; analisi statica completata, verifica in Excel ancora aperta. Nella demo HTML, Annulla interrompe l’invio simulato senza alterare la coda.

## Demo autonoma

Aggiungi etichette sintetiche, modifica il numero di copie, osserva l’anteprima Code 39 e prova conferma/annullamento. Non invia nulla a stampanti reali.

La nuova demo è un singolo file HTML/CSS/JavaScript contenente solo dati inventati e logica dimostrativa, senza persistenza: i dati esistono solo in memoria. Non richiede installazione o dipendenze esterne. I campi di testo sono resi in modo sicuro e le transizioni di stato sono controllate; non è un'applicazione di produzione.

### Casi di verifica

1. Aggiungere un codice valido con due copie; tentare lo stesso codice e verificare che sia rifiutato.
2. Premere Conferma stampa simulata, quindi Annulla: la coda e il contatore invii devono restare invariati.
3. Confermare OK: il numero di copie viene registrato nello storico e la coda si svuota.

## Copertura e limiti

Nessun workbook originale né configurazione stampanti viene distribuita. Anteprima grafica Code 39 non collaudata con scanner; nessuna stampa fisica o driver viene invocato.

I casi della demo sono verificabili separatamente dalle funzionalità dell’originale; non certificano la sua qualità o le prestazioni. Nessun dato di produzione, credenziale, endpoint o sorgente aziendale viene pubblicato.

## Fonti della ricostruzione

- Workbook Excel/VBA rev. 5: analisi statica degli otto moduli estratti, comprese le UserForm e le routine di composizione delle etichette.
- Chiarimento dell’autore sul comportamento di Annulla e verifica statica della correzione in una copia privata.

Non è stato individuato un manuale utente originale separato tra i materiali forniti. Il manuale del portfolio è stato redatto ricostruendo il flusso dal VBA; non è il software originale né un collaudo in Excel.
