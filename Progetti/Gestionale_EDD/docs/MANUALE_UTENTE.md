# Gestionale EDD — Manuale utente
**Controllo delle codifiche, riconciliazione delle anomalie e rigenerazione dei tracciati**  
Edizione portfolio 1.2 · 28 dicembre 2026 · Progetto originale: Christian Pegoraro

> **Ambito:** guida al flusso originale, ricostruita dal workbook VBA rev. 2 fornito, dal manuale operativo e dalla guida di configurazione. Identificativi, enti e dati sono generalizzati. La demo pubblica Excel a formule, già esistente, non riproduce le integrazioni di produzione e ha una guida separata.

## 1. Scopo e concetti

Un Electronic Data Deliverable (EDD) contiene dati di progetto e risultati da consegnare a un committente. Una Value Valid List (VVL) è un elenco di valori/codici ammessi. Quando una codifica non coincide con quella attesa, il tracciato può essere rifiutato.

L'applicativo raccoglie segnalazioni da posta o file, confronta codifiche esterne con riferimenti locali e anagrafiche di sistema, propone i casi da analizzare, permette l'associazione verificata, conserva lo storico e organizza le richieste da inviare e i tracciati da rigenerare.

| Termine | Significato |
|---|---|
| SDG | Identificativo del progetto/gruppo di dati da elaborare. |
| Ambito | Campo o categoria della codifica da controllare. |
| VNA | Valore non ammesso che ha generato la segnalazione. |
| ParamID | Identificativo del parametro; solo questa tipologia è trattata dalla funzione di esclusione. |
| CAS | Identificativo chimico di una sostanza, quando applicabile. |
| Mapping | Associazione fra valore esterno, riferimento interno e descrizioni. |

## 2. Prima di iniziare

Aprire una copia autorizzata del gestionale in Excel desktop, con configurazioni e permessi forniti dall'IT. Verificare disponibilità dell'archivio di riferimento, della posta di servizio e delle integrazioni approvate. L'applicativo identifica l'utente Windows per determinare la configurazione individuale. Non modificare collegamenti o credenziali autonomamente.

La maschera principale presenta **quattro schede**. Filtri per SDG, sistema, tipo e azione permettono di concentrarsi su un sottoinsieme; il codice ricalcola le opzioni disponibili e consente di azzerare le selezioni con doppio clic.

## 3. Mappa dei fogli

| Foglio/area | Uso |
|---|---|
| Segnalazioni | Coda principale delle anomalie strutturate. |
| Segnalazioni_altro | Messaggi non riconducibili al formato strutturato. |
| Lista VVL / VVLLW | Riferimenti esterni e corrispondenze locali. |
| KEY + DESCRIPTION | Banco di lavoro per le codifiche da analizzare. |
| VVL Aggiornate | Registro delle associazioni aggiornate. |
| Richieste | Casi da sottoporre a verifica o al committente. |
| Componenti e sinonimi | Estrazioni per la ricerca e il confronto. |
| Project_ParamID_Methods | Diagnostica degli elementi di progetto. |
| EDD | Visualizzatore temporaneo del tracciato importato. |
| Ambiti e supporto | Configurazioni e foglio ausiliario: non modificare durante l'uso ordinario. |

Il foglio di supporto EDD è nascosto nell'originale. I fogli di configurazione non fanno parte del materiale pubblico.

## 4. Flusso standard di lavoro

```mermaid
flowchart TD
 A[Importa posta o file EDD] --> B[Controlla segnalazioni]
 B --> C[Check VVL]
 C --> D{Esito}
 D -->|Codificato| E[Pronto se tutte le anomalie risolte]
 D -->|Da analizzare| F[Check VVL: ricerca e associa]
 D -->|In attesa o dubbio| G[Da valutare / Richieste]
 F --> H[Verifica e aggiornamento autorizzato]
 H --> C
 G --> I[Esporta richiesta]
 I --> L[Importa risposta validata]
 L --> F
 E --> M[Da Rigen: crea lista]
```

## 5. Scheda 1 — Segnalazioni

### Importare nuovi errori

**Importa MAIL**
1. Controllare che la casella e il collegamento d'importazione personale siano configurati dal supporto.
2. Avviare il comando. Il modulo importa e struttura i messaggi, distingue le segnalazioni discorsive e utilizza i riferimenti disponibili per evitare ripetizioni.
3. Leggere il rapporto di fine elaborazione. Se è raggiunto il limite del ciclo o si verifica un errore, verificare il riepilogo prima di ripetere l'operazione.

