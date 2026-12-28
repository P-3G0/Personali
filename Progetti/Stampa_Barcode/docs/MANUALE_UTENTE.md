# Stampa Barcode — Manuale utente
**Generazione di etichette per controlli strumentali, curve, campioni e stoccaggio**  
Edizione portfolio 1.2 · 28 dicembre 2026 · Progetto originale: Christian Pegoraro

> **Ambito:** applicativo Excel/VBA rev. 5. Il manuale ricostruisce il flusso originale leggendo i moduli e le maschere del workbook. Dati di esempio inventati; configurazioni di stampa, percorsi, codici di servizio e mappature reali non sono pubblicati. Il software originale non è una demo autonoma e non deve essere collegato a stampanti aziendali per una prova.

## 1. Scopo

L'applicativo sostituisce la compilazione manuale e ripetitiva delle etichette di laboratorio. Utilizza un catalogo di associazioni fra laboratorio, matrice, sistema, analisi, controlli e quantità. L'operatore sceglie la configurazione e prepara la lista della stampa con campi coerenti.

| Tipo | Destinazione |
|---|---|
| Retta | Punti della curva/serie di calibrazione. |
| QC | Controlli di qualità strumentali. |
| Campioni | Identificativi dei campioni con analisi e informazioni associate. |
| Cassetta | Etichetta di stoccaggio per una cassetta, matrice e solvente. |

L'applicativo contiene il foglio BARCODE con area di lavoro e tabelle di configurazione, una scheda di ricerca analisi e un'area di supporto per lo stoccaggio. Le tabelle sorgenti non vanno alterate dall'operatore ordinario.

## 2. Avvio

1. Aprire il workbook dalla postazione autorizzata. L'evento di apertura pulisce l'area temporanea, ordina i dati e mostra la UserForm principale **BARCODE**.
2. Selezionare **LABORATORIO**. La lista delle stampanti e le opzioni si aggiornano in funzione della scelta.
3. Selezionare **BARCODATRICE** tra quelle configurate e verificare formato e disponibilità.
4. Selezionare la matrice e il sistema applicabile, poi aprire l'elenco delle analisi.
5. Scegliere l'analisi: il gestore filtra il catalogo in base al contesto e carica in memoria i controlli previsti, le quantità standard e le note.
6. Se non compaiono matrici o analisi associate, verificare le selezioni; non sostituire arbitrariamente i codici di controllo.

## 3. Preparare controlli e punti di retta

```mermaid
flowchart TD
 A[Laboratorio e stampante] --> B[Matrice e sistema]
 B --> C[Analisi]
 C --> D{Tipo etichetta}
 D -->|Retta o QC| E[Compila controlli]
 D -->|Campioni| F[Compila campioni]
 E --> G[Verifica lista]
 F --> G
 G --> H[Stampa autorizzata]
 H --> I[Controlla output e lista]
```

### 3.1 Tutti i punti e controlli predefiniti

1. Selezionare l'analisi.
2. Spuntare le categorie desiderate: **Retta** e/o **Controlli**.
3. Lasciare vuoti i selettori del singolo punto/QC e i campi quantità se si desidera il numero standard del catalogo.
4. Premere **COMP CONTROLLI**.
5. La routine appende le righe alla lista di stampa con matrice, identificativi, tipo, quantità, analisi e note.
6. Controllare il numero di etichette per ogni riga prima di aggiungere altre richieste.

### 3.2 Personalizzare il numero di etichette

