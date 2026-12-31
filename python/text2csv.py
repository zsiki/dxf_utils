#!/usr/bin/env python3
""" create a csv file from dxf TEXT entites
    x, y, z, rotation, layer and text are written to the output
"""

import csv
import sys
import os.path
import ezdxf

def print_text(e, fo):
    """ print data of an TEXT entity

        :param e: entity to process
        :param fo: output file to write to
    """
    pos = e.dxf.insert
    csv.writer(fo, delimiter=';', lineterminator='\n').writerow(
        [f'{pos[0]:.3f}', f'{pos[1]:.3f}', f'{pos[2]:.3f}',
         f'{e.dxf.rotation:.4f}', e.dxf.layer, e.dxf.text])

def print_mtext(e, fo):
    """ print data of an MTEXT entity, multiline texts are separated by '|'

        :param e: entity to process
        :param fo: output file to write to
    """
    pos = e.dxf.insert
    rot = e.get_rotation()
    csv.writer(fo, delimiter=';', lineterminator='\n').writerow(
        [f'{pos[0]:.3f}', f'{pos[1]:.3f}', f'{pos[2]:.3f}',
         f'{rot:.4f}', e.dxf.layer, "|".join(e.plain_text(split=True))])

if len(sys.argv) < 2:
    print(f'Usage: {sys.argv[0]} input_dxf [output_csv]')
    sys.exit(0)

fin = sys.argv[1]
if len(sys.argv) < 3:
    fout = os.path.splitext(fin)[0] + '.csv'
else:
    fout = sys.argv[2]
try:
    doc = ezdxf.readfile(fin)
except IOError:
    print(f'DXF input failed {fin}')
    sys.exit(1)
try:
    fo = open(fout, 'w', encoding=sys.getdefaultencoding(), newline='')
except:
    print(f'File creation failed {fout}')
    sys.exit(2)

# header for output
print("x;y;z;rotation;layer;text", file=fo)
msp = doc.modelspace()
# entity query for all TEXT entities in modelspace
for e in msp.query("TEXT"):
    print_text(e, fo)
# entity query for all MTEXT entities in modelspace
for e in msp.query("MTEXT"):
    print_mtext(e, fo)
