# ReaGest — Manuale utente
**Gestione dei materiali di riferimento, reagenti e preparazioni di laboratorio**  
Edizione portfolio 1.1 · 28 dicembre 2026 · Progetto originale: Christian Pegoraro

> **Ambito:** descrizione funzionale dell'applicativo originale sulla base del manuale fornito e dei sorgenti Access/VBA esportati. I dati degli esempi sono inventati. Non è un software distribuito né una procedura qualità validata: l'uso in produzione richiede un ambiente autorizzato, configurazione e verifiche del responsabile.

## 1. A cosa serve

ReaGest centralizza l'anagrafica dei materiali, l'esistenza fisica dei flaconi, le scadenze, le ricette e il registro delle preparazioni. Consente di collegare la preparazione agli ingredienti e ai lotti che l'hanno generata, consultare certificati e schede di sicurezza, produrre report ed etichette.

| Termine | Significato |
|---|---|
| Primario | Materiale di riferimento o reagente acquistato, identificato con modello, lotto e certificato. |
| Secondario | Materiale prodotto internamente a partire da ingredienti e ricette. |
| Giornaliero | Preparazione con gestione e consultazione per data. |
| Aliquota | Singolo contenitore fisico appartenente a un materiale/lotto. |
| Template | Modello anagrafico riutilizzabile; non coincide con un lotto. |
| Ricetta / batch | Specifica master con ingredienti; il batch raggruppa ricette correlate. |
| Storage location | Posizione logistica assegnata al contenitore. |
| SDS | Scheda di sicurezza del materiale. |

## 2. Accesso e menu principale

1. Aprire l'applicativo Access dalla postazione autorizzata.
2. Verificare che il nome dell'operatore, il reparto e l'ambiente visualizzati siano corretti. Il programma riconosce l'utente Windows e carica il reparto assegnato.
3. Controllare le liste dei **materiali in scadenza** e **scaduti**. Il controllo considera le scadenze del certificato e del laboratorio; la più restrittiva è determinante quando entrambe sono applicabili.
4. Scegliere la funzione dal menu: Primari, Secondari, Giornalieri, Preparazioni, Modifica preparazioni, Ricette o anagrafiche.
5. Per trovare un materiale specifico, usare la ricerca materiale/documenti con il suo identificativo. Aprire il dettaglio oppure consultare il certificato/SDS collegato, se disponibile.

Il profilo e il reparto determinano le funzioni accessibili. Le attività di configurazione sono riservate ai soggetti autorizzati; la modalità sola lettura impedisce le normali modifiche. Non condividere l'account di un altro operatore.

## 3. Consultare l'inventario — Primari e Secondari

1. Dal menu, selezionare **Gestione Materiali Primari** o **Gestione Materiali Secondari**.
2. Verificare il reparto e impostare uno o più filtri: modello/template, gruppo, componente, fornitore (ove pertinente), materiale/ricetta, scadenza.
3. Premere **Cerca**. La ricerca globale per ID, nome, ID gestionale o ricetta può aggiornarsi automaticamente mentre si digita. In alternativa, leggere il barcode del materiale.
4. Selezionare un risultato: le viste correlate mostrano anagrafica, aliquote e caratteristiche dei componenti.
5. Usare **Annulla** sul singolo filtro o **Annulla TUTTO** per tornare alla visualizzazione generale.

| Vista | Informazioni da controllare |
|---|---|
| Materiale | ID, nome, categoria, lotto, produttore, scadenze e documenti. |
| Aliquote | Identificativo univoco, stato, apertura/fine utilizzo, operatore e posizione. |
| Componenti | Identità dei componenti, concentrazioni/unità, eventuali limiti e CAS. |

Non confondere il codice del materiale padre con quello dell'aliquota. Per registrare un'operazione fisica selezionare il contenitore esatto.

## 4. Registrare un nuovo materiale primario

1. Aprire la gestione dei primari e scegliere **New PRIMARIO da Templato**.
2. Selezionare il modello corretto. Se non esiste, la creazione di un nuovo modello è attività riservata.
3. Compilare i dati richiesti dalla maschera **Nuovo MDR**: lotto, quantità/confezione, numero di aliquote, scadenza del certificato, posizione (stanza e storage), dati/documenti del materiale.
4. Allegare il certificato di analisi e la SDS, se previsti. Controllare che i PDF siano quelli del lotto/prodotto fisico.
5. La funzione **Data Default** è utilizzabile solo per i materiali per i quali è consentito non indicare una scadenza fissa in quella fase. Attenersi alle regole qualità; non usarla per superare dati mancanti.
6. Selezionare il formato e la stampante associata al reparto, ove necessario.
7. Controllare i dati e scegliere **CREA**. L'applicativo registra il materiale e le aliquote collegate e prevede l'emissione delle etichette. Verificare l'esito prima di ripetere l'operazione.
8. Tornare all'inventario, cercare il lotto nuovo e confrontare numero di contenitori, identificativi, documenti e ubicazione con il materiale reale.

