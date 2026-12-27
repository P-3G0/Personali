#!/usr/bin/env python3
"""Genera CSV Google Calendar e ICS, senza librerie esterne.
Versione 2.0 – modalità guidata semplificata.
Esegui: python genera_raccolta.py
Oppure: python genera_raccolta.py --config raccolta_2027_config.json
"""
import argparse
import csv
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

GIORNI = ("lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica")
TIPI = ("Secco non riciclabile", "Carta", "Umido", "Vetro plastica lattine", "Vegetale")
LUOGO = "Zero Branco"

def giorno(s):
    """Le configurazioni salvate rimangono in formato ISO."""
    return date.fromisoformat(s)


def data_italiana(s):
    return datetime.strptime(s.strip(), "%d/%m/%Y").date()


def fmt(d):
    return d.strftime("%d/%m/%Y")


def leggi_data(testo, default=None):
    while True:
        prompt = f"{testo} (GG/MM/AAAA)"
        if default is not None:
            prompt += f" [{fmt(default)}]"
        valore = input(prompt + ": ").strip()
        if not valore and default is not None:
            return default
        try:
            return data_italiana(valore)
        except ValueError:
            print("Data non valida. Usa il formato GG/MM/AAAA.")


def intero(testo, minimo=1, massimo=None, default=None):
    while True:
        valore = input(testo + (f" [{default}]" if default is not None else "") + ": ").strip()
        try:
            n = int(valore) if valore else default
            if n is not None and n >= minimo and (massimo is None or n <= massimo):
                return n
        except ValueError:
            pass
        print("Numero non valido. Riprova.")


def si_no(testo, default=True):
    while True:
        risposta = input(f"{testo} [{'S/n' if default else 's/N'}]: ").strip().lower()
        if not risposta:
            return default
        if risposta in ("s", "si", "sì"):
            return True
        if risposta in ("n", "no"):
            return False
        print("Inserisci S oppure N.")


