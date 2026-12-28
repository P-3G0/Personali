# Gestionale Polveri — tracciabilità dei filtri — Scheda tecnica

**Autore del progetto originale:** Christian Pegoraro. **Edizione portfolio:** dicembre 2026.

## Architettura funzionale originale (generalizzata)

Organizzare il ciclo operativo dei filtri usati nel campionamento e nell’analisi gravimetrica, mantenendo identificativi, lotti, campioni, misurazioni e stato in un flusso coerente.

**Tecnologie dell’originale:** Excel, VBA, UserForm, barcode, validazione di dati numerici e registri operativi.

```mermaid
flowchart LR
 A[Genera filtro] --> B[Registra tara]
 B --> C[Assegna campione]
 C --> D[Registra pesata]
 D --> E{Controlli}
 E -->|Coerente| F[Archivia]
 E -->|Anomalia| D
```

## Modello concettuale

| Entità logica | Responsabilità |
|---|---|
| Filtro | Identificativo, lotto, tipo, stato. |
| Tara | Misurazione e contesto metrologico. |
| Campione | Associazione filtro/campione. |
| Pesata | Valori e controlli, calcolo della differenza. |
| Registro | Storico, archiviazione e richieste. |

Non è una riproduzione dello schema fisico o di tabelle aziendali.

## Logica e controlli

Controlli stato, campi obbligatori, progressivi, precisione della bilancia e coerenza delle misurazioni. Le procedure originali di simulazione erano dedicate esclusivamente ai test, come confermato dall’autore; non sono usate per valori operativi. La demo richiede valori manuali sintetici e non riproduce il metodo analitico completo.

## Demo autonoma

Crea un filtro sintetico, inserisci manualmente la tara e il campione, registra la pesata e archivia. Il delta semplificato in mg è la differenza tra pesata e tara in grammi × 1000.

La nuova demo è un singolo file HTML/CSS/JavaScript contenente solo dati inventati e logica dimostrativa, senza persistenza: i dati esistono solo in memoria. Non richiede installazione o dipendenze esterne. I campi di testo sono resi in modo sicuro e le transizioni di stato sono controllate; non è un'applicazione di produzione.

### Casi di verifica

1. Generare un filtro e tentare di pesarlo prima di registrare la tara: operazione bloccata.
2. Registrare tara 0,125 g, campione e pesata 0,140 g: differenza attesa pari a 15 mg.
3. Tentare una pesata minore della tara e verificare che non alteri lo stato; correggere e archiviare.

## Copertura e limiti

La demo è didattica e non valida procedure analitiche o risultati reali. L’originale Excel/VBA è stato esaminato staticamente; non sono state eseguite macro, bilance, stampe o integrazioni.

I casi della demo sono verificabili separatamente dalle funzionalità dell’originale; non certificano la sua qualità o le prestazioni. Nessun dato di produzione, credenziale, endpoint o sorgente aziendale viene pubblicato.

## Fonti della ricostruzione

- Workbook Excel/VBA rev. 5: analisi statica dei 18 moduli estratti, delle UserForm e dei registri.
- Chiarimento dell’autore: routine di generazione di valori simulati destinate esclusivamente ai test.

Non è stato individuato un manuale utente originale separato tra i materiali forniti. Il manuale del portfolio è stato redatto ricostruendo il flusso dai sorgenti; non costituisce un collaudo del software.
