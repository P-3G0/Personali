#!/usr/bin/env python3
"""Genera CSV Google Calendar e ICS, senza librerie esterne.
Versione 3.1 – calendario annuale, menu a colori e cornici.
Esegui: python genera_raccolta.py
Oppure: python genera_raccolta.py --config raccolta_2027_config.json
"""
import argparse
import csv
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

GIORNI = ("lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica")
TIPI = ("Secco non riciclabile", "Carta", "Umido", "Vetro plastica lattine", "Vegetale")
LUOGO = "Zero Branco"

# Presentazione del terminale: le etichette e le cornici restano leggibili
# anche senza colori (output reindirizzato o console non compatibile).
STILI = {
    "titolo": "1;96", "domanda": "1;96", "opzioni": "1;93",
    "risposta": "1;92", "avviso": "1;91", "info": "94",
}
COLORI = False


def terminale_colori():
    if "NO_COLOR" in os.environ or not sys.stdout.isatty() or os.environ.get("TERM") == "dumb":
        return False
    if os.name != "nt":
        return True
    # Abilita Virtual Terminal Processing anche in Windows/PowerShell.
    try:
        import ctypes
        from ctypes import wintypes
        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.GetStdHandle.argtypes = [wintypes.DWORD]
        kernel.GetStdHandle.restype = wintypes.HANDLE
        kernel.GetConsoleMode.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
        kernel.SetConsoleMode.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        handle = kernel.GetStdHandle(-11 & 0xFFFFFFFF)
        mode = wintypes.DWORD()
        return bool(kernel.GetConsoleMode(handle, ctypes.byref(mode))
                    and kernel.SetConsoleMode(handle, mode.value | 0x0004))
    except (AttributeError, OSError):
        return False


def colore(testo, stile):
    return f"\033[{STILI[stile]}m{testo}\033[0m" if COLORI else testo


def cornice(testo, stile="titolo"):
    bordo = "+" + "-" * (len(testo) + 2) + "+"
    print()
    print(colore(f"{bordo}\n| {testo} |\n{bordo}", stile))


def domanda(testo):
    return input(colore(f"[DOMANDA] {testo}", "domanda") + ": ")


def opzioni(righe):
    print(colore("  [OPZIONI]", "opzioni"))
    for riga in righe:
        print(colore(f"  | {riga}", "opzioni"))


def risposta(testo):
    print(colore(f"  [RISPOSTA] {testo}", "risposta"))


def avviso(testo):
    print(colore(f"  [ATTENZIONE] {testo}", "avviso"))


def informazione(testo):
    print(colore(f"  [INFO] {testo}", "info"))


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
        valore = domanda(prompt).strip()
        try:
            d = default if not valore and default is not None else data_italiana(valore)
            risposta(fmt(d))
            return d
        except ValueError:
            avviso("Data non valida. Usa il formato GG/MM/AAAA.")


def intero(testo, minimo=1, massimo=None, default=None, etichette=None):
    while True:
        valore = domanda(testo + (f" [{default}]" if default is not None else "")).strip()
        try:
            n = int(valore) if valore else default
            if n is not None and n >= minimo and (massimo is None or n <= massimo):
                risposta(etichette[n] if etichette else str(n))
                return n
        except ValueError:
            pass
        avviso("Numero non valido. Riprova.")


def si_no(testo, default=True):
    while True:
        valore = domanda(f"{testo} [{'S/n' if default else 's/N'}]").strip().lower()
        if not valore:
            scelta = default
        elif valore in ("s", "si", "sì"):
            scelta = True
        elif valore in ("n", "no"):
            scelta = False
        else:
            avviso("Inserisci S oppure N.")
            continue
        risposta("Sì" if scelta else "No")
        return scelta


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


def riepilogo_anno(anno):
    inizio, fine = date(anno, 1, 1), date(anno, 12, 31)
    giorni = [inizio + timedelta(days=i) for i in range((fine - inizio).days + 1)]
    feste = festivita(anno)
    return {
        "inizio": inizio, "fine": fine, "giorni": len(giorni),
        "sabati": sum(d.weekday() == 5 for d in giorni),
        "domeniche": sum(d.weekday() == 6 for d in giorni),
        "festivita": len(feste),
        "rossi": sum(d.weekday() == 6 or d in feste for d in giorni),
    }


def giorni_scelti(default):
    suggeriti = ", ".join(GIORNI[d] for d in default)
    while True:
        s = domanda(f"Giorno/i [{suggeriti}]").strip().lower()
        if not s:
            risposta(suggeriti)
            return default
        try:
            valori = tuple(int(v.strip()) - 1 if v.strip().isdigit()
                           else GIORNI.index(v.strip()) for v in s.split(","))
            if valori and len(set(valori)) == len(valori) and all(0 <= v < 7 for v in valori):
                valori = tuple(sorted(valori))
                risposta(", ".join(GIORNI[d] for d in valori))
                return valori
        except ValueError:
            pass
        avviso("Inserisci uno o più giorni (nomi o numeri da 1 a 7), separati da virgola.")


