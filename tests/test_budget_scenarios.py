"""Recalculate the published formulas in disposable copies with LibreOffice Calc."""

import shutil
import subprocess
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

BOOK = Path(__file__).resolve().parents[1] / "orcamento.xlsx"
SHEET = "xl/worksheets/sheet1.xml"

# Inputs changed from the published example, followed by independently checked results.
CASES = {
    "one_payment": ({"F11": 1, "F12": 900}, {"F7": -550, "F13": 900, "F18": 0, "F19": 100}),
    "same_total": ({"F12": 150}, {"F7": 200, "F13": 900, "F14": 0, "F19": -50}),
    "break_even": ({"F17": 190}, {"F18": 160, "F19": 0}),
    "higher_expenses": ({"C14": 500}, {"C19": 250, "F19": -160}),
    "no_drop": ({"F17": 0}, {"F19": 190}),
    "invalid_count": ({"F11": 1.5}, {"F13": None, "F18": None, "F19": None}),
}


def scenario_copy(path, inputs):
    with ZipFile(BOOK) as original, ZipFile(path, "w") as scenario:
        for entry in original.infolist():
            content = original.read(entry)
            if entry.filename == SHEET:
                sheet = ET.fromstring(content)
                cells = {c.get("r"): c for c in sheet.findall(".//{*}c")}
                for address, amount in inputs.items():
                    cell = cells[address]
                    if cell.find("{*}f") is not None:
                        raise ValueError(f"{address} is a formula, not an input")
                    cell.find("{*}v").text = str(amount)
                # Calc must evaluate every formula even when its saved value is correct.
                for cell in cells.values():
                    saved = cell.find("{*}v")
                    if cell.find("{*}f") is not None and saved is not None:
                        cell.remove(saved)
                content = ET.tostring(sheet, encoding="utf-8", xml_declaration=True)
            scenario.writestr(entry, content)


class BudgetScenarios(unittest.TestCase):
    def test_recalculated_balances(self):
        calc = shutil.which("soffice") or shutil.which("libreoffice")
        self.assertIsNotNone(calc, "Instale o LibreOffice Calc para testar o recálculo.")
        original = BOOK.read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            output = root / "results"
            output.mkdir()
            inputs = []
            for name, (changes, _) in CASES.items():
                path = root / f"{name}.xlsx"
                scenario_copy(path, changes)
                inputs.append(path)
            result = subprocess.run(
                [calc, f"-env:UserInstallation={(root / 'profile').as_uri()}", "--headless",
                 "--convert-to", "xlsx", "--outdir", output, *inputs],
                check=True, capture_output=True, text=True, timeout=180,
            )
            for name, (_, expected) in CASES.items():
                path = output / f"{name}.xlsx"
                self.assertTrue(path.exists(), result.stdout + result.stderr)
                with ZipFile(path) as book:
                    sheet = ET.fromstring(book.read(SHEET))
                cells = {c.get("r"): c for c in sheet.findall(".//{*}c")}
                for address, value in expected.items():
                    with self.subTest(scenario=name, cell=address):
                        cell = cells[address]
                        self.assertIsNotNone(cell.find("{*}f"))
                        self.assertNotEqual(cell.get("t"), "e")
                        actual = cell.findtext("{*}v")
                        if value is None:
                            self.assertIn(actual, (None, ""))
                        else:
                            self.assertEqual(Decimal(actual), value)
        self.assertEqual(BOOK.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