- Lasciare vuoto il selettore del singolo elemento e compilare la quantità per applicarla alla categoria prevista (controllare l'effetto sulle righe prodotte).
- Per un singolo punto di retta, selezionare il punto e indicarne la quantità.
- Per un singolo QC, selezionare il controllo e indicarne la quantità.
- Premere **COMP CONTROLLI** e verificare che la lista contenga esattamente il controllo desiderato; dopo la compilazione alcuni campi vengono azzerati e le categorie riattivate.

**Esempio sintetico:** analisi DEMO-A, matrice DEMO-M, due etichette per QC-DEMO-1. Verificare che la lista riporti una riga di QC con quantità 2, oltre a eventuali altre categorie selezionate. Per il solo QC deselezionare Retta prima della compilazione.

## 4. Preparare etichette campione

1. Immettere o predisporre nell'area di lavoro la serie di identificativi campione da etichettare nel campo dedicato. Non importare dati di clienti nel materiale dimostrativo.
2. Selezionare laboratorio, matrice, sistema e analisi corretti.
3. Se previsto, selezionare la **merceologia** o l'informazione accessoria.
4. Premere **COMP CAMPIONI**. Il codice completa le righe già contenenti identificativi non ancora compilati, con matrice, abbreviazione, quantità una per riga, analisi e informazione accessoria.
5. Verificare la continuità della lista, soprattutto se contiene righe vuote o richieste di stampa precedenti.

| Campo in lista | Uso |
|---|---|
| Matrice | Identificazione del contesto analitico. |
| Sigla / controllo | Campo stampabile specifico configurato per l'analisi. |
| Identificativo | Punto, QC o codice del campione. |
| Quantità | Numero di copie dell'etichetta. |
| Analisi e note | Testo associato; quando il dato accessorio è assente la routine usa la data per l'etichetta piccola. |

## 5. Stampa delle etichette

Prima di avviare qualunque stampa, controllare:
- destinazione autorizzata, formato e materiale disponibile nella stampante;
- corrispondenza fra barcode, analisi, matrice, note e supporti fisici;
- quantità desiderate e assenza di righe accidentali nella lista;
- eventuali stampe precedenti non ancora applicate ai contenitori.

La macro genera un file temporaneo con istruzioni per la stampante, lo copia verso la destinazione configurata per il numero di copie di ogni riga e rimuove il temporaneo. Alla conclusione la routine cancella l'area di lavoro prevista. Una riga senza l'identificativo di stampa interrompe il ciclo: non lasciare righe vuote in mezzo alla lista.

### Avvertenza sulla revisione analizzata

Nella revisione originale il messaggio **STAMPA** propone OK/Annulla con la frase che il file verrà chiuso dopo la stampa. Nel codice **entrambi i rami richiamano la stessa routine di stampa**: OK stampa e chiude il workbook senza salvare, mentre l'altro ramo stampa senza chiuderlo. Pertanto Annulla non è un vero comando di annullamento della stampa. L’autore ha confermato che si tratta di un errore: **Annulla** deve terminare immediatamente l’evento di stampa senza stampare, chiudere il file o alterare l’area di lavoro. La modifica è stata applicata al codice VBA incorporato in una copia privata del workbook e verificata mediante estrazione statica; l’originale resta invariato. Il comportamento non è ancora collaudato in Excel.

Non fare affidamento sul pulsante Annulla nella revisione originale. Prima di usare la copia corretta, verificare in Excel che Annulla non stampi e mantenga lista e file aperti. Durante il collaudo utilizzare un’anteprima locale o una destinazione virtuale, non una stampante di produzione.

Dopo una stampa autorizzata verificare fisicamente numero di copie, leggibilità dei codici, corrispondenza dei campi e assenza di duplicati. In caso di errore verificare la coda prima di ripetere.

## 6. Etichette per cassette di stoccaggio

1. Aprire **Stoccaggio rifiuti** (maschera Stoc_Rif nella versione originale).
2. Selezionare laboratorio e verificare la stampante.
3. Indicare il numero di cassetta, la matrice e il solvente previsti.
4. Controllare i campi. La funzione genera un'etichetta di formato diverso rispetto alle etichette piccole.
5. Dopo la stampa, la macro incrementa il progressivo cassetta e salva la cartella di lavoro. Verificare il progressivo successivo e non ristampare duplicati senza le opportune verifiche.

## 7. Aggiornamento catalogo e chiusura

Le opzioni di manutenzione consentono di consultare/riordinare le configurazioni e riaprire l'interfaccia. Sono destinate a operatori autorizzati. Non pubblicare password di interfaccia, associazioni reali, nomi stampante o percorsi di rete. Una modifica alle mappature può cambiare tutte le etichette generate per un'analisi.

La chiusura dell'interfaccia avviene mediante il comando previsto dalla maschera (la X di chiusura è intercettata). Conservare solo i dati che devono effettivamente essere salvati secondo la procedura operativa.

## 8. Problemi frequenti

| Situazione | Cosa verificare |
|---|---|
| Nessuna analisi associata | Laboratorio, matrice, sistema e catalogo compatibili. |
| Lista QC o Retta vuota | Analisi selezionata e associazioni definite. |
| Nessuna riga aggiunta | Categoria selezionata, quantità e scelta del singolo controllo. |
| Stampa parziale | Eventuali righe vuote, stampante, coda e percorso autorizzato; non ristampare automaticamente. |
| Copie non corrette | Quantità della singola riga rispetto alla configurazione scelta. |
| Etichetta non leggibile | Formato, supporto fisico, allineamento e qualità di stampa. |
| Cassetta con numero errato | Verificare progressivo salvato e contenitore fisico prima di una ristampa. |

## 9. Collaudo dimostrativo proposto

| Caso sintetico | Risultato da verificare |
|---|---|
| Analisi configurata con due punti e tre QC | Liste coerenti con il catalogo sintetico. |
| Singolo QC, quantità 2 | Una riga con due copie programmate. |
| Tre identificativi di campione | Tre righe completate con quantità 1. |
| Lista con riga vuota | Verifica gestione del limite del ciclo; la demo deve segnalare l'incompletezza. |
| Pressione di Annulla | Nella versione corretta: nessuna stampa, lista invariata e workbook aperto; test ancora da eseguire. |
| Cassetta sintetica | Anteprima con i campi previsti e progressivo aggiornato solo dopo successo verificato. |

**Base di verifica:** otto moduli VBA estratti dal workbook rev. 5 (BARCODE, Stoc_Rif, Modulo1, Modulo2, eventi di apertura e moduli foglio). Analisi statica; nessuna macro eseguita e nessuna etichetta inviata a stampanti reali.