def prima_date(inizio, wds, fase=0):
    return [prossimo_giorno(inizio, wd) + timedelta(weeks=fase) for wd in wds]


def testo_date(inizio, wds, fase):
    return ", ".join(d.strftime("%d/%m") for d in prima_date(inizio, wds, fase))


def regole_tipo(tipo, wds, anno, scelta):
    inizio, fine = date(anno, 1, 1), date(anno, 12, 31)
    regole = []
    def aggiungi(a, b, frequenza, fase):
        for d in prima_date(a, wds, fase):
            if d <= b:
                regole.append(dict(tipo=tipo, prima_data=d.isoformat(),
                                   intervallo_settimane=frequenza, fino_al=b.isoformat()))
    if scelta == 1:
        aggiungi(inizio, fine, 1, 0)
    elif scelta in (2, 3):
        aggiungi(inizio, fine, 2, scelta-2)
    elif scelta in (4, 5) and tipo == "Vegetale":
        aggiungi(inizio, date(anno, 3, 31), 2, scelta-4)
        aggiungi(date(anno, 4, 1), fine, 1, 0)
    else:
        raise ValueError("Frequenza non valida")
    return regole


def scelta_frequenza(tipo, wds, anno):
    inizio = date(anno, 1, 1)
    prima, seconda = testo_date(inizio, wds, 0), testo_date(inizio, wds, 1)
    etichette = {
        1: f"Settimanale (da {prima})",
        2: f"Ogni 2 settimane (da {prima})",
        3: f"Ogni 2 settimane (da {seconda})",
    }
    if tipo == "Vegetale":
        etichette[4] = f"Stagionale: ogni 2 settimane da {prima} fino a marzo, poi settimanale"
        etichette[5] = f"Stagionale: ogni 2 settimane da {seconda} fino a marzo, poi settimanale"
    opzioni(f"{n}. {testo}" for n, testo in etichette.items())
    default = 1 if tipo in ("Umido", "Vetro plastica lattine") else None
    return intero("Frequenza", 1, len(etichette), default, etichette)


def conflitti(config):
    inizio, fine = giorno(config["inizio"]), giorno(config["fine"])
    extra = {giorno(s) for s in config.get("giorni_rossi_extra", [])}
    ordinari = genera({**config, "spostamenti": []})
    spostati = {(giorno(s["da"]), s["tipo"]) for s in config.get("spostamenti", [])}
    return [(d, tipo, rosso(d, extra)) for d, tipo, _ in ordinari
            if inizio <= d <= fine and (d, tipo) not in spostati and rosso(d, extra)]


def spostamento_guidato(config):
    cornice("RECUPERI FESTIVI")
    pendenti = conflitti(config)
    if pendenti:
        avviso("Raccolte ordinarie su giorni rossi:")
        for d, tipo, nome in pendenti:
            print(colore(f"  | {fmt(d)} – {tipo} ({nome})", "avviso"))
    else:
        informazione("Nessuna raccolta ordinaria su giorni rossi.")
    informazione("Indica i recuperi come nel calendario ufficiale. Premi Invio per terminare.")
    informazione("Puoi selezionare più tipi con virgole se recuperati nello stesso giorno.")
    opzioni(f"{i}. {tipo}" for i, tipo in enumerate(TIPI, 1))
    while True:
        valore = domanda("Data speciale e tipo/i (es. 02/01 3,4; Invio per terminare)").strip()
        if not valore:
            break
        try:
            data_input, scelta = valore.split(maxsplit=1)
            if data_input.count("/") == 1:
                data_input += "/" + str(giorno(config["inizio"]).year)
            nuova = data_italiana(data_input)
            if not giorno(config["inizio"]) <= nuova <= giorno(config["fine"]):
                raise ValueError()
            numeri = [int(s.strip()) for s in scelta.split(",")]
            if not numeri or not all(1 <= i <= len(TIPI) for i in numeri) or len(set(numeri)) != len(numeri):
                raise ValueError()
        except ValueError:
            avviso("Inserisci una data dell'anno e uno o più tipi validi (es. 02/01 3,4).")
            continue
        risposta(f"{fmt(nuova)} | " + ", ".join(TIPI[n-1] for n in numeri))
        for n in numeri:
            tipo = TIPI[n-1]
            candidati = sorted(
                [(d, nome) for d, t, nome in conflitti(config)
                 if t == tipo and d != nuova and abs((d-nuova).days) <= 7],
                key=lambda x: (abs((x[0]-nuova).days), x[0]))
            if not candidati:
                avviso(f"Nessun giorno rosso vicino per {tipo}. Puoi indicare una data ordinaria manualmente.")
            elif len(candidati) == 1:
                d, nome = candidati[0]
                if si_no(f"{tipo}: sostituire {fmt(d)} ({nome}) con {fmt(nuova)}?"):
                    origine = d
                else:
                    origine = None
            else:
                informazione(f"Più festività possibili per {tipo}:")
                opzioni(f"{i}. {fmt(d)} ({nome})" for i, (d, nome) in enumerate(candidati, 1))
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
                avviso(f"Spostamento non applicato: {exc}")
                continue
            config["spostamenti"].append(proposta)
            risposta(f"OK: {tipo}, {fmt(origine)} → {fmt(nuova)}")
    irrisolti = conflitti(config)
    if irrisolti:
        avviso("Queste raccolte cadono ancora in giorni rossi:")
        for d,tipo,nome in irrisolti:
            print(colore(f"  | {fmt(d)} – {tipo} ({nome})", "avviso"))
        if not si_no("Mantenerle nelle date ordinarie, come confermato dal calendario ufficiale?", False):
            return False
    return True


