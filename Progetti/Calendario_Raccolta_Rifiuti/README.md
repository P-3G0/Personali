# Calendario raccolta rifiuti – Zero Branco

**Versione 1.0 – 27 dicembre 2026**

Strumento per creare eventi di raccolta rifiuti da importare in Google Calendar, a partire dalle frequenze ordinarie e dalle eccezioni comunicate dal gestore. Il calendario 2027 è stato ricavato dall'EcoCalendario 2027 di Contarina S.p.A. per il Comune di Zero Branco.

## Contenuto della cartella

| File | Descrizione |
|---|---|
| [Raccolta_2027_Zero_Branco.ics](Raccolta_2027_Zero_Branco.ics) | Calendario pronto per l'importazione, con promemoria ICS. |
| [Raccolta_2027_Zero_Branco.csv](Raccolta_2027_Zero_Branco.csv) | Calendario in formato CSV compatibile con Google Calendar e leggibile in Excel. |
| [genera_raccolta.py](genera_raccolta.py) | Generatore Python interattivo e da configurazione. |
| [raccolta_2027_config.json](raccolta_2027_config.json) | Regole e spostamenti di esempio, già pronti per rigenerare il calendario 2027. |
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

### Dati richiesti dal programma

1. Primo e ultimo giorno del periodo di esportazione, nel formato AAAA-MM-GG.
2. Numero di regole periodiche. Per uno stesso tipo si possono definire più regole (es. umido il martedì e il venerdì).
3. Tipo di raccolta, giorno della settimana, prima data ordinaria (che fissa la cadenza), intervallo in settimane e ultima data di validità.
4. Numero di spostamenti festivi, specificando per ognuno il tipo di raccolta, la data ordinaria e quella speciale.

La prima data ordinaria deve essere coerente con il giorno della settimana scelto. Per una raccolta ogni due settimane inserire **2** (14 giorni, non 15 giorni di calendario). Se la frequenza cambia durante l'anno, usare regole distinte con periodi non sovrapposti. La stessa data può contenere più tipi di raccolta: vengono creati eventi separati.

Le festività **non sono calcolate o spostate automaticamente**. Consultare il nuovo EcoCalendario e indicare le date effettive comunicate dal gestore. Uno spostamento sostituisce la data ordinaria per il solo tipo specificato. Se due tipi vengono spostati lo stesso giorno, inserire due spostamenti. Il programma segnala spostamenti senza una corrispondente raccolta ordinaria e collisioni tra eventi.

Al termine, nella cartella di esecuzione si trovano il CSV, l'ICS e la configurazione JSON per l'anno di inizio.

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

Salvare come `raccolta_2028_config.json` e usare `--config` con il nuovo nome. Il programma crea entrambi i formati di calendario; la notifica è presente nell'ICS, mentre per il CSV valgono le impostazioni del calendario Google.

## 4. Calendario 2027 verificato

Periodo incluso: **1 gennaio 2027 – 31 gennaio 2028**.

| Tipo | Frequenza ordinaria | Eventi 2027 | Eventi gennaio 2028 |
|---|---|---:|---:|
| Umido | Martedì e venerdì, tutte le settimane | 105 | 8 |
| Vetro plastica lattine | Venerdì, tutte le settimane | 53 | 4 |
| Vegetale | Martedì, ogni 2 settimane gennaio-marzo e gennaio 2028; settimanale aprile-dicembre 2027 | 45 | 2 |
| Carta | Mercoledì, ogni 2 settimane | 26 | 2 |
| Secco non riciclabile | Mercoledì, ogni 2 settimane (alternato alla carta) | 26 | 2 |
| **Totale** | | **255** | **18** |

Totale: **273 eventi**.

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

I risultati sono stati confrontati con tutti i simboli del PDF di origine. Il PDF originale del gestore non è ripubblicato in questa cartella; per gli anni futuri consultare il documento ufficiale aggiornato.

## 5. Risoluzione problemi

- **Nessuna notifica:** controllare le notifiche per gli eventi di tutto il giorno e quelle del dispositivo/browser.
- **Date errate:** nel CSV le date sono nel formato statunitense MM/GG/AAAA, richiesto dalla guida di Google Calendar. Evitare di risalvare il CSV con Excel alterandone il delimitatore o il formato delle date.
- **Errore di spostamento:** controllare che il tipo abbia esattamente lo stesso nome della regola e che la data ordinaria appartenga alla frequenza definita.
- **Raccolte duplicate:** verificare che le regole non si sovrappongano e non importare entrambi i formati dello stesso anno.
- **Anno successivo già presente:** il calendario di esempio include gennaio 2028; prima di importare il nuovo calendario evitare di duplicare quelle date.

Il generatore non scarica PDF e non accede al tuo account Google: i dati vengono elaborati localmente e l'importazione è manuale. Verificare sempre il nuovo calendario ufficiale prima dell'importazione.
