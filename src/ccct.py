#!/usr/bin/env python3
#
# ccct.py
#
# CCCT map on https://coastal-climate.mit.edu/explainers/.
#
# Usage:
#   ccct.py -c CSV -i FILENAME -u URI [-o OUTPUT]
#   ccct.py -? | --help | --version
#
#   -c, --csv     path to the CSV file with a row per area (required)
#   -i, --images  file name (not a path) of the base image (required)
#   -u, --uri     URI of the directory of images (required)
#   -o, --output  path of the HTML file to write (default: STDOUT)
#   -?, --help    show the help message and exit (quote '-?' in zsh)
#   --version     show the version and exit
#
# An error in the arguments or in the CSV file, or a file that cannot be read or
# written, shows the message and the full help.
#
# Relative paths are relative to the current working directory.
#
# For example, from the root of the repository:
#   python src/ccct.py -c data/ccct.csv -i ccct.png \
#     -u https://dcpetty.dev/ccct/images/v2/ -o ccct.html
#
# For testing, in IDLE, PyCharm or Jupyter the command line is ignored, and the
# arguments for this repository are used instead, with paths that assume the
# working directory is src/.
#
# Assumptions:
# - CSV names a comma-separated file whose first line is a header, with at
#   least these columns:
#     id        image-map area identifier, used in image names (a, b, ...)
#     ulx, uly  upper left (x, y) of the area rectangle
#     lrx, lry  lower right (x, y) of the area rectangle
#     uri       link for the area
#     alt       text describing the link
# - There is one row per area. Each id is a single character, and no two rows
#   have the same id.
# - Coordinates are pixels of the image at its full (natural) size.
# - FILENAME is split into a name and an extension, such as ccct and .png. At
#   URI there is an image named FILENAME, and for each id an image of the same
#   size named {name}-{id}{extension}.
#
# Function:
# - Read and check the rows of CSV. The .CSV file is never written.
# - Create a <div> element with other elements, including a <map> element:
#   <div>
#     <map name="ccct-map">
#       <!-- ... -->
#     </map>
#     <!-- ... -->
#   </div>
# - Create one <area> element within the <map> element per row, for example:
#   <area shape="rect" coords="135,010,510,060"
#     href="https://coastal-climate.mit.edu/explainers/increasing-co2" target="_blank" rel="noopener"
#     alt="Increasing CO2 in the atmosphere"
#     onmouseover="light('a')" onmouseout="dark()" onfocus="light('a')" onblur="dark()" />
#   Each link opens in a new tab or window.
# - Add an <img> element after the <map> element:
#   <img id="ccct" usemap="#ccct-map" alt="Coastal Climate Change Toolkit"
#     style="display: block; margin: auto; max-width: 100%; height: auto; background-color: lightcoral;"
#     src="https://dcpetty.dev/ccct/images/v2/ccct.png" />
#   The image shrinks to fit a container narrower than it is, keeping its
#   proportions, but is never enlarged.
# - Add a <script> element after the <img> element, which:
#   - Defines uri and ext (the parts of the image URIs) and finds the <img>.
#   - Defines light(id) and dark(), which set the <img> src to the image for an
#     area or back to the plain image. The onmouseover and onmouseout <area>
#     events call them for mouse users, and onfocus and onblur for keyboard
#     users.
#   - Preloads the image for each id, so that the first hover over an area does
#     not wait for a download.
#   - Saves the original <area> coords and defines rescale(), which scales them
#     by the ratio of the displayed width of the <img> to its natural width, as
#     a browser does not do so itself. It does nothing while either is zero.
#   - Calls rescale() when the displayed size of the <img> changes (using a
#     ResizeObserver) and when an image loads.
# - Write the completed <div> to OUTPUT, or to STDOUT.
#
# Templates:
# - There are two, each filled in exactly once with str.format:
#     AREA_TEMPLATE  one <area> element, filled in once per row
#     DOC_TEMPLATE   the whole <div>, including the <map> tags, filled in once
#   No template produces another template. Because str.format treats { and } as
#   field markers, the literal braces of the JavaScript are doubled ({{ and }}).
#

