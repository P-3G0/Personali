# Gestionale Polveri — Manuale utente
**Rintracciabilità dei filtri, registrazione delle tare/pesate e gestione delle richieste**  
Edizione portfolio 1.1 · 28 dicembre 2026 · Progetto originale: Christian Pegoraro

> **Ambito:** descrizione funzionale del workbook Excel/VBA rev. 5 fornito. Si riferisce all'interfaccia originale; non contiene dati di campioni o clienti, codici di strumenti, stampanti o percorsi aziendali. Gli esempi sono sintetici. Non costituisce una procedura analitica validata: tutte le misurazioni reali devono essere effettuate e registrate secondo le procedure applicabili.

## 1. Scopo

Il gestionale organizza il ciclo di vita dei filtri utilizzati nelle attività di campionamento e analisi gravimetrica: generazione del codice, preparazione/tara, disponibilità, assegnazione a un campione, pesate, controlli, archiviazione e richieste.

Il workbook contiene quattro aree operative:
| Foglio | Contenuto |
|---|---|
| GENERALE | Registro principale di campioni e filtri associati, pesate, stato, annotazioni e stoccaggio. |
| filtri disponibili | Inventario dei supporti, lotto, tipo, produttore, tare e informazioni operative. |
| Crea Filtri | Lista temporanea di generazione e stampa dei barcode. |
| attuale | Copia temporanea dell'elenco di accettazioni importato. |

## 2. Avvio e preparazione

1. Aprire il file Excel desktop nella postazione autorizzata. La macro di apertura predispone i fogli e mostra la maschera **Gestione Filtri**.
2. Verificare che il registro e l'anno siano corretti prima di inserire dati.
3. Per le attività di pesata aprire **Anagrafica** e compilare operatore, bilancia e, ove previsto, temperatura e umidità. Il formato numerico si adegua alla risoluzione prevista per la bilancia selezionata.
4. Verificare che lettore barcode e stampante siano disponibili nell'ambiente previsto. Non usare l'applicativo originale per prove su stampanti o infrastrutture reali senza autorizzazione.

> Le macro di manutenzione e archiviazione non sono funzioni ordinarie. Non usare automatismi che producono valori non acquisiti da una pesata effettiva; una misura simulata non è un valido dato analitico.

## 3. Creazione e preparazione dei supporti

```mermaid
flowchart TD
 A[Crea nuovi filtri] --> B[Genera identificativi]
 B --> C[Registra inventario e stampa etichette]
 C --> D[Registra tare reali]
 D --> E[Filtri disponibili]
 E --> F[Richiesta o assegnazione campione]
 F --> G[Pesate effettive e controllo]
 G --> H[Trasferimento / conferma inserimento]
 H --> I[Stoccaggio e storico]
```

### 3.1 Crea nuovi supporti

1. Dal menu selezionare **Crea NUOVI SUPPORTI**.
2. Selezionare il tipo di filtro e compilare produttore e lotto della confezione reale.
3. Definire quantità o intervallo iniziale/finale. Per i supporti con identificativi LIMS già previsti scegliere l'apposita modalità; non confondere la numerazione interna con quella del gestionale principale.
4. Premere **GENERA BARCODE** (o la versione LW). Il codice verifica la presenza del tipo, del lotto, del produttore e dell'estremo finale.
5. Il gestionale prepara la lista e la aggiunge all'inventario **filtri disponibili**. Nella numerazione ordinaria l'identificativo contiene l'anno, un prefisso e la parte progressiva; è prevista una gestione del passaggio oltre il limite di quattro cifre, con limiti nella sequenza dei prefissi. Verificare l'unicità prima di stampare.
6. Controllare numero di righe, intervallo e corrispondenza con i materiali, quindi usare **Stampa BC**. Il formato di etichetta dipende anche dal tipo di filtro.
7. Applicare le etichette ai supporti corretti. Se una stampa fallisce, non rigenerare l'intero lotto senza aver verificato le registrazioni già effettuate.

Esempio sintetico: 5 filtri dello stesso tipo, lotto DEMO-02. Atteso: cinque identificativi distinti, cinque anagrafiche coerenti e rispettive etichette.

### 3.2 Pesate nuovi supporti

