#!/usr/bin/env python3
#
# copy.py
#
# Copy CCCT image files from one directory to a fixed format in another.
#
# Usage:
#   copy.py -c CSV -i FILENAME [-s FROM_DIR] [-d TO_DIR] [-n]
#   copy.py -? | --help | --version
#
#   -c, --csv     path to the CSV file with a row per area (required)
#   -i, --images  name (not path) of the base image file in FROM_DIR (required)
#   -s, --source  directory of source images (default: ../data from the
#                 directory of this script)
#   -d, --dest    destination directory (default: ../images from the directory
#                 of this script)
#   -n, --dry-run list the copies without making them
#   -?, --help    show the help message and exit (quote '-?' in zsh)
#   --version     show the version and exit
#
# An error in the arguments, or a missing file, shows the message and the full
# help.
#
# Relative paths given as arguments are relative to the current working
# directory. The default directories are relative to the script, and are shown
# in the help as paths from the current working directory.
#
# For example, from the root of the repository:
#   python src/copy.py -c ./data/ccct.csv -i ccct.png \
#     -s ./data/images -d ./images/v2
#
# For testing, in IDLE, PyCharm or Jupyter the command line is ignored, and the
# arguments for this repository are used instead, with paths that assume the
# working directory is src/.
#
# Function:
# - Split FILENAME into a name and an extension, such as ccct and .png.
# - Check that every source file exists, so that nothing is copied if any is
#   missing.
# - Copy FROM_DIR/FILENAME to TO_DIR, keeping its name.
# - For each row of the CSV file, copy one image from FROM_DIR to
#   TO_DIR/{name}-{id}{extension}, where id is from the row. The source file is
#   named by the row's file column, if the CSV has one and it is not blank;
#   otherwise it is {id}{extension}. The order of the rows does not affect the
#   names.
# - TO_DIR is created if it does not exist.
# - With --dry-run, TO_DIR is not created and nothing is copied.
#

import argparse
import csv
import os
import os.path as op
import shutil as su
import sys

VERSION = '0.7'


def copy(from_path, to_path, dry_run=False):
    """Copy the file at from_path to to_path, reporting both. If dry_run, only
    report them."""
    print(f"  {from_path}\n\u2192 {to_path}")
    if not dry_run:
        su.copy(from_path, to_path)


def copy_images(csv_path, image, from_dir, to_dir, dry_run=False):
    """Copy the base image, and the source image for each row of the CSV file
    at csv_path, from from_dir to to_dir. Name each copy for a row after the
    base image and the id of the row. If dry_run, change nothing. Raise
    FileNotFoundError, before copying anything, if a file is missing."""
    image_base, image_ext = op.splitext(image)

    # utf-8-sig skips the byte-order mark that some spreadsheets add.
    with open(csv_path, newline='', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))

    # Pairs of (source file name, destination file name).
    names = [(image, image)] + [
        (row.get('file') or f"{row['id']}{image_ext}",
         f"{image_base}-{row['id']}{image_ext}") for row in rows]

    missing = [op.join(from_dir, source) for source, _ in names
               if not op.isfile(op.join(from_dir, source))]
    if missing:
        raise FileNotFoundError(f"missing source files: {', '.join(missing)}")

    if not dry_run:
        os.makedirs(to_dir, exist_ok=True)
    for source, dest in names:
        copy(op.join(from_dir, source), op.join(to_dir, dest), dry_run)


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


def script_relative(path):
    """Return path, taken relative to the directory of this script, as a path
    relative to the current working directory. Without __file__, as in a
    notebook cell, take it relative to the current working directory."""
    here = (op.dirname(op.realpath(__file__))
            if '__file__' in globals() else os.getcwd())
    return op.relpath(op.join(here, path))


def filename(value):
    """Return value if it is a plain file name, for use as an argparse type.
    Raise ArgumentTypeError if it is empty, . or .., or has a directory
    part."""
    if value in ('', '.', '..') or op.basename(value) != value:
        raise argparse.ArgumentTypeError(
            f"'{value}' must be a filename in source directory, not a path")
    return value


def main(argv):
    """Parse the command-line options in argv, whose first item is the program
    name, and copy the image files."""
    description = """Copy base image and an image for each row of CSV
    from source directory to destination directory."""

    def formatter(prog):
        return argparse.ArgumentDefaultsHelpFormatter(prog,
            max_help_position=30)

    parser = OptionParser(description=description, formatter_class=formatter)
    # SUPPRESS keeps "(default: None)" out of the help for required options.
    required = argparse.SUPPRESS
    arguments = [
        # c1, c2, metavar, dest, type, default, help
        ('-c', '--csv', 'CSV', 'csv_path', str, required,
         'path to the CSV file'),
        ('-i', '--images', 'FILENAME', 'image', filename, required,
         'name of the base image file in source directory'),
        ('-s', '--source', 'FROM_DIR', 'from_dir', str, script_relative('../data'),
         'directory of source images'),
        ('-d', '--dest', 'TO_DIR', 'to_dir', str, script_relative('../images'),
         'destination directory'),
    ]
    for c1, c2, metavar, dest, kind, default, text in arguments:
        parser.add_argument(c1, c2, metavar=metavar, dest=dest, type=kind,
                            default=default, required=default is required,
                            help=text)
    parser.add_argument('-n', '--dry-run', action='store_true',
                        default=argparse.SUPPRESS,
                        help='list the copies without making them')

    ns = parser.parse_args(args=argv[1:])
    try:
        copy_images(**vars(ns))
    except FileNotFoundError as e:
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
            'copy.py', '-c', '../data/ccct.csv', '-i', 'ccct.png',
            '-s', '../data/images/v2',
            '-d', '../images/v2', '-n',
        ]
    main(argv)
