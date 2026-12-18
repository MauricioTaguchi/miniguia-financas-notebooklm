"""Check the cached workbook results against the inputs printed in the guide."""
import unittest
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile


class BudgetSnapshotTest(unittest.TestCase):
    def test_published_purchase(self):
        path = Path(__file__).resolve().parents[1] / "orcamento.xlsx"
        with ZipFile(path) as book:
            sheet = ElementTree.fromstring(book.read("xl/worksheets/sheet1.xml"))
        cells = {c.attrib["r"]: c for c in sheet.findall(".//{*}c")}

        def value(address):
            return Decimal(cells[address].findtext("{*}v"))

        available = value("C10") - sum(value(f"C{i}") for i in range(11, 15)) - value("C17")
        cash, periods, payment = map(value, ("F10", "F11", "F12"))
        self.assertEqual((available, cash, periods, payment), (350, 900, 6, 160))
        reduced = available - value("F17") - payment
        self.assertEqual(reduced, -60)
        expected = {
            "F6": available - cash, "F7": available - payment, "F13": payment * periods,
            "F14": payment * periods - cash, "C19": available, "F19": reduced,
        }
        for address, result in expected.items():
            with self.subTest(cell=address):
                self.assertTrue(cells[address].findtext("{*}f"))
                self.assertEqual(value(address), result)


if __name__ == "__main__":
    unittest.main()
