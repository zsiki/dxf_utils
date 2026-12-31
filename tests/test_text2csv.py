import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import ezdxf


class TestTextExport(unittest.TestCase):
    def test_text_and_mtext_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            doc = ezdxf.new()
            model = doc.modelspace()
            model.add_text('ordinary label')
            model.add_text('part; "red"')
            model.add_mtext(r'first; line\Psecond "line"')
            source = root / 'labels.dxf'
            output = root / 'labels.csv'
            doc.saveas(source)
            subprocess.run(
                [sys.executable, str(Path(__file__).resolve().parents[1] / 'python/text2csv.py'), str(source), str(output)],
                check=True,
            )
            with output.open(newline='', encoding='utf-8') as handle:
                rows = list(csv.reader(handle, delimiter=';'))
            self.assertEqual(rows[0], ['x', 'y', 'z', 'rotation', 'layer', 'text'])
            self.assertEqual([r[-1] for r in rows[1:]], ['ordinary label', 'part; "red"', 'first; line|second "line"'])
            self.assertTrue(all(len(row) == 6 for row in rows))