import argparse
import csv
import os
import os.path as op
import sys
from html import escape

# Constant parameters.
# COLOR     show-through color for transparent .PNG files
# VERSION   CCCT explainer image version
COLOR, VERSION = 'lightcoral', '0.7'

# The coordinate columns, in the order that the coords attribute requires.
COORDS = ('ulx', 'uly', 'lrx', 'lry')

# HTML template for one <area> element.
AREA_TEMPLATE = """\
  <area shape="rect" coords="{coords}"
    href="{href}"
    alt="{alt}" target="_blank" rel="noopener"
    onmouseover="light('{id}')" onmouseout="dark()" onfocus="light('{id}')" onblur="dark()" />"""

# HTML template for the whole document.
DOC_TEMPLATE = """\
<!-- https://dcpetty.dev/ccct/ v{ver} -->
<div>
<map name="ccct-map">
{areas}
</map>
<img id="ccct" usemap="#ccct-map" alt="Coastal Climate Change Toolkit"
  style="display: block; margin: auto; max-width: 100%; height: auto; background-color: {color};"
  src="{uri}{ext}" />
<script>
  const uri = `{uri}`, ext = `{ext}`;
  const img = document.querySelector(`img#ccct`);
  // console.log(img);
  function light(id) {{ img.src = `${{uri}}-${{id}}${{ext}}`; }}
  function dark() {{ img.src = `${{uri}}${{ext}}`; }}

  // Preload the hover images.
  [...`{ids}`].forEach(id => {{ new Image().src = `${{uri}}-${{id}}${{ext}}`; }});

  // Scale the area coords to match the displayed size of the image.
  const areas = document.querySelectorAll(`map[name="ccct-map"] area`);
  const original = Array.from(areas, a => a.coords.split(`,`).map(Number));
  function rescale() {{
    if (!img.clientWidth || !img.naturalWidth) return;  // not yet shown
    const scale = img.clientWidth / img.naturalWidth;
    areas.forEach((a, i) =>
      a.coords = original[i].map(n => Math.round(n * scale)).join(`,`));
  }}
  new ResizeObserver(rescale).observe(img);
  img.addEventListener(`load`, rescale);
</script>
</div>
"""


def read_rows(path):
    """Return the rows of the .CSV file at path as a list of dictionaries keyed
    by column name, with surrounding whitespace removed from every value and the
    coordinates converted to int. Raise ValueError if a column is missing or,
    naming the row, if its id repeats an earlier one, if a coordinate is missing
    or is not an integer, or if the corners of a rectangle are out of order."""
    # utf-8-sig skips the byte-order mark that some spreadsheets add.
    with open(path, newline='', encoding='utf-8-sig') as f:
        rows = []
        reader = csv.DictReader(f)
        columns = ('id', 'uri', 'alt') + COORDS
        missing = [k for k in columns if k not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"missing columns in {path}: {', '.join(missing)}")
        for record in reader:
            row = {k: (record[k] or '').strip()
                   for k in columns}
            if any(row['id'] == other['id'] for other in rows):
                raise ValueError(f"row '{row['id']}': duplicate id in {path}")
            try:
                for c in COORDS:
                    row[c] = int(row[c])
            except ValueError:
                raise ValueError(f"row '{row['id']}': bad coordinate in {path}")
            if not (row['ulx'] < row['lrx'] and row['uly'] < row['lry']):
                raise ValueError(f"row '{row['id']}': corners out of order")
            rows.append(row)
    return rows


def area_element(row):
    """Return the <area> element for one row. Coordinates are padded with zeros
    to at least three digits, and attribute values are escaped for HTML."""
    return AREA_TEMPLATE.format(
        coords=','.join(f"{row[c]:03d}" for c in COORDS),
        href=escape(row['uri']),
        alt=escape(row['alt']),
        id=escape(row['id']),
    )