**Importa EDD**
1. Aprire il comando per importare errori da file. La routine può suggerire progetti con errori rilevati a sistema.
2. Confermare gli SDG da importare o indicare quelli manuali nel formato richiesto; compilare eventuali note.
3. Leggere la lista dei file trovati, ignorati e non trovati.
4. Verificare che i nuovi record appartengano al progetto corretto: il file di importazione degli errori non coincide con la funzione Leggi EDD per ispezione.

### Controllare la coda

- Filtrare per SDG, sistema, tipo di anomalia e azione.
- Usare **Check VVL**: il codice carica mappe di riferimento in memoria, confronta le segnalazioni e recupera anche elementi già presenti nello storico o nelle richieste.
- Leggere il riepilogo; i casi da approfondire vengono trasferiti nel banco di lavoro senza duplicare i record già riconosciuti.
- **Leggi EDD** consente l'ispezione del file grezzo selezionato: si carica in un foglio temporaneo e si possono scegliere colonne di interesse.
- **Project ParamIDMethods** estrae gli elementi associati agli SDG selezionati per la diagnostica.
- **Importa VVL** importa le risposte validate ricevute; rileva anche alcuni record già noti o già richiesti.

### Stati e azioni

I codici numerici interni rilevati nelle macro non sono una certificazione del risultato; leggere anche l'azione testuale.

| Stato rilevato | Interpretazione operativa |
|---|---|
| 1 | Caso non completamente risolto: codifica mancante/incoerente da analizzare. |
| 2 | Codifica già inoltrata come richiesta; in attesa di risposta. |
| 3 | Codifica riconosciuta/implementata secondo le regole del controllo. |

Il controllo distingue, ad esempio, il caso di una VVL presente nell'elenco ma non correttamente codificata nel gestionale da quello di una VVL assente anche nei riferimenti.

**Escludi** è un aggiornamento dell'archivio delle esclusioni, riservato ai casi autorizzati e validi per ParamID. Non usarlo per nascondere anomalie incerte: verificare motivo, tipo e autorizzazione. L'effetto è persistente.

## 6. Scheda 2 — Check VVL

1. Selezionare il valore da analizzare nella lista di sinistra.
2. Consultare i candidati nella lista di destra e cercare descrizioni, sinonimi o riferimenti pertinenti.
3. **Download DB** consulta le anagrafiche disponibili e può segnalare parametri non presenti o sinonimi da verificare.
4. **Cerca per CAS (Web)** può ricercare l'identificativo chimico a partire dal nome; verificare la sostanza, non fidarsi di una corrispondenza solo testuale. Nessun dato riservato deve essere inserito in servizi esterni non autorizzati.
5. **Associa** collega il codice anomalo al risultato selezionato. La routine richiede una selezione valida in entrambe le liste.
6. Se la corrispondenza non è certa, scegliere **Da valutare** o **Aggiungi a Richieste**. Non forzare un'associazione per ridurre la coda.
7. **Allinea CAS** individua incongruenze; eventuali aggiornamenti richiedono conferma e verifica.
8. **UPLOAD DB + Richieste** è la fase di scrittura autorizzata: dopo aver completato i controlli, carica nel database le codifiche corrette e gestisce lo storico sui fogli Excel. Il foglio **Richieste** permette di ricostruire cosa è stato gestito e quando, mentre **VVL Aggiornate** conserva gli aggiornamenti da archiviare. Il VBA contiene transazioni con commit/rollback per le modifiche al database e conferme distinte per l’archiviazione Excel. Accertare separatamente il risultato del database e quello dello storico; non presumere un rollback congiunto di tutti i sistemi.
9. Eseguire nuovamente Check VVL per verificare lo stato, se necessario.

**Esempio sintetico:** il codice EXT-TEST-04 è noto nel repertorio esterno ma non associato al parametro INT-TEST-08. La ricerca propone più risultati. Selezionare quello corretto soltanto dopo il riscontro della descrizione e degli eventuali identificativi chimici; in caso dubbio, inviare a richiesta.

## 7. Scheda 3 — EDD da rigenerare

1. Dalla scheda Segnalazioni, scegliere **Da Rigen**.
2. Il codice raggruppa gli errori per SDG: la presenza di una riga non risolta impedisce, secondo i criteri implementati, di considerare il gruppo pronto. Vengono esclusi i gruppi già trattati secondo lo stato registrato.
3. Verificare gli SDG elencati e le informazioni di contesto. Selezionare quelli da affidare al reparto competente.
4. Premere **Crea Lista**; indicare eventuali note e scegliere la destinazione autorizzata.
5. Viene generato un file testuale formattato per la rigenerazione/rielaborazione e sono aggiornati i riferimenti di lavorazione. La macro non costituisce da sola conferma dell'avvenuta rigenerazione del tracciato nel sistema esterno.
6. Verificare che il file contenga solo gli SDG selezionati; consegnarlo secondo il flusso approvato. Controllare l'eventuale nuovo esito al rientro.