**Esempio sintetico:** modello DEMO-STANDARD, lotto LOT-DEMO-01, tre flaconi, ripiano DEMO-A. Il risultato atteso è un materiale con tre aliquote distinguibili; non tre anagrafiche indipendenti.

## 5. Ciclo di vita di un'aliquota

### Aperta per utilizzo

1. Ricercare il materiale e selezionare l'aliquota in scorta.
2. Premere **Apri Aliquota**. Il codice controlla la presenza di un'aliquota già aperta e può bloccare una seconda apertura incompatibile.
3. Verificare e confermare la scadenza di laboratorio proposta e la data di certificato. Non sovrascrivere una scadenza per rendere utilizzabile un materiale non conforme.
4. Verificare stato, data e operatore registrati.
5. Stampare l'etichetta se richiesta e confrontarla con il contenitore.

### Fine utilizzo

1. Selezionare l'aliquota corretta e usare **Chiudi Aliquota** quando terminata.
2. Confermare se richiesto. Il sistema aggiorna lo stato e la data di fine utilizzo e prevede l'aggiornamento della testata padre in funzione delle aliquote ancora disponibili.
3. Verificare lo stato di materiale e contenitore. Non chiudere flaconi per i quali l'esaurimento non è stato accertato.

### Documenti e variazioni

Usare **Allega/Visualizza Certificato** e **Allega/Visualizza SDS**. Se il file manca o non è accessibile, non reinserire un collegamento arbitrario: identificare il documento e chiedere assistenza. La modifica delle scadenze è soggetta a controlli, anche sull'uso pregresso del materiale; un blocco non deve essere aggirato.

## 6. Dettaglio materiale e ricerca trasversale

Il dettaglio mostra identificativi, tipo, template, lotto, date, preparazione/ricetta se pertinenti, componenti, aliquote, note e collegamenti ai documenti. **Anteprima report** genera il riepilogo del materiale selezionato. Alcune modifiche sono riservate; la rimozione di un ingrediente non è una funzione di consultazione.

Per sapere dove viene utilizzato un reagente:
1. Aprire **Campi Applicazione**.
2. Scegliere tipo e materiale.
3. Consultare da un lato le aliquote disponibili, dall'altro le ricette che utilizzano il materiale.
4. Verificare che il materiale e il reparto selezionati siano corretti prima di usare i risultati per una decisione sulla disponibilità.

## 7. Preparazioni: dalla ricetta al lotto

```mermaid
flowchart TD
 A[Nuova preparazione] --> B[Bozza: ricetta o batch]
 B --> C[Controllo ingredienti e aliquote]
 C --> D{Materiale disponibile?}
 D -->|No| E[Verifica disponibilità e sblocco autorizzato]
 E --> C
 D -->|Sì| F[Conferma preparazione]
 F --> G[Inserimento misure effettive e calcolo]
 G --> H[Verifica dati e date]
 H --> I[Preparazione preparata]
 I --> J[Etichette e foglio di lavoro]
```

### 7.1 Creare e confermare la bozza

- Aprire **Preparazioni** e selezionare il reparto.
- Premere **Nuova Preparazione**. Viene assegnato un identificativo progressivo con data.
- Caricare una ricetta oppure aggiungere un batch di ricette. Le sottomaschere mostrano testata, materiali e ingredienti. Verificare le quantità teoriche e i riferimenti alle aliquote di partenza.
- Se il materiale necessario non è disponibile, la maschera **Materiale non disponibile** permette di esaminare le scorte e, se autorizzati, aprire un'aliquota. Se non c'è una soluzione valida, fermarsi.
- In stato di bozza si possono rimuovere ricette o annullare la preparazione nei limiti previsti. **Conferma Preparazione** passa allo stato confermato e limita le modifiche.

### 7.2 Registrare l'esecuzione