def pasqua(anno):
    # Algoritmo gregoriano di Meeus/Jones/Butcher.
    a = anno % 19
    b, c = divmod(anno, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mese, resto = divmod(h + l - 7 * m + 114, 31)
    return date(anno, mese, resto + 1)


def festivita(anno):
    fisse = {
        (1, 1): "Capodanno", (1, 6): "Epifania",
        (4, 25): "Liberazione", (5, 1): "Festa del Lavoro",
        (6, 2): "Festa della Repubblica", (8, 15): "Ferragosto",
        (11, 1): "Ognissanti", (12, 8): "Immacolata",
        (12, 25): "Natale", (12, 26): "Santo Stefano",
    }
    # Legge 8 ottobre 2025, n. 151: dal 1 gennaio 2026.
    if anno >= 2026:
        fisse[10, 4] = "San Francesco d'Assisi"
    risultato = {date(anno, mese, gg): nome for (mese, gg), nome in fisse.items()}
    p = pasqua(anno)
    risultato[p], risultato[p + timedelta(days=1)] = "Pasqua", "Pasquetta"
    return risultato


def rosso(d, extra=()):
    if d in extra:
        return "Festività locale o giorno speciale"
    return festivita(d.year).get(d) or ("Domenica" if d.weekday() == 6 else None)


def prossimo_giorno(inizio, wd):
    return inizio + timedelta(days=(wd - inizio.weekday()) % 7)


def giorni_scelti(default):
    suggeriti = ", ".join(GIORNI[d] for d in default)
    print("Giorni: " + " | ".join(f"{i+1} {g}" for i, g in enumerate(GIORNI)))
    while True:
        s = input(f"Giorno/i di raccolta (es. 2,5) [{suggeriti}]: ").strip()
        if not s:
            return default
        try:
            valori = tuple(int(v.strip()) - 1 for v in s.split(","))
            if valori and len(set(valori)) == len(valori) and all(0 <= v < 7 for v in valori):
                return tuple(sorted(valori))
        except ValueError:
            pass
        print("Inserisci uno o più numeri da 1 a 7, separati da virgola.")


def aggiungi_regole(regole, tipo, wds, frequenza, inizio, fine):
    if inizio > fine:
        return
    for wd in wds:
        prima_possibile = prossimo_giorno(inizio, wd)
        if prima_possibile > fine:
            continue
        while True:
            # La prima data indica la fase reale della cadenza. Nessuna data festiva
            # deve essere sostituita qui: gli spostamenti vengono elaborati dopo.
            prima = leggi_data(f"Prima raccolta ORDINARIA di {GIORNI[wd]}", prima_possibile if frequenza == 1 else None)
            if inizio <= prima <= fine and prima.weekday() == wd:
                break
            print(f"Indica una data di {GIORNI[wd]} tra {fmt(inizio)} e {fmt(fine)}.")
        regole.append(dict(tipo=tipo, prima_data=prima.isoformat(),
                           intervallo_settimane=frequenza, fino_al=fine.isoformat()))


def conflitti(config):
    inizio, fine = giorno(config["inizio"]), giorno(config["fine"])
    extra = {giorno(s) for s in config.get("giorni_rossi_extra", [])}
    ordinari = genera({**config, "spostamenti": []})
    spostati = {(giorno(s["da"]), s["tipo"]) for s in config.get("spostamenti", [])}
    return [(d, tipo, rosso(d, extra)) for d, tipo, _ in ordinari
            if inizio <= d <= fine and (d, tipo) not in spostati and rosso(d, extra)]


def spostamento_guidato(config):
    pendenti = conflitti(config)
    if pendenti:
        print("\nRaccolte ordinarie su giorni rossi:")
        for d, tipo, nome in pendenti:
            print(f"  {fmt(d)} – {tipo} ({nome})")
    else:
        print("\nNessuna raccolta ordinaria su giorni rossi.")
    print("\nIndica i recuperi come nel calendario ufficiale. Premi Invio per terminare.")
    print("Puoi selezionare più tipi con virgole se recuperati nello stesso giorno.")
    for i, tipo in enumerate(TIPI, 1):
        print(f"  {i}. {tipo}")
    while True:
        valore = input("Data speciale (GG/MM/AAAA), Invio per terminare: ").strip()
        if not valore:
            break
        try:
            nuova = data_italiana(valore)
            if not giorno(config["inizio"]) <= nuova <= giorno(config["fine"]):
                raise ValueError()
        except ValueError:
            print("Data non valida oppure fuori dal periodo del calendario.")
            continue
        while True:
            scelta = input("Tipo/i raccolta (es. 3,4): ").strip()
            try:
                numeri = [int(s.strip()) for s in scelta.split(",")]
                if numeri and all(1 <= i <= len(TIPI) for i in numeri) and len(set(numeri)) == len(numeri):
                    break
            except ValueError:
                pass
            print("Seleziona uno o più tipi validi.")
        for n in numeri:
            tipo = TIPI[n-1]
            candidati = sorted(
                [(d, nome) for d, t, nome in conflitti(config)
                 if t == tipo and d != nuova and abs((d-nuova).days) <= 7],
                key=lambda x: (abs((x[0]-nuova).days), x[0]))
            if not candidati:
                print(f"Nessun giorno rosso vicino per {tipo}. Puoi indicare una data ordinaria manualmente.")
            elif len(candidati) == 1:
                d, nome = candidati[0]
                if si_no(f"{tipo}: sostituire {fmt(d)} ({nome}) con {fmt(nuova)}?"):
                    origine = d
                else:
                    origine = None
            else:
                print(f"Più festività possibili per {tipo}:")
                for i, (d, nome) in enumerate(candidati, 1):
                    print(f"  {i}. {fmt(d)} ({nome})")
                scelta = intero("Scegli la data da sostituire (0 = manuale)", 0, len(candidati))
                origine = candidati[scelta-1][0] if scelta else None
            if not candidati:
                origine = None
            if origine is None:
                if not si_no("Specificare manualmente la data ordinaria?", False):
                    continue
                origine = leggi_data("Data ordinaria da sostituire")
            proposta = dict(tipo=tipo, da=origine.isoformat(), a=nuova.isoformat())
            try:
                genera({**config, "spostamenti": [*config["spostamenti"], proposta]})
            except ValueError as exc:
                print(f"Spostamento non applicato: {exc}")
                continue
            config["spostamenti"].append(proposta)
            print(f"OK: {tipo}, {fmt(origine)} → {fmt(nuova)}")
    irrisolti = conflitti(config)
    if irrisolti:
        print("\nATTENZIONE: queste raccolte cadono ancora in giorni rossi:")
        for d,tipo,nome in irrisolti:
            print(f"  {fmt(d)} – {tipo} ({nome})")
        if not si_no("Mantenerle nelle date ordinarie, come confermato dal calendario ufficiale?", False):
            return False
    return True


def configura():
    print("\n=== Generatore calendario raccolta rifiuti 2.0 ===")
    inizio = leggi_data("Primo giorno del calendario")
    fine = leggi_data("Ultimo giorno del calendario")
    if fine < inizio:
        raise ValueError("La fine precede l'inizio.")
    regole = []
    # Valori 2027: adattabili, non sono previsioni ufficiali per gli anni futuri.
    defaults = ((2,), (2,), (1,4), (4,), (1,))
    frequenze = (2,2,1,1,2)
    for tipo, giorni_default, frequenza in zip(TIPI, defaults, frequenze):
        print(f"\n--- {tipo.upper()} ---")
        wds = giorni_scelti(giorni_default)
        if tipo == "Vegetale" and si_no("Usare la frequenza stagionale (gen-mar e gennaio successivo ogni 2 settimane, apr-dic settimanale)?"):
            # Regole stagionali per ogni anno interessato, data di fase per ogni periodo.
            for y in range(inizio.year, fine.year+1):
                for a,b,n in [(date(y,1,1),date(y,3,31),2), (date(y,4,1),date(y,12,31),1)]:
                    a,b = max(a,inizio), min(b,fine)
                    if a <= b:
                        print(f"Periodo {fmt(a)} - {fmt(b)} (ogni {n} settimana/e)")
                        aggiungi_regole(regole,tipo,wds,n,a,b)
        else:
            settimane = intero("Frequenza in settimane (1=settimanale, 2=quindicinale)", default=frequenza)
            aggiungi_regole(regole,tipo,wds,settimane,inizio,fine)
    config = dict(inizio=inizio.isoformat(), fine=fine.isoformat(), regole=regole, spostamenti=[])
    if si_no("Aggiungere giorni rossi locali o altre festività?", False):
        extra = []
        while True:
            s = input("Data aggiuntiva GG/MM/AAAA (Invio per terminare): ").strip()
            if not s:
                break
            try:
                extra.append(data_italiana(s).isoformat())
            except ValueError:
                print("Data non valida.")
        config["giorni_rossi_extra"] = extra
    while not spostamento_guidato(config):
        print("Completiamo i recuperi mancanti (Ctrl+C per annullare).")
    return config

def genera(config):
    inizio, fine = giorno(config["inizio"]), giorno(config["fine"])
    if fine < inizio:
        raise ValueError("Intervallo invertito.")
    ordinari = set()
    for r in config["regole"]:
        tipo = r["tipo"].strip()
        d, ultimo = giorno(r["prima_data"]), giorno(r.get("fino_al", config["fine"]))
        n = r["intervallo_settimane"]
        if not tipo or type(n) is not int or n < 1 or ultimo < d:
            raise ValueError(f"Regola non valida: {r}")
        passo = timedelta(weeks=n)
        # Anche fuori dall'intervallo di esportazione: uno spostamento può entrare nel periodo.
        while d <= ultimo:
            if (d, tipo) in ordinari:
                raise ValueError(f"Regole sovrapposte: {d} - {tipo}")
            ordinari.add((d, tipo))
            d += passo
    modifiche = {}
    for s in config.get("spostamenti", []):
        origine, nuova, tipo = giorno(s["da"]), giorno(s["a"]), s["tipo"].strip()
        chiave = (origine, tipo)
        if chiave not in ordinari:
            raise ValueError(f"Nessuna raccolta ordinaria da spostare: {origine} - {tipo}")
        if chiave in modifiche or origine == nuova:
            raise ValueError(f"Spostamento duplicato o invariato: {s}")
        modifiche[chiave] = nuova
    eventi = {}
    for d, tipo in sorted(ordinari):
        effettiva = modifiche.get((d, tipo), d)
        if not inizio <= effettiva <= fine:
            continue
        chiave = (effettiva, tipo)
        if chiave in eventi:
            raise ValueError(f"Due raccolte dello stesso tipo nella stessa data: {chiave}")
        eventi[chiave] = f"Raccolta modificata per festività (data ordinaria: {d:%d/%m/%Y})" if (d, tipo) in modifiche else ""
    return [(d, tipo, eventi[d, tipo]) for d, tipo in sorted(eventi)]

def escape_ics(testo):
    return testo.replace("\\", "\\\\").replace("\n", "\\n").replace(";", "\\;").replace(",", "\\,")

def fold(linea):
    # RFC 5545: massimo 75 ottetti per riga fisica, preservando caratteri UTF-8.
    righe, riga = [], ""
    for ch in linea:
        if len((riga + ch).encode("utf-8")) > 75:
            righe.append(riga)
            riga = " " + ch
        else:
            riga += ch
    righe.append(riga)
    return "\r\n".join(righe)

def scrivi(eventi, base):
    csv_path, ics_path = base.with_suffix(".csv"), base.with_suffix(".ics")
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Subject", "Start Date", "Start Time", "End Date", "End Time", "All Day Event", "Description", "Location", "Private"])
        for d, tipo, descr in eventi:
            data = d.strftime("%m/%d/%Y")
            writer.writerow([f"Raccolta {tipo}", data, "", data, "", "True", descr, LUOGO, "False"])
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Calendario Raccolta//Zero Branco//IT",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-TIMEZONE:Europe/Rome"]
    for d, tipo, descr in eventi:
        titolo = f"Raccolta {tipo}"
        uid = uuid5(NAMESPACE_URL, f"raccolta-zero-branco/{d.isoformat()}/{tipo}")
        lines.extend(["BEGIN:VEVENT", f"UID:{uid}@raccolta-zero-branco", f"DTSTAMP:{stamp}",
                      f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{d+timedelta(days=1):%Y%m%d}",
                      f"SUMMARY:{escape_ics(titolo)}", f"LOCATION:{escape_ics(LUOGO)}"])
        if descr:
            lines.append(f"DESCRIPTION:{escape_ics(descr)}")
        lines.extend(["BEGIN:VALARM", "ACTION:DISPLAY", "TRIGGER:-PT6H",
                      f"DESCRIPTION:{escape_ics(titolo)}", "END:VALARM", "END:VEVENT"])
    lines.append("END:VCALENDAR")
    ics_path.write_bytes(("\r\n".join(fold(l) for l in lines) + "\r\n").encode("utf-8"))
    return csv_path, ics_path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="Carica regole e spostamenti da un file JSON.")
    parser.add_argument("--output", type=Path, help="Nome base dei file CSV/ICS (senza estensione).")
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding="utf-8")) if args.config else configura()
        eventi = genera(config)
        base = args.output or Path(f"Raccolta_{config['inizio'][:4]}_Zero_Branco")
        paths = scrivi(eventi, base)
        if not args.config:
            config_path = base.with_name(base.name + "_config").with_suffix(".json")
            config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
            print("Configurazione riutilizzabile:", config_path)
        print(f"Creati {len(eventi)} eventi:", *paths, sep="\n")
        print("CSV: promemoria non supportati; impostare sul calendario Google una notifica per eventi tutto il giorno, 1 giorno prima alle 18:00.")
        print("ICS: promemoria incluso; verificare che Google Calendar lo mantenga dopo l'importazione.")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Errore: {exc}\n")

if __name__ == "__main__":
    main()
