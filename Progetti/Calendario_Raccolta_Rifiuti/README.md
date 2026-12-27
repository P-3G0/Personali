# Calendario raccolta rifiuti – Zero Branco

**Versione 2.0 – 27 dicembre 2026**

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

### Nuovo flusso semplificato (versione 2.0)

**Passo 1 — Periodo.** Indicare solamente la prima e l'ultima data, nel formato **GG/MM/AAAA** (es. 01/01/2027 e 31/01/2028). Lo script le converte e le salva nel JSON in formato ISO AAAA-MM-GG. Non serve indicare separatamente l'anno.

**Passo 2 — Frequenze.** Il programma propone automaticamente i cinque tipi di raccolta, uno dopo l'altro. Non serve indicare il numero di regole né selezionare ogni volta il tipo.

| Tipo | Giorni suggeriti | Frequenza suggerita |
|---|---|---|
| Secco non riciclabile | Mercoledì | Ogni 2 settimane |
| Carta | Mercoledì | Ogni 2 settimane |
| Umido | Martedì e venerdì | Ogni settimana |
| Vetro plastica lattine | Venerdì | Ogni settimana |
| Vegetale | Martedì | Ogni 2 settimane gennaio-marzo, settimanale aprile-dicembre |

Premere Invio per accettare giorni e frequenze suggeriti, oppure modificarli. Per le raccolte settimanali viene proposta anche la prima data ordinaria; per quelle quindicinali va indicata la prima data ordinaria corretta, perché è indispensabile per stabilire quale delle due settimane è quella di raccolta. Per l'umido il programma propone entrambi i giorni. Per il vegetale vengono richieste le date iniziali dei periodi stagionali; in alternativa è possibile scegliere una frequenza uniforme. Frequenze stagionali diverse da questo modello possono essere definite nel JSON.

**Attenzione:** la data iniziale deve essere quella ordinaria, anche se coincide con una festività. Per esempio, per il vetro/plastica/lattine del 2027 indicare venerdì 01/01/2027, non sabato 02/01/2027, che è la data speciale di recupero.

**Passo 3 — Giorni speciali.** Il programma individua le domeniche e le festività nazionali (comprese Pasqua/Pasquetta e San Francesco d'Assisi dal 2026), e permette di aggiungere festività locali o altri giorni rossi. Mostra le raccolte che cadono in tali date.

Inserire la data del recupero e identificare il tipo o i tipi interessati con i numeri del menu, separati da virgola se necessario. Lo script cerca una raccolta dello stesso tipo su un giorno rosso entro sette giorni prima o dopo la data speciale, propone la data ordinaria da sostituire e chiede conferma. Se ci sono più candidati, fa scegliere quello corretto. Se non ne trova, permette di indicare manualmente la data ordinaria. Il ritmo delle settimane successive non cambia.

Esempio (calendario 2027):

```text
Data speciale (GG/MM/AAAA), Invio per terminare: 29/05/2027
Tipo/i raccolta (es. 3,4): 2
Carta: sostituire 02/06/2027 (Festa della Repubblica) con 29/05/2027? [S/n]:
OK: Carta, 02/06/2027 → 29/05/2027
```

Per l'Umido e Vetro plastica lattine entrambi spostati al 02/01/2027, basta scrivere 02/01/2027 e scegliere i tipi 3,4; seguono due conferme.

Premere Invio senza indicare una data speciale per terminare. Se rimangono raccolte ordinarie in giorni rossi, il programma le elenca e richiede conferma esplicita per mantenerle. In caso contrario torna all'inserimento dei recuperi mancanti. Non inventa automaticamente nuove date: fare sempre riferimento al calendario ufficiale.

Al termine, nella cartella di esecuzione si trovano il CSV, l'ICS e la configurazione JSON per l'anno di inizio. Le festività possono cambiare negli anni; fare riferimento alle fonti ufficiali e al documento del gestore. Riferimento per il 4 ottobre: [legge 8 ottobre 2025, n. 151](https://www.gazzettaufficiale.it/eli/id/2025/10/10/25G00153/SG).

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


## 6. Verifica automatica

Da PowerShell, nella cartella del progetto:

```powershell
python -m unittest -v
```

I test verificano il calendario originale di 273 eventi, le festività, gli spostamenti automatici, il flusso guidato 2027 e la conferma obbligatoria per eventuali giorni rossi non risolti.