def document(rows, image, uri):
    """Return the complete <div> for the list of rows, using the base image
    named image in the directory at uri."""
    image_base, image_ext = op.splitext(image)
    return DOC_TEMPLATE.format(
        ver=VERSION,
        areas='\n'.join(area_element(row) for row in rows),
        color=COLOR,
        ids=''.join(row['id'] for row in rows),
        uri=escape(uri.rstrip('/') + '/' + image_base),
        ext=escape(image_ext),
    )


def write_html(csv_path, image, uri, output):
    """Read the .CSV file at csv_path and write the .HTML to the file at output,
    or to STDOUT if output is None."""
    # Build the whole document first, so that a bad .CSV file leaves any
    # existing .HTML file untouched.
    html_doc = document(read_rows(csv_path), image, uri)
    # Report to STDERR, leaving STDOUT for HTML.
    if output is None:
        print("Writing STDOUT...", file=sys.stderr)
        sys.stdout.write(html_doc)
        return
    print(f"Writing {output}...", file=sys.stderr)
    with open(output, 'w', encoding='utf-8') as f:
        f.write(html_doc)


class OptionParser(argparse.ArgumentParser):
    """An ArgumentParser with -? (rather than -h) and --help, --version, and
    the full help after any error message."""

    def __init__(self, **kwargs):
        super().__init__(add_help=False, **kwargs)
        self.add_argument('-?', '--help', action='help',
                          help='show this help message and exit')
        self.add_argument('--version', action='version',
                          version=f'%(prog)s {VERSION}')

    def error(self, message):
        sys.stderr.write(f"\n{self.prog} error: {message}\n\n")
        self.print_help(sys.stderr)
        self.exit(2)


def filename(value):
    """Return value if it is a plain file name, for use as an argparse type.
    Raise ArgumentTypeError if it is empty, . or .., or has a directory
    part."""
    if value in ('', '.', '..') or op.basename(value) != value:
        raise argparse.ArgumentTypeError(
            f"'{value}' must be a filename, not a path")
    return value


def main(argv):
    """Parse the command-line options in argv, whose first item is the program
    name, and write the .HTML."""
    description = """Write the HTML image map for the areas in a CSV file."""

    def formatter(prog):
        return argparse.ArgumentDefaultsHelpFormatter(prog,
            max_help_position=30)

    parser = OptionParser(description=description, formatter_class=formatter)
    # SUPPRESS keeps "(default: None)" out of the help.
    parser.add_argument('-c', '--csv', metavar='CSV', dest='csv_path',
                        required=True, default=argparse.SUPPRESS,
                        help='path to the CSV file')
    parser.add_argument('-i', '--images', metavar='FILENAME', dest='image',
                        type=filename, required=True,
                        default=argparse.SUPPRESS,
                        help='file name of the base image')
    parser.add_argument('-u', '--uri', metavar='URI', required=True,
                        default=argparse.SUPPRESS,
                        help='URI of the directory of images')
    parser.add_argument('-o', '--output', metavar='OUTPUT',
                        default=argparse.SUPPRESS,
                        help='HTML file to write (default: STDOUT)')

    ns = parser.parse_args(args=argv[1:])
    try:
        write_html(ns.csv_path, ns.image, ns.uri, getattr(ns, 'output', None))
    except (OSError, ValueError) as e:
        parser.error(str(e))


if __name__ == '__main__':
    is_idle, is_pycharm, is_jupyter = (
        'idlelib.run' in sys.modules,
        os.getenv('PYCHARM_HOSTED') == '1',
        'ipykernel' in sys.modules,
    )
    argv = sys.argv
    if is_idle or is_pycharm or is_jupyter:     # testing
        argv = [
            'ccct.py', '-c', '../data/ccct.csv', '-i', 'ccct.png',
            '-u', 'https://dcpetty.dev/ccct/images/v2/',
        ]
    main(argv)
