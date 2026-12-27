import csv
import io
from contextlib import redirect_stdout
import json
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch
import genera_raccolta as app

HERE = Path(__file__).parent

class CalendarioTest(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((HERE / "raccolta_2027_config.json").read_text(encoding="utf-8"))

    def test_config_2027_compatibile(self):
        eventi = app.genera(self.config)
        self.assertEqual(len(eventi), 255)
        self.assertEqual(sum(d.year == 2027 for d,_,_ in eventi), 255)
        speciali = {(d.isoformat(), t) for d,t,desc in eventi if desc}
        self.assertEqual(speciali, {(s["a"],s["tipo"]) for s in self.config["spostamenti"]})
        self.assertEqual(app.conflitti(self.config), [])
        with tempfile.TemporaryDirectory() as tmp:
            csv_file, ics_file = app.scrivi(eventi, Path(tmp)/"test")
            with csv_file.open(encoding="utf-8",newline="") as stream:
                self.assertEqual(len(list(csv.DictReader(stream))), 255)
            self.assertEqual(ics_file.read_text(encoding="utf-8").count("TRIGGER:-PT6H"),255)

    def test_festivita(self):
        self.assertEqual(app.rosso(date(2027,1,1)), "Capodanno")
        self.assertEqual(app.rosso(date(2027,3,29)), "Pasquetta")
        self.assertEqual(app.rosso(date(2028,4,17)), "Pasquetta")
        self.assertEqual(app.rosso(date(2027,10,4)), "San Francesco d'Assisi")
        self.assertEqual(app.rosso(date(2027,1,3)), "Domenica")
        self.assertIsNone(app.rosso(date(2027,1,9)))
        self.assertEqual(app.rosso(date(2027,1,9),{date(2027,1,9)}), "Festività locale o giorno speciale")

    def test_recupero_automatico(self):
        cfg = {**self.config, "spostamenti":[]}
        self.assertEqual(len(app.conflitti(cfg)), 5)
        with patch("builtins.input",side_effect=[
            "02/01 3,4", "", "",
            "09/01 1", "",
            "29/05 2", "",
            "04/12 1", "", ""
        ]):
            self.assertTrue(app.spostamento_guidato(cfg))
        self.assertEqual(app.genera(cfg),app.genera(self.config))

    def test_interattivo_2027(self):
        # Soltanto anno, giorni e frequenza per ciascuna tipologia.
        with patch("builtins.input", side_effect=[
            "2027",
            "", "2",  # secco: primo mercoledì
            "", "3",  # carta: secondo mercoledì
            "", "",   # umido: settimanale
            "", "",   # vetro: settimanale
            "", "5",  # vegetale: stagionale dal secondo martedì
            "02/01 3,4", "", "",
            "09/01 1", "",
            "29/05 2", "",
            "04/12 1", "", ""
        ]):
            cfg = app.configura()
        self.assertEqual(app.genera(cfg),app.genera(self.config))

    def test_anno_e_bisestile(self):
        for anno, gg in [(2027,365),(2028,366)]:
            info=app.riepilogo_anno(anno)
            self.assertEqual(info["giorni"],gg)
            self.assertEqual(info["inizio"],date(anno,1,1))
            self.assertEqual(info["fine"],date(anno,12,31))
        vecchio = {**self.config,"fine":"2028-01-31"}
        self.assertEqual(app.limita_anno(vecchio)["fine"],"2027-12-31")

    def test_fasi_quindicinali(self):
        regole=app.regole_tipo("Carta",(2,),2027,3)
        self.assertEqual(regole[0]["prima_data"],"2027-01-13")
        self.assertEqual(regole[0]["intervallo_settimane"],2)
        regole=app.regole_tipo("Vegetale",(1,),2027,5)
        self.assertEqual([r["prima_data"] for r in regole],["2027-01-12","2027-04-06"])

    def test_stile_cornici_e_colori(self):
        for attivi in (False, True):
            stream = io.StringIO()
            with patch.object(app, "COLORI", attivi), redirect_stdout(stream):
                app.cornice("CARTA")
                app.opzioni(["1. Settimanale", "2. Quindicinale"])
                with patch("builtins.input", return_value="2") as inp:
                    self.assertEqual(app.intero("Frequenza",1,2), 2)
                    prompt=inp.call_args.args[0]
                app.avviso("Data non valida")
            output=stream.getvalue()
            for testo in ("| CARTA |","[OPZIONI]","[RISPOSTA] 2","[ATTENZIONE]"):
                self.assertIn(testo,output)
            self.assertIn("[DOMANDA]",prompt)
            self.assertEqual("\x1b[" in output,attivi)
            self.assertEqual("\x1b[" in prompt,attivi)

    def test_no_color_rispettato(self):
        with patch.dict("os.environ",{"NO_COLOR":"1"}):
            self.assertFalse(app.terminale_colori())

    def test_rosso_non_risolto_richiede_conferma(self):
        cfg = {**self.config,"spostamenti":[]}
        with patch("builtins.input",side_effect=["",""]):
            self.assertFalse(app.spostamento_guidato(cfg))
        with patch("builtins.input",side_effect=["","s"]):
            self.assertTrue(app.spostamento_guidato(cfg))

if __name__ == "__main__":
    unittest.main()
