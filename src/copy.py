#!/usr/bin/env python3
#
# copy.py
#
# Copy CCCT files from image_src dir to a fixed format in image_dest dir.
# main(ver) copies one image for each row of the CSV file named in data[ver],
# to f"{image_base}-{id}{image_ext}" in image_dest, where id is from the row.
# The source file is named by the row's file column, if the CSV has one and it
# is not blank; otherwise it is f"{id}{image_ext}". The order of the rows does
# not affect the names. The plain image, f"{image_base}{image_ext}", is not
# copied.
#

import csv
import os.path as op
import shutil as su

# Coastal Climate Change Toolkit
image_base = 'ccct'         # base filename of destination images
image_ext = '.png'          # destination image filename extension
version = 'v2'              # default data key

data = {
    'v2':   # V2 from 2026/12.
        (
            '../data/ccct-explainer-graphics-v2/',  # image source directory
            '../images/v2/',                        # image destination directory
            '../data/ccct.csv',                     # CSV file with a row per area
        ),
    }


def main(ver):
    """Copy the source image for each row of the CSV file in data[ver] to its
    destination directory, naming each copy for the id of its row."""
    # Paths are relative to the directory of this script.
    here = op.dirname(op.realpath(__file__))
    src_dir, dest_dir, csv_path = (
        op.realpath(op.join(here, path)) for path in data[ver])

    # utf-8-sig skips the byte-order mark that some spreadsheets add.
    with open(csv_path, newline='', encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            name = row.get('file') or f"{row['id']}{image_ext}"
            from_path = op.join(src_dir, name)
            to_path = op.join(dest_dir, f"{image_base}-{row['id']}{image_ext}")
            print(f"  {from_path}\n\u2192 {to_path}")
            su.copy(from_path, to_path)


if __name__ == '__main__':
    main(version)