1. Selezionare **Pesate NUOVI SUPPORTI**.
2. Compilare i dati operatore e bilancia; inserire le condizioni ambientali previste dalla maschera.
3. Cercare il barcode del supporto e registrare nel foglio le tare **misurate effettivamente**, nei campi previsti. L'evento del foglio associa data, strumento, operatore e anno di taratura quando si compila la pesata.
4. Verificare completezza e coerenza prima di considerare disponibile il filtro; registrare eventuali note tramite la funzione annotazione (doppio clic sulla colonna pertinente).
5. Non usare routine di compilazione automatica delle misure per colmare registrazioni mancanti.

## 4. Accettazione e attribuzione dei campioni

### 4.1 Registra nuovi campioni

1. Dal menu **Accettazione**, scegliere **Registra NUOVI CAMPIONI**.
2. Inserire/leggere il codice dell'accettazione nelle righe del registro GENERALE. Il foglio gestisce la normalizzazione di alcuni formati lunghi; verificare il codice prodotto.
3. Eseguire **Compila INFO CAMPIONI** e selezionare il file di accettazioni autorizzato nel selettore Excel.
4. Il file viene caricato nella scheda temporanea **attuale**. La ricerca per identificativo aggiorna le informazioni del campione, data e note (inclusa l'indicazione di bianco, quando rilevata).
5. Se l'accettazione è trovata lo stato può diventare **IN CORSO**; se non è trovata, **IN ATTESA**. Verificare file e codice prima di ripetere l'importazione.
6. Controllare eventuali campioni aggiuntivi o contrassegni di ripetizione secondo la procedura applicabile.

### 4.2 Compila informazioni supporti

1. Registrare il codice del filtro effettivamente assegnato al campione.
2. Avviare **Compila INFO SUPPORTI**. Il sistema ricerca la corrispondenza nell'inventario, recupera tipo, produttore, lotto, data, strumento, operatore e tare.
3. Controllare la corrispondenza fisica e i valori riportati in GENERALE. L'operazione svuota i campi del filtro utilizzato dall'inventario disponibile e riordina l'elenco: non ripeterla per un filtro già assegnato senza verifica.
4. Usare **Check FOGLI DI LAVORO** per verificare la disponibilità dei documenti di lavoro collegati; il doppio clic sul codice può richiamare il foglio associato. Eventuali documenti mancanti devono essere segnalati.

## 5. Pesate dei campioni e controllo

1. Dal menu **CAMPIONI**, scegliere **Pesate CAMPIONI**.
2. Impostare operatore e bilancia nel pannello Anagrafica. Se mancano informazioni obbligatorie il foglio richiede di compilarle.
3. Verificare identificativo campione, filtro e tare. Registrare le letture reali nel registro.
4. Il VBA applica formati numerici e formula di differenza tra medie di pesate e tare (con conversione in milligrammi quando i valori di partenza sono in grammi). Verificare la formula, l'unità e il dato di partenza nel contesto autorizzato.
5. La compilazione di determinati campi marca la riga **PESATO** e registra informazioni temporali e strumentali.
6. Consultare gli avvisi nella maschera di revisione/inserimento: sono previsti controlli su valori non positivi, bianchi e relazioni di coerenza fra frazioni di polveri. Gli avvisi non sono sostitutivi della validazione del metodo né autorizzano a correggere i pesi con valori arbitrari.
7. Per annotare una ripetizione, un'anomalia o un annullamento, utilizzare l'area pertinente e operare solo secondo la procedura di qualità.

### Stati operativi

| Stato | Significato |
|---|---|
| IN ATTESA | Accettazione non trovata nell'elenco importato o ancora da completare. |
| IN CORSO | Campione con informazioni di accettazione recuperate. |
| PESATO | Registrazione della pesata in uno dei flussi previsti. |
| PESATO(*) | Stato scritto dalla maschera di sistemazione dopo conferma di revisione. |
| INSERITO IN EG | Marcatura a seguito della conferma nella maschera Inserimento. |
| ANNULLATO / CHIUSO | Stato/annotazione del flusso di chiusura o annullamento previsto dal foglio. |

Gli stati sono indicatori di avanzamento, non una certificazione che le analisi siano corrette.

## 6. Conferma inserimento e stoccaggio

### Inserimento campioni EG
- Aprire **Inserimento campioni EG**. La maschera carica i campioni pesati e mostra dati correlati, risultati e segnalazioni di coerenza.
- Selezionare il campione, verificare ogni riga e trasferire/confrontare gli esiti con il sistema previsto dall'organizzazione secondo le procedure autorizzate.
- Solo dopo effettivo completamento usare **Preparativa completata**. La macro scrive lo stato **INSERITO IN EG** nel registro; non dimostra da sola che la trasmissione al sistema esterno sia avvenuta.

### Stoccaggio
- Indicare il numero della cassetta e confermare la generazione della relativa etichetta.
- Usare **Stoccaggio** per attribuire la cassetta corrente alle righe idonee prive di assegnazione.
- Controllare sul registro che solo i supporti effettivamente collocati siano associati a quel contenitore. Il codice seleziona righe sulla base di campi compilati: non attribuire automaticamente una cassetta se il contenuto fisico non risponde al registro.

## 7. Richiesta di supporti

1. Aprire **Richiesta SUPPORTI**.
2. Selezionare laboratorio, data, campionatore/utente di destinazione e dati richiesti per la consegna.
3. Leggere il codice del filtro. Il gestionale lo cerca nell'inventario e registra il riferimento della richiesta; esiste una modalità specifica per supporti destinati ad altre analisi.
4. Controllare tipo e quantità riepilogati, scegliere la stampante e usare **STAMPA**.
5. Verificare l'etichetta e lo stato dell'inventario prima della consegna. L'assenza del codice nell'inventario richiede verifica, non creazione estemporanea del record.

## 8. Fine anno e funzioni riservate

Il sistema prevede procedure di archiviazione annuale con copia del file, riallineamento dei progressivi e rimozione di righe dal registro operativo secondo condizioni presenti nel codice. Sono operazioni potenzialmente irreversibili sul file corrente e riservate alla manutenzione autorizzata dopo verifica di archivio, copia di sicurezza, anno e criteri di conservazione. Il manuale non fornisce istruzioni di modifica o eliminazione massiva.

Le routine di completamento/messa a punto che generano valori simulati sono **escluse dall'uso operativo**; non vanno eseguite su dati analitici reali. L’autore ha confermato il 28 dicembre 2026 che tali routine erano destinate esclusivamente ai test. Un’eventuale demo deve separarle dal flusso di lavoro reale, utilizzando esclusivamente dati sintetici chiaramente identificati.

## 9. Risoluzione problemi e collaudo

| Problema | Azione |
|---|---|
| Barcode non trovato | Verificare lettura e inventario; non ripetere un'assegnazione già eseguita. |
| Campione in attesa | Controllare l'elenco accettazioni importato. |
| Pesate senza metadati | Completare l'anagrafica dello strumento/operatore e verificare i record. |
| Risultato anomalo | Conservare i valori misurati; verificare metodo e ripetizione autorizzata. |
| Foglio di lavoro assente | Segnalare al referente e controllare il riferimento. |
| Stampante non disponibile | Verificare coda e formato; evitare duplicati di registrazione. |

| Caso di test sintetico | Esito da verificare |
|---|---|
| Generazione di cinque filtri | Cinque codici univoci e dati di lotto coerenti. |
| Registrazione tare | Metadati associati alla lettura. |
| Ricerca campione presente/assente | IN CORSO / IN ATTESA coerenti. |
| Abbinamento filtro a campione | Dati e tare trasferiti; filtro non più disponibile per altra assegnazione ordinaria. |
| Pesata con risultato noto | Formula coerente con ricalcolo manuale su dati sintetici. |
| Valore o relazione anomala | Segnalazione da verificare. |
| Conferma inserimento e cassetta | Stati e riferimenti coerenti con il registro. |

**Base di verifica:** 18 moduli VBA estratti dalla cartella rev. 5, in particolare GestioneFiltriATTCAM, CreaFiltri, Richieste, Inserimento, Anagrafica, Sistemazione, eventi dei fogli e moduli 1–7. Analisi statica; nessuna macro eseguita, nessuna connessione o stampa effettuata.
