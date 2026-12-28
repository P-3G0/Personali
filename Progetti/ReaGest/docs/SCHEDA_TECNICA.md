# ReaGest — gestione materiali e preparazioni — Scheda tecnica

**Autore del progetto originale:** Christian Pegoraro. **Edizione portfolio:** dicembre 2026.

## Architettura funzionale originale (generalizzata)

Centralizzare le informazioni sui materiali di riferimento, sostituendo registri eterogenei e riducendo il rischio di perdere il collegamento tra un lotto, un contenitore fisico e una preparazione.

**Tecnologie dell’originale:** Microsoft Access, VBA, query relazionali, SQL, maschere, report, barcode, integrazione LIMS.

```mermaid
flowchart LR
 A[Anagrafica materiale] --> B[Lotto e aliquote]
 B --> C[Inventario e scadenze]
 D[Ricetta] --> E[Preparazione]
 C --> E
 E --> F[Registra ingredienti e consumi]
 F --> G[Report ed etichette]
```

## Modello concettuale

| Entità logica | Relazione / responsabilità |
|---|---|
| Materiale | Modello anagrafico; riferimento per i lotti. |
| Lotto e aliquota | Identificazione univoca, disponibilità, ubicazione, scadenza. |
| Ricetta | Elenco ingredienti e quantità previste. |
| Preparazione | Riferimenti a ricetta e agli ingredienti realmente selezionati. |
| Utente e reparto | Ambito di accesso; ruoli e permessi. |

Non è una riproduzione dello schema fisico o di tabelle aziendali.

## Logica e controlli

Validazione campi obbligatori, verifica stato e disponibilità del contenitore, controllo ingredienti, gestione ruoli, transizioni di stato. L’aggiornamento delle anagrafiche di utenti e ubicazioni via LIMS è distinto dalle modifiche amministrative. La demo non replica autorizzazioni, importazioni amministrative né formule chimiche reali.

## Demo autonoma

Registra un lotto sintetico, consulta l’inventario e crea una preparazione a partire da due lotti. La demo controlla la scadenza, i duplicati e le quantità disponibili; registra il consumo e il legame con la preparazione.

La nuova demo è un singolo file HTML/CSS/JavaScript contenente solo dati inventati e logica dimostrativa, senza persistenza: i dati esistono solo in memoria. Non richiede installazione o dipendenze esterne. I campi di testo sono resi in modo sicuro e le transizioni di stato sono controllate; non è un'applicazione di produzione.

### Casi di verifica

1. Registrare un nuovo lotto e tentare di ripetere lo stesso identificativo: il duplicato deve essere rifiutato.
2. Selezionare due lotti distinti, disponibili e con quantità sufficienti; confermare. Verificare che siano scalate le quantità e creato il registro.
3. Richiedere un consumo superiore alla disponibilità: nessuna preparazione o modifica dell’inventario.

## Copertura e limiti

L’originale Access dipende da configurazioni, anagrafiche e integrazioni aziendali. Gli export VBA e il manuale hanno consentito una ricostruzione statica; l’ACCDB non è stato eseguito. Nessun ACCDB, schema fisico o codice originale viene distribuito qui.

I casi della demo sono verificabili separatamente dalle funzionalità dell’originale; non certificano la sua qualità o le prestazioni. Nessun dato di produzione, credenziale, endpoint o sorgente aziendale viene pubblicato.

## Fonti della ricostruzione

- Manuale tecnico-operativo originale (DOCX), dedicato alle maschere, sottomaschere, controlli e codice del sistema di gestione reagenti.
- Tredici esportazioni testuali delle maschere Access/VBA e documentazione dello schema relazionale; analisi statica.
- Chiarimenti dell’autore sull’aggiornamento delle anagrafiche dal LIMS.

Il progetto pubblico generalizza queste fonti; il manuale completo originale e i sorgenti aziendali non sono distribuiti. Il VBA incorporato nel file ACCDB non è stato eseguito né estratto direttamente.
