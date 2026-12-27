# Calendario raccolta rifiuti – Zero Branco

**Versione 3.1 – 27 dicembre 2026**

Strumento per creare eventi di raccolta rifiuti da importare in Google Calendar, a partire dalle frequenze ordinarie e dalle eccezioni comunicate dal gestore. Il calendario 2027 è stato ricavato dall'EcoCalendario 2027 di Contarina S.p.A. per il Comune di Zero Branco.

## Contenuto della cartella

| File | Descrizione |
|---|---|
| [Raccolta_2027_Zero_Branco.ics](Raccolta_2027_Zero_Branco.ics) | Calendario pronto per l'importazione, con promemoria ICS. |
| [Raccolta_2027_Zero_Branco.csv](Raccolta_2027_Zero_Branco.csv) | Calendario in formato CSV compatibile con Google Calendar e leggibile in Excel. |
| [genera_raccolta.py](genera_raccolta.py) | Generatore Python interattivo e da configurazione. |
| [raccolta_2027_config.json](raccolta_2027_config.json) | Regole e spostamenti di esempio, già pronti per rigenerare il calendario 2027. |
| [test_genera_raccolta.py](test_genera_raccolta.py) | Test automatici del generatore e delle eccezioni. |
| README.md | Questo manuale. |

## 1. Importare il calendario già pronto