def configura():
    cornice("CALENDARIO RACCOLTA RIFIUTI 3.1")
    informazione("Domande: ciano | Opzioni: giallo | Risposte: verde | Avvisi: rosso")
    anno = intero("Anno del calendario", 2026, 9998)
    info = riepilogo_anno(anno)
    inizio, fine = info["inizio"], info["fine"]
    cornice(f"ANNO {anno} | {fmt(inizio)} - {fmt(fine)}")
    informazione(f"Il calendario sarà calcolato SOLO per l'anno {anno}.")
    informazione("Gennaio dell'anno successivo è escluso per evitare doppioni.")
    informazione(f"{info['giorni']} giorni | {info['sabati']} sabati | {info['domeniche']} domeniche | "
          f"{info['festivita']} festività nazionali | {info['rossi']} giorni rossi (senza duplicati).")
    opzioni(["Giorni: " + " | ".join(f"{i+1} {g}" for i,g in enumerate(GIORNI))])
    informazione("Per più giorni, separali con virgola (es. 2,5). Invio accetta i giorni proposti.")
    regole = []
    defaults = ((2,), (2,), (1,4), (4,), (1,))
    for i, (tipo, giorni_default) in enumerate(zip(TIPI, defaults), 1):
        cornice(f"{i}/{len(TIPI)} | {tipo.upper()}")
        wds = giorni_scelti(giorni_default)
        scelta = scelta_frequenza(tipo, wds, anno)
        regole.extend(regole_tipo(tipo, wds, anno, scelta))
    config = dict(inizio=inizio.isoformat(), fine=fine.isoformat(), regole=regole, spostamenti=[])
    while not spostamento_guidato(config):
        avviso("Completiamo i recuperi mancanti (Ctrl+C per annullare).")
    return config


def limita_anno(config):
    """I vecchi JSON possono includere gennaio dell'anno seguente: non esportarlo."""
    anno = giorno(config["inizio"]).year
    limite = date(anno,12,31)
    if giorno(config["fine"]) > limite:
        informazione(f"Gennaio dell'anno successivo escluso: esportazione limitata al {fmt(limite)}.")
        return {**config, "fine": limite.isoformat()}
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
    global COLORI
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="Carica regole e spostamenti da un file JSON.")
    parser.add_argument("--output", type=Path, help="Nome base dei file CSV/ICS (senza estensione).")
    parser.add_argument("--no-color", action="store_true", help="Disattiva i colori (mantiene cornici ed etichette).")
    args = parser.parse_args()
    COLORI = not args.no_color and terminale_colori()
    try:
        config = json.loads(args.config.read_text(encoding="utf-8")) if args.config else configura()
        config = limita_anno(config)
        eventi = genera(config)
        base = args.output or Path(f"Raccolta_{config['inizio'][:4]}_Zero_Branco")
        paths = scrivi(eventi, base)
        if not args.config:
            config_path = base.with_name(base.name + "_config").with_suffix(".json")
            config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
            risposta(f"Configurazione riutilizzabile: {config_path}")
        cornice(f"COMPLETATO | {len(eventi)} EVENTI", "risposta")
        for path in paths:
            risposta(f"File creato: {path}")
        informazione("CSV: promemoria non supportati; impostare sul calendario Google una notifica per eventi tutto il giorno, 1 giorno prima alle 18:00.")
        informazione("ICS: promemoria incluso; verificare che Google Calendar lo mantenga dopo l'importazione.")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Errore: {exc}\n")

if __name__ == "__main__":
    main()
