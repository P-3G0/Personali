#!/usr/bin/env python3
"""Genera CSV Google Calendar e ICS, senza librerie esterne.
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
    return date.fromisoformat(s)

def leggi_data(testo):
    while True:
        try:
            return giorno(input(testo + " (AAAA-MM-GG): ").strip()).isoformat()
        except ValueError:
            print("Data non valida. Riprova.")

def intero(testo, minimo=1, massimo=None):
    while True:
        try:
            n = int(input(testo))
            if n >= minimo and (massimo is None or n <= massimo):
                return n
        except ValueError:
            pass
        print("Numero non valido. Riprova.")

def scegli_tipo():
    for i, tipo in enumerate(TIPI, 1):
        print(f"  {i}. {tipo}")
    print("  6. Altro")
    n = intero("Tipo: ", 1, 6)
    return TIPI[n-1] if n <= 5 else non_vuoto("Nome raccolta: ")

def non_vuoto(testo):
    while True:
        s = input(testo).strip()
        if s:
            return s
        print("Inserisci un valore.")

def configura():
    print("\n=== Generatore calendario raccolta rifiuti ===")
    inizio = leggi_data("Primo giorno del calendario")
    fine = leggi_data("Ultimo giorno del calendario")
    if giorno(fine) < giorno(inizio):
        raise ValueError("La fine precede l'inizio.")
    regole = []
    print("\nRegole periodiche: inserisci una prima data effettiva ORDINARIA per fissare il ritmo.")
    print("Per una frequenza diversa in inverno/estate, inserisci più regole per lo stesso tipo.")
    for i in range(intero("Quante regole? ")):
        print(f"\nRegola {i+1}")
        tipo = scegli_tipo()
        for j, nome in enumerate(GIORNI, 1):
            print(f"  {j}. {nome}")
        wd = intero("Giorno della settimana: ", 1, 7)-1
        while True:
            prima = leggi_data("Prima data ordinaria (anche se poi spostata)")
            if giorno(prima).weekday() == wd:
                break
            print(f"La data non è {GIORNI[wd]}.")
        settimane = intero("Frequenza in settimane (1=ogni settimana, 2=ogni 14 giorni): ")
        ultima = input(f"Ultima data di validità [{fine}]: ").strip() or fine
        regole.append(dict(tipo=tipo, prima_data=prima, intervallo_settimane=settimane, fino_al=ultima))
    print("\nSpostamenti: indica data ordinaria e data speciale per ogni tipo.")
    print("La data originale viene eliminata, non duplicata. Le festività non sono spostate automaticamente.")
    spostamenti = []
    for i in range(intero("Quanti spostamenti (anche 0)? ", 0)):
        print(f"\nSpostamento {i+1}")
        tipo = scegli_tipo()
        origine = leggi_data("Data ordinaria")
        nuova = leggi_data("Data speciale")
        spostamenti.append(dict(tipo=tipo, da=origine, a=nuova))
    return dict(inizio=inizio, fine=fine, regole=regole, spostamenti=spostamenti)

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