1. Scaricare **uno solo** dei due file (ICS consigliato).
2. Aprire [Google Calendar](https://calendar.google.com/) da computer.
3. In Impostazioni, creare preferibilmente un calendario dedicato, ad esempio "Raccolta rifiuti – Zero Branco".
4. Nelle impostazioni del calendario dedicato, impostare il fuso orario Europe/Rome e una notifica per gli eventi di tutto il giorno **1 giorno prima alle 18:00**.
5. Selezionare Impostazioni → Importazione ed esportazione.
6. Selezionare il file scaricato, scegliere il calendario di destinazione e premere Importa.
7. Aprire un evento importato e verificare data, luogo, modalità tutto il giorno e notifica.

**Importante:** il CSV non ha un campo supportato per il promemoria. L'ICS contiene un VALARM a sei ore dall'inizio della giornata (ossia alle 18 del giorno prima); Google Calendar potrebbe non conservare il promemoria importato. Verificare sempre le notifiche nel calendario di destinazione. Non importare sia il CSV sia l'ICS perché si possono creare duplicati. In caso di rigenerazione, evitare di sovrapporre eventi già importati.

Guida ufficiale: [Importare eventi](https://support.google.com/calendar/answer/37118?hl=it) · [Notifiche](https://support.google.com/calendar/answer/37242?hl=it).

## 2. Installazione e avvio su Windows

Occorre Python 3 (consigliato Python 3.10 o successivo), senza dipendenze esterne.

Scaricare lo script e, se necessario, il file JSON nella stessa cartella. Aprire PowerShell nella cartella e controllare l'installazione:

```powershell
python --version
```

Se il comando non è disponibile, installare Python da [python.org](https://www.python.org/downloads/windows/) oppure provare il comando `py` al posto di `python`.

Avviare la modalità guidata:

```powershell
python genera_raccolta.py
```

### Presentazione del terminale

La versione 3.1 conserva il flusso della 3.0 e distingue graficamente:

- **Ciano** — domande e intestazioni in cornice.
- **Giallo** — opzioni selezionabili.
- **Verde** — risposte valide, conferme e file generati.
- **Rosso** — errori, avvisi e raccolte su giorni rossi.
- **Blu** — informazioni e suggerimenti.

Le etichette `[DOMANDA]`, `[OPZIONI]`, `[RISPOSTA]`, `[ATTENZIONE]` e le cornici rimangono leggibili anche se la console non supporta i colori ANSI. In Windows lo script prova ad abilitare i colori nativi del terminale. Per disattivarli manualmente:

```powershell
python genera_raccolta.py --no-color
```

### Flusso essenziale (versione 3.1)

**1. Anno:** inserire solo l'anno da generare. Lo script calcola dal 1° gennaio al 31 dicembre, compresi gli anni bisestili, e informa che gennaio dell'anno seguente è escluso per evitare doppioni. Calcola anche sabati, domeniche, festività nazionali e totale dei giorni rossi senza contarli due volte.

**2. Tipi di raccolta:** il programma propone in sequenza secco non riciclabile, carta, umido, vetro plastica lattine e vegetale. Per ciascun tipo basta indicare il giorno (numero o nome; più giorni separati da virgola) e la frequenza. Invio accetta i giorni suggeriti. Per umido e vetro è proposta la frequenza settimanale.

| Tipologia | Giorni suggeriti | Frequenza risultante dal 2027 |
|---|---|---|
| Secco non riciclabile | Mercoledì | Quindicinale |
| Carta | Mercoledì | Quindicinale |
| Umido | Martedì e venerdì | Settimanale |
| Vetro plastica lattine | Venerdì | Settimanale |
| Vegetale | Martedì | Quindicinale gennaio-marzo, settimanale aprile-dicembre |

Non serve più scrivere la prima data. La frequenza quindicinale propone le due possibili date di partenza: scegliere quella riportata sul calendario ufficiale. Le date iniziali mostrate sono quelle ordinarie, anche se festive.

Esempio per carta (2027):

```text
--- CARTA ---
Giorno/i [mercoledì]:
  1. Settimanale (da 06/01)
  2. Ogni 2 settimane (da 06/01)
  3. Ogni 2 settimane (da 13/01)
Frequenza: 3
```

Per il vegetale sono disponibili anche due opzioni stagionali: quindicinale da gennaio a marzo (prima o seconda partenza), settimanale da aprile a dicembre. Per più giorni scelti, la medesima fase si applica a tutti i giorni. Configurazioni stagionali differenti o frequenze diverse possono essere definite direttamente nel JSON.

**3. Recuperi festivi:** lo script mostra tutte le raccolte ordinarie coincidenti con una domenica o festività nazionale. Inserire data speciale e tipo/i in un'unica riga (GG/MM oppure GG/MM/AAAA, poi i numeri del menu).

```text
1. Secco non riciclabile
2. Carta
3. Umido
4. Vetro plastica lattine
5. Vegetale

Data speciale e tipo/i (es. 02/01 3,4; Invio per terminare): 29/05 2
Carta: sostituire 02/06/2027 (Festa della Repubblica) con 29/05/2027? [S/n]:
OK: Carta, 02/06/2027 → 29/05/2027
```

Per recuperare più tipi nella stessa data esempio `02/01 3,4`, seguito dalle conferme. Il programma cerca la festività più vicina per lo stesso tipo entro sette giorni prima o dopo; in caso di più candidati chiede di scegliere, se nessuno permette di indicare manualmente la data ordinaria (utile anche per recuperi locali non riconosciuti).

Premere Invio per concludere. Se rimangono raccolte su giorni rossi, lo script chiede conferma esplicita per mantenerle o consente di completare i recuperi. Non inventa nuovi giorni di raccolta e non altera la frequenza delle settimane successive. Il sabato è conteggiato separatamente ma non considerato rosso, salvo festività. Nella modalità JSON è possibile specificare giorni rossi locali con `giorni_rossi_extra` (lista di date ISO). Riferimento per il 4 ottobre: [legge 8 ottobre 2025, n. 151](https://www.gazzettaufficiale.it/eli/id/2025/10/10/25G00153/SG).

Al termine si trovano CSV, ICS e JSON nell'attuale cartella. Per i prossimi anni consultare sempre il nuovo documento del gestore.

## 3. Modalità con file di configurazione

Rigenerare il calendario di esempio:

```powershell
python genera_raccolta.py --config raccolta_2027_config.json
```

Impostare un nome base dei file, senza estensione:

```powershell
python genera_raccolta.py --config raccolta_2027_config.json --output Calendario_2027
```

Per l'anno successivo, copiare il JSON e modificare date, regole ed eccezioni in base al calendario ufficiale. Esempio illustrativo per una raccolta quindicinale (date non ufficiali):

```json
{
  "inizio": "2028-01-01",
  "fine": "2028-12-31",
  "regole": [
    {
      "tipo": "Carta",
      "prima_data": "2028-01-05",
      "intervallo_settimane": 2,
      "fino_al": "2028-12-31"
    }
  ],
  "spostamenti": [
    {
      "tipo": "Carta",
      "da": "2028-01-05",
      "a": "2028-01-08"
    }
  ]
}
```

Salvare come `raccolta_2028_config.json` e usare `--config` con il nuovo nome. I vecchi JSON che includono gennaio successivo vengono filtrati automaticamente al 31 dicembre del primo anno. Il programma crea entrambi i formati di calendario; la notifica è presente nell'ICS, mentre per il CSV valgono le impostazioni del calendario Google.

## 4. Calendario 2027 verificato

Periodo incluso: **1 gennaio 2027 – 31 dicembre 2027**. Gennaio 2028 non viene più esportato.

| Tipo | Frequenza ordinaria | Eventi 2027 |
|---|---|---:|
| Umido | Martedì e venerdì, tutte le settimane | 105 |
| Vetro plastica lattine | Venerdì, tutte le settimane | 53 |
| Vegetale | Martedì, ogni 2 settimane gennaio-marzo; settimanale aprile-dicembre | 45 |
| Carta | Mercoledì, ogni 2 settimane | 26 |
| Secco non riciclabile | Mercoledì, ogni 2 settimane | 26 |
| **Totale** | | **255** |

### Spostamenti festivi

| Data ordinaria | Data effettiva | Tipologia |
|---|---|---|
| 01/01/2027 | 02/01/2027 | Umido e vetro plastica lattine |
| 06/01/2027 | 09/01/2027 | Secco non riciclabile |
| 02/06/2027 | 29/05/2027 | Carta |
| 08/12/2027 | 04/12/2027 | Secco non riciclabile |

### Caratteristiche degli eventi

- Titolo: Raccolta + tipo (es. Raccolta Carta).
- Tutto il giorno, nella data effettiva.
- Luogo: Zero Branco.
- Promemoria ICS: giorno precedente alle ore 18:00.
- Descrizione con data ordinaria per gli eventi spostati.

Tutte le 255 righe del CSV 2027 coincidono con quelle del calendario precedente già verificato sul PDF di origine. Il PDF originale del gestore non è ripubblicato in questa cartella; per gli anni futuri consultare il documento ufficiale aggiornato.

## 5. Risoluzione problemi

- **Nessuna notifica:** controllare le notifiche per gli eventi di tutto il giorno e quelle del dispositivo/browser.
- **Date errate:** nel CSV le date sono nel formato statunitense MM/GG/AAAA, richiesto dalla guida di Google Calendar. Evitare di risalvare il CSV con Excel alterandone il delimitatore o il formato delle date.
- **Errore di spostamento:** controllare che il tipo abbia esattamente lo stesso nome della regola e che la data ordinaria appartenga alla frequenza definita.
- **Raccolte duplicate:** verificare che le regole non si sovrappongano e non importare entrambi i formati dello stesso anno.
- **Anno successivo già presente:** le vecchie versioni 1.0 e 2.0 includevano gennaio 2028. Se già importato, rimuovere quei 18 eventi prima di importare il calendario 2028. La versione 3.0 esporta esclusivamente l’anno selezionato.

Il generatore non scarica PDF e non accede al tuo account Google: i dati vengono elaborati localmente e l'importazione è manuale. Verificare sempre il nuovo calendario ufficiale prima dell'importazione.


## 6. Verifica automatica

Da PowerShell, nella cartella del progetto:

```powershell
python -m unittest -v
```

I test verificano i 255 eventi del 2027, il calendario bisestile, il filtro dei vecchi JSON, la fase delle frequenze quindicinali, le festività, gli spostamenti automatici, il flusso guidato e la conferma obbligatoria per eventuali giorni rossi non risolti, le cornici e la modalità senza colori.
