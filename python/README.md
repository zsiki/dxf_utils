# dxf_utils

## Python scripts

These scripts are based on [EZDXF](https://github.com/mozman/ezdxf).

Start scripts without any parameter or --help switch to get usage tipps

* dxfinfo.py  - statistics about entities and layers in a DXF file
* dxfinfo_gui.py - graphical user interface to dxfinfo.py
* block2svg.py - convert CAD blocks to SVG or PNG
* block2svg_gui.py - graphical user interface to block2svg.py
* block2ttf.py - convert CAD blocks to TTF file
* cp2templ.py - copy the entity section of a DXF file to a template DXF
* cp2templ_gui.py - graphical user interface to cp2templ.py
* dxf_filter.py - filter dxf file using layers and/or entity types
* ins2csv.py - create CSV file from block insert entities of a DXF file with block attributes
* shp2dxf.py - convert a group of SHP to dxf
* shp2dxf_gui.py - graphical user interface to shp2dxf.py
* text2csv.py - create CSV file from the TEXT entities of a DXF file
* blk2csv.py - create CSV file from the INSERT entities of a DXF file (same as ins2csv without block attributes)

### dxfinfo

```
usage: dxfinfo.py [-h] [-t TEMPLATE] [-l LAYER_NAME] [-n NUM_LENGTH]
                  [-o OUT_FILE] [-e]
                  file_name

positional arguments:
  file_name             DXF file to process

options:
  -h, --help            show this help message and exit
  -t, --template TEMPLATE
                        Template DXF to compare layers, blocks (optional)
  -l, --layer_name LAYER_NAME
                        Length of layer name field in output, default: 32
  -n, --num_length NUM_LENGTH
                        Length of numbers in output, default: 6
  -o, --out_file OUT_FILE
                        Output file name, default: stdout
  -e, --empty_layers    Show empty layers, too
```

All switches are optional. If a template DXF file given only the layer names
and block definitions are compared between the two DXF files.

Sample output:

```
python3 dxfinfo.py -e test1.dxf
test1.dxf version: AC1009 AutoCAD R11/R12
EXTMIN: 84862.540 347.660 0.000
EXTMAX: 91515.440 4415.080 0.000

Layer                             POINT   TEXT
CN                                    0      8
PN                                    0      8
PT                                    8      0
ZN                                    0      2

TOTAL                                 8     18

Empty layers:
0
Defpoints

```