- Registrare nelle sottomaschere i prelievi, pesi/volumi e strumenti effettivamente utilizzati.
- **Calcola concentrazione** determina le concentrazioni reali in base agli ingredienti e alle conversioni gestite dal sistema. **Calcola prelievo** è il calcolo inverso rispetto alla concentrazione obiettivo. Verificare unità e risultati; il calcolo applicativo non sostituisce le regole del metodo e il controllo dell'operatore.
- Controllare scadenze, ingredienti, quantità, operatore ed eventuali note. Non inserire misure fittizie.
- Premere **Preparazione Preparata** soltanto dopo esecuzione e verifica. La registrazione finale aggiorna i materiali/aliquote e lo stato della preparazione.
- Usare **Stampa Barcode**, **Stampa Foglio di Lavoro** e report; controllare la corrispondenza tra identificativo a video e contenitore.

Gli stati Bozza, Confermato e Preparato/Evaso sono anche filtri per ritrovare una preparazione precedente. Non modificare retroattivamente dati per correggere un documento senza la procedura di qualità autorizzata.

## 8. Giornalieri, ricette e anagrafiche

| Funzione | Procedura |
|---|---|
| Giornalieri | Selezionare reparto e data; scegliere la preparazione; consultare dettagli e premere **Report**. |
| Ricette | Il responsabile crea una ricetta/batch, compila nome/alias barcode, tipo, unità, validità, aliquote, posizione e ingredienti; salva dopo controllo campi obbligatori. |
| Utenti | Manager autorizzato seleziona il reparto, associa l'utente, configura ruolo, sola lettura, default e stampanti; evita doppioni. |
| Strumenti | Scegliere tipo, compilare identificazione e caratteristiche richieste; registrare e consultare per reparto. |
| Unità di misura | Consultare unità FROM/TO e conversioni. Inserimenti o variazioni sono attività autorizzate; i fattori nulli sono rifiutati. |
| Produttori | Cercare prima per evitare duplicati; inserire un nuovo produttore con i dati richiesti. |
| Export | Il menu consente export in Excel di secondari, giornalieri e tabelle. Conservare solo nei percorsi consentiti. |

L’integrazione con il LIMS aziendale aggiorna le anagrafiche di riferimento di utenti e ubicazioni: le routine VBA consultano LabWare in sola lettura e inseriscono o aggiornano i corrispondenti record di ReaGest. Questa sincronizzazione è distinta dall’assegnazione manuale di ruoli e autorizzazioni.

L’importazione integrale delle ricette è un’attività di ripristino amministrativa potenzialmente distruttiva, non un normale comando utente; non è inclusa nella procedura operativa. Gli export mostrano una funzione separata che sostituisce le ricette a partire da un file Excel.

## 9. Risoluzione problemi

| Problema | Azione consigliata |
|---|---|
| Il materiale non compare | Controllare reparto, categoria, filtri, ID e stato; azzerare i filtri. |
| Non è possibile aprire l'aliquota | Verificare disponibilità, aliquota già aperta e date; rivolgersi al responsabile. |
| Il PDF non si apre | Verificare presenza e accessibilità del documento senza modificare collegamenti non autorizzati. |
| Pulsante non disponibile | Verificare ruolo, stato della preparazione e campi obbligatori. |
| Etichetta non stampata | Controllare stampante autorizzata, formato e coda prima di ripetere la stampa. |
| Calcolo incongruente | Verificare unità, ricetta, dati di partenza e conversioni; non confermare l'esito dubbio. |
| Errore database | Fermarsi, annotare messaggio/ID dell'operazione, verificare lo stato prima di un nuovo tentativo. |

## 10. Checklist di collaudo dimostrativo

| Caso sintetico | Esito da verificare |
|---|---|
| Ricerca con filtro e successivo azzeramento | Lista coerente con i filtri. |
| Nuovo lotto con tre aliquote | Identificativi univoci e associazioni al padre. |
| Tentativo di apertura incompatibile | Avviso e nessuna modifica involontaria. |
| Ricetta senza ingrediente disponibile | Segnalazione e nessuna chiusura non autorizzata. |
| Preparazione con unità diverse | Calcolo coerente con un risultato atteso indipendente. |
| Utente in sola lettura | Modifiche riservate non disponibili. |
| Report e barcode | Stesso identificativo su schermo e output. |

**Base di verifica:** manuale tecnico-operativo fornito; 13 esportazioni delle maschere Access con relative sottomaschere, albero delle maschere e schema relazionale. Analisi statica; database Access originale non eseguito e codice incorporato non estratto direttamente dal file ACCDB in questo ambiente. I test indicati sono da eseguire in demo, non risultati già ottenuti.