## 8. Scheda 4 — Da chiedere

- Consultare i valori rimasti senza associazione certa.
- Selezionare le righe da includere oppure marcarle secondo la convenzione di selezione prevista.
- **Crea Richiesta** esporta un nuovo file Excel impaginato. L'annullamento del salvataggio mantiene le selezioni; dopo il salvataggio controllare la coda.
- Revisionare dati, descrizioni e destinatario prima di qualsiasi invio. La procedura non invia automaticamente il file al committente.
- Al ricevimento di una risposta validata, usare **Importa VVL** e riprendere la verifica.

## 9. Sincronizzazione multiutente

Il comando **SINCRONIZZA** supporta la collaborazione fra il gestore delle codifiche, i Project Manager (PM) e il laboratorio attraverso un file condiviso su Google Drive. Il fine è scambiare le codifiche **DA VALUTARE** e quelle già **VALUTATE**, evitando di confondere la valutazione con la scrittura nel database.

- **PULL:** acquisisce da Google Drive gli aggiornamenti effettuati, comprese le codifiche valutate da PM o laboratorio, e li fonde nei fogli Excel del gestionale, rendendoli disponibili per i controlli e il successivo caricamento nel database.
- **PUSH:** aggiorna il file condiviso in Google Drive con i dati locali, comprese le nuove codifiche da sottoporre a valutazione da parte di PM o laboratorio.

Il codice esegue prima PULL e poi PUSH, sincronizzando le aree Lista VVL, VVL Aggiornate e Richieste e confrontando chiavi di record. Una risposta dei valutatori non equivale ancora a una scrittura nel database: dopo aver verificato le codifiche, usare **UPLOAD DB + Richieste** per l’aggiornamento autorizzato e la storicizzazione.

**Flusso sintetico:** anomalia → DA VALUTARE → PUSH sul file condiviso → valutazione PM/laboratorio → PULL nel gestionale → controlli → UPLOAD DB + Richieste → storico.

1. Prima della sincronizzazione salvare secondo la procedura operativa e non lavorare simultaneamente sulle stesse righe.
2. Avviare il comando e attendere il riepilogo.
3. Controllare le nuove codifiche da valutare nel file condiviso e le codifiche valutate ricevute nel gestionale; verificare eventuali errori di rete e gli aggiornamenti effettivi. Il messaggio finale non sostituisce la verifica di ciascuna integrazione in caso di avvisi.
4. Se il conflitto persiste, chiedere assistenza invece di sovrascrivere manualmente gli archivi.

## 10. Problemi frequenti e azioni

| Situazione | Cosa fare |
|---|---|
| Nessun record importato | Controllare filtri, disponibilità sorgente e file; consultare il riepilogo. |
| Codifica non presente | Analizzare i riferimenti e, se non verificabile, aggiungere a Richieste. |
| Codice duplicato | Verificare il contesto e lo storico; non eliminare record senza autorizzazione. |
| Errore di connessione | Non ripetere scritture alla cieca; accertare se l'operazione è stata applicata. |
| SDG assente dalla rigenerazione | Controllare tutte le anomalie del gruppo e gli stati precedenti. |
| Esportazione annullata | Verificare che la selezione sia ancora disponibile e ripetere solo se necessario. |

## 11. Collaudo su dati sintetici

| Caso | Atteso |
|---|---|
| Codice noto e correttamente associato | Classificazione risolta; tracciamento del riferimento. |
| Codice presente ma discordante | Inoltro all'analisi. |
| Codice sconosciuto o ambiguo | Richiesta o valutazione, nessuna associazione automatica incerta. |
| Importazione ripetuta | Nessuna duplicazione dei casi riconosciuti, da verificare. |
| Gruppo con un errore non risolto | Non pronto per rigenerazione. |
| Salvataggio lista richieste annullato | Selezioni conservate. |
| Connessione simulata interrotta | Verifica dello stato di database, file e sincronizzazione. |

**Base di verifica:** workbook rev. 2 (22 moduli VBA, inclusa maschera), manuale operativo e guida setup forniti. Riferimenti funzionali: M00–M07, UserForm1. Non è stato eseguito VBA; i casi di collaudo sono proposti, non verificati a runtime. Le procedure amministrative di pulizia permanente del database, gli endpoint, l'alberatura specifica e le configurazioni aziendali non sono incluse nel portfolio pubblico.
