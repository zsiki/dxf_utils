"""Regression tests for DXF block to SVG conversion."""

import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import ezdxf
from block2svg import Block2


class PolylineArcTest(unittest.TestCase):
    def export_arc(self, points, closed):
        doc = ezdxf.new()
        block = doc.blocks.new("symbol")
        block.add_lwpolyline(points, format="xyb", close=closed)
        converter = Block2("", "*", ".", "svg", 100, 100, False, -1, 1, "black")
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "symbol.svg"
            converter.block2svg(block).saveSvg(str(output))
            path = ET.parse(output).find(".//{http://www.w3.org/2000/svg}path")
            args = path.get("d").split("A")[1].split("Z")[0]
            return [float(value) for value in args.replace(",", " ").split()]

    def test_first_segment_is_an_arc(self):
        arc = self.export_arc([(2, 3, 1), (12, 3, 0)], closed=False)
        self.assertEqual(arc[:2], [5, 5])
        self.assertEqual(arc[-2:], [12, -3])

    def test_closing_arc_returns_to_first_vertex(self):
        arc = self.export_arc([(2, 3, 0), (8, 3, 0), (8, 11, -1)], closed=True)
        self.assertEqual(arc[:2], [5, 5])
        self.assertEqual(arc[-2:], [2, -3])


if __name__ == "__main__":
    unittest.main()
