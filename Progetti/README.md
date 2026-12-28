# Portfolio professionale — Christian Pegoraro

**Analisi funzionale · supporto applicativo · automazione · qualità dei dati**

Progetti sviluppati in ambito laboratorio e IT per automatizzare processi, facilitare il lavoro degli operatori e rendere le informazioni più tracciabili. Questa raccolta presenta casi studio dell’esperienza professionale, con documentazione generalizzata e ricostruzioni autonome su dati sintetici.

## Progetti professionali

| Progetto | Problema affrontato | Tecnologia originale | Demo |
|---|---|---|---|
| [ReaGest](ReaGest/README.md) | Inventario, lotti, scadenze, ricette e preparazioni | Access · VBA · SQL · LIMS | [HTML](ReaGest/demo/index.html) |
| [Gestionale EDD](Gestionale_EDD/README.md) | Controllo delle codifiche, validazione, integrazione e storico | Excel · VBA · SQL · cloud | [HTML](Gestionale_EDD/demo/index.html) · [Excel](Gestionale_EDD/Gestionale_codifiche_demo.xlsx) |
| [Gestionale Polveri](Gestionale_Polveri/README.md) | Tracciabilità dei filtri, tare, pesate e archiviazione | Excel · VBA · barcode | [HTML](Gestionale_Polveri/demo/index.html) |
| [Stampa Barcode](Stampa_Barcode/README.md) | Automazione della preparazione delle etichette | Excel · VBA · barcode | [HTML](Stampa_Barcode/demo/index.html) |

**Per provare una demo HTML:** aprire il relativo file in GitHub, scaricarlo (Download raw file) e aprirlo nel browser. GitHub mostra il sorgente, non esegue direttamente la pagina. Le demo sono indipendenti e prive di connessioni a servizi reali.

## Competenze trasversali

- Analisi dei flussi di lavoro e definizione dei requisiti con gli operatori.
- Modellazione dei dati, controlli di congruenza e gestione delle eccezioni.
- Progettazione di interfacce operative, automazione con VBA ed estrazioni SQL.
- Integrazione applicativa, tracciabilità, documentazione e supporto agli utenti.

## Riservatezza

I software descritti sono nati in un contesto aziendale. I file pubblicati presentano soltanto documentazione generalizzata, demo di nuova ricostruzione con dati completamente inventati e test dimostrativi. Non vengono distribuiti i file originali, credenziali, endpoint, query aziendali, configurazioni o record di produzione. Le demo sono state realizzate con supporto IA per rappresentare in modo comprensibile alcuni aspetti dei processi originali, non sono il codice originale e non costituiscono applicativi validati.

## Altri progetti personali

- [Calendario raccolta rifiuti](Calendario_Raccolta_Rifiuti/README.md) — automazione in Python della generazione del calendario di raccolta.

## Verifiche delle demo HTML

La logica delle quattro demo è verificabile con `node Progetti/tests/test_demo.mjs` dalla radice del repository (Node.js 18 o successivo, senza dipendenze esterne). Le quattro suite verificano i flussi e i controlli principali con DOM simulato. Non rappresentano un collaudo grafico nei browser, né del codice VBA originale.
