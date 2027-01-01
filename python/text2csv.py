#!/usr/bin/env python3
""" create a csv file from dxf TEXT entites
    x, y, z, rotation, layer and text are written to the output
    text fields are in doubel apostrophe in the output, internal double apostrophes are
    escaped
"""

import sys
import re
import os.path
import argparse
import ezdxf

def escape_apostrophe(txt):
    """ handle apostrophe in string for CSV output (e.g. duplicate double apostrophes)

        :param txt: text to handle
        :returns: changed text
    """
    return '"' + re.sub('"', '""', txt) + '"'

def print_text(e, fo, separator, escape):
    """ print data of an TEXT entity

        :param e: entity to process
        :param separator: output field separator
        :param escape: escape quotes and field separators in text field
        :param fo: output file to write to
    """
    pos = e.dxf.insert
    txt = e.dxf.text
    layer = e.dxf.layer
    if escape:
        txt = escape_apostrophe(txt)
        layer = escape_apostrophe(layer)
    print(separator.join([f'{pos[0]:.3f}', f'{pos[1]:.3f}', f'{pos[2]:.3f}',
                          f'{e.dxf.rotation:.4f}', layer, txt]), file=fo)

def print_mtext(e, fo, separator, escape, multiline):
    """ print data of an MTEXT entity, multiline texts are separated by '|'

        :param e: entity to process
        :param separator: output field separator
        :param escape: escape quotes and field separators in text field
        :param multiline: multiline text separator
        :param fo: output file to write to
    """
    pos = e.dxf.insert
    txt = multiline.join(e.plain_text(split=True))
    layer = e.dxf.layer
    if escape:
        txt = escape_apostrophe(txt)
        layer = escape_apostrophe(layer)
    print(separator.join([f'{pos[0]:.3f}', f'{pos[1]:.3f}', f'{pos[2]:.3f}',
                          f'{e.dxf.rotation:.4f}', layer, txt]), file=fo)

parser = argparse.ArgumentParser()
parser.add_argument('name', metavar='file_name', type=str, nargs=1,
                    help='DXF file to process')
parser.add_argument('-o', '--output', type=str, default=None,
                    help='Output CSV file name, default: same as DXF file name')
parser.add_argument('-s', '--separator', type=str, default=';',
                    help='Output CSV separator, default: ;')
parser.add_argument('-m', '--multiline', type=str, default='|',
                    help='Output separator inside multiline MTEXT field, default: |')
parser.add_argument('-e', '--escape', action="store_true",
                    help='escape separator and double apostrophe in the output text field')

args = parser.parse_args()

fin = args.name[0]
if args.output is None:
    fout = os.path.splitext(fin)[0] + '.csv'
else:
    fout = args.output
try:
    doc = ezdxf.readfile(fin)
except IOError:
    print(f'DXF input failed {fin}')
    sys.exit(1)
try:
    fo = open(fout, 'w', encoding=sys.getdefaultencoding())
except:
    print(f'File creation failed {fout}')
    sys.exit(2)

# header for output
print(args.separator.join(["x", "y", "z", "rotation", "layer", "text"]), file=fo)
msp = doc.modelspace()
# entity query for all TEXT entities in modelspace
for e in msp.query("TEXT"):
    print_text(e, fo, args.separator, args.escape)
# entity query for all MTEXT entities in modelspace
for e in msp.query("MTEXT"):
    print_mtext(e, fo, args.separator, args.escape, args.multiline)
