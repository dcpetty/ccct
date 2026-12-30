#!/usr/bin/env python3
#
# copy.py
#
# Copy CCCT files from image_src dir to a fixed format in image_dest dir.
# main(ver) copies the files listed under data[ver].
#

import os.path as op
import shutil as su

# Coastal Climate Change Toolkit
image_base = 'ccct'    # base filename of destination images
image_ext = '.png'          # destination image filename extension
version = 'v2'              # default data key

data = {
    'v2':   # V2 from 2026/12.
        [
            '../data/ccct-explainer-graphics-v2/',  # image source directory
            '../images/v2/',                        # image destination directory
            # A list of 16 files in order.
            # - The 1st corresponds to f"{image_base}-a{ext}"
            # - The 2nd corresponds to f"{image_base}-b{ext}"
            # ...
            # - The 16th corresponds to f"{image_base}-p{ext}"
            # NB: These are ordered in the correct tab order for the map
            [ l for l in """
a.png
b.png
d.png
e.png
f.png
g.png
c.png
h.png
j.png
i.png
m.png
l.png
n.png
o.png
p.png
q.png
            """.split('\n') if l.strip() ],
        ],
    }


def main(ver):
    """Copy the files listed in data[ver] from its source directory to its
    destination directory, renaming them in order to -a, -b, and so on."""
    image_src, image_dest, files = data[ver]
    # print(image_src, image_dest, files)

    # Copy the files accordingly
    src_dir = op.realpath(op.join(op.dirname(op.realpath(__file__)), image_src))
    dest_dir = op.realpath(op.join(op.dirname(op.realpath(__file__)), image_dest))
    # print(image_src, image_dest)

    for i, name in enumerate(files):
        from_path = op.join(src_dir, name)
        to_path = op.join(dest_dir, f"{image_base}-{chr(ord('a') + i)}{image_ext}")
        print(f"  {from_path}\n\u2192 {to_path}")
        su.copy(from_path, to_path)


if __name__ == '__main__':
    main(version)
