# Gestionale per il controllo e la riconciliazione delle codifiche

**Caso studio professionale — Christian Pegoraro**

## Contesto

In un contesto di laboratorio, la gestione delle codifiche associate ai tracciati elettronici dei risultati era svolta manualmente. Durante le verifiche emersero associazioni duplicate o incoerenti tra identificativi del committente e parametri interni.

Il progetto originale è nato per centralizzare le segnalazioni, automatizzare i controlli ripetitivi e ridurre il rischio di implementare associazioni errate. L'operatore rimaneva responsabile della valutazione dei casi ambigui e dell'approvazione delle modifiche.

## Contributo personale

Christian ha ideato il progetto dopo il passaggio di consegne, definito la logica di funzionamento, progettato il gestionale e scritto il codice. Ha utilizzato l'intelligenza artificiale come supporto per le parti di codice più complesse, la revisione e i commenti. Il progetto è stato accompagnato da documentazione operativa per agevolare il passaggio di consegne e la manutenzione.

## Funzionalità del progetto originale

- Acquisizione e strutturazione di segnalazioni provenienti da email e file di tracciato.
- Controllo delle associazioni tra codici esterni e parametri interni.
- Individuazione di duplicati, incongruenze e codici mancanti.
- Consultazione delle anagrafiche e gestione delle eccezioni con intervento dell'operatore.
- Registrazione degli interventi, delle richieste al committente e dei casi da rielaborare.
- Interfaccia operativa per filtrare e gestire le anomalie.
- Integrazione con database relazionali, servizi cloud e API esterne.
- Controlli prima delle scritture, transazioni e gestione degli errori.

## Tecnologie utilizzate

Excel, VBA, UserForm, SQL, database relazionale, ADODB, dizionari in memoria, array, HTTP/JSON, sincronizzazione cloud e documentazione operativa.

## Materiale di portfolio

| Materiale | Contenuto |
|---|---|
| [Manuale utente](docs/MANUALE_UTENTE.md) | Flusso originale generalizzato, inclusi PULL/PUSH e valutazione delle codifiche da PM o laboratorio. |
| [Scheda tecnica](docs/SCHEDA_TECNICA.md) | Architettura, controlli, modello funzionale, fonti e limiti. |
| [Demo interattiva HTML](demo/index.html) | Simulazione autonoma del ciclo di valutazione e dello storico. |

### Come provare la demo

1. Scaricare `demo/index.html` da GitHub (Download raw file) e aprirlo nel browser.
2. Avviare SINCRONIZZA per simulare PULL e PUSH.
3. Registrare la valutazione di una codifica nel ruolo PM/laboratorio.
4. Sincronizzare per ricevere le risposte; validare le codifiche ricevute.
5. Premere UPLOAD DB + Richieste e consultare il database simulato e lo storico.

## Limiti e riservatezza

Il materiale pubblico è una **ricostruzione dimostrativa creata per il portfolio nel dicembre 2026**, non una distribuzione dell'applicativo aziendale originale. Nessun record reale, codice sorgente aziendale, credenziale, endpoint o configurazione di produzione è stato trasferito nel file.

La demo non contiene macro originali e non effettua connessioni, sincronizzazioni o scritture su database; illustra in locale la logica di riconciliazione. Le funzionalità dell'applicativo originale sono descritte a livello generale, sulla base del manuale e dell'analisi statica svolta sul file. L'efficacia operativa e i risparmi quantitativi non sono presentati come verificati.

La demo HTML è una ricostruzione dimostrativa: tutte le operazioni avvengono in memoria e non comportano accessi a Google Drive, posta, database o altri sistemi reali.
