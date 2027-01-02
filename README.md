# ccct

Files for generating [HTML](./ccct.html) to go with [*Coastal Climate Change Toolkit*](https://coastal-climate.mit.edu/) (CCCT) [explainers](https://coastal-climate.mit.edu/explainers/).

<p style="width: 50%; margin: auto; border: thin solid rebeccapurple;">
<iframe loading="lazy" src="https://dcpetty.dev/ccct/ccct.html" title="CCCT map" scrolling="no"
  style="display: block; margin: 0 auto; border: 0; width: 100%; max-width: 666px; height: auto; aspect-ratio: 650 / 842;">
</iframe>
</p>

## To use this [repository](https://github.com/dcpetty/ccct)

- Get the repository with:

<pre><span style="color: green; user-select: none;">% </span>git clone https://github.com/dcpetty/ccct.git</pre>

> Using this repository as an example (with `${PWD}` as `ccct`), the BASE\_IMAGE file is `ccct.png`, the CSV file is `./data/ccct.csv`, the SOURCE\_DIR is `./data/images/v2/`, the DEST\_DIR is `./images/v2/`, the IMAGES\_URI is `https://dcpetty.dev/ccct/images/v2/`, and the generated HTML file is `./ccct.html`.

- Create a base image for the image [`<map>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/map), plus one same-sized copy per clickable region with that region highlighted, and put them in SOURCE\_DIR.
- Create a CSV file with columns: `id,ulx,uly,lrx,lry,uri,alt,file` as follows:
  - `id`: a single character that is unique to the area, and names its copied image (*e.g.* `a` gives `ccct-a.png`)
  - `ulx`, `uly`: the upper-left corner of the rectangle, in pixels of the full-size image, measured from its upper-left corner
  - `lrx`, `lry`: the lower-right corner, which must be to the right of and below the upper-left corner
  - `uri`: the link to open when the area is clicked
  - `alt`: a description of the link, read by screen readers
  - `file`: the name of the area's highlight image in SOURCE\_DIR; if blank, `{id}.png` (using the BASE\_IMAGE extension)
  - Row order sets the keyboard tab order, and where areas overlap, the earlier row wins
- Use `copy.py` to copy BASE\_IMAGE, and the highlight images listed in CSV, from SOURCE\_DIR to DEST\_DIR. 
  - `-c`, `--csv`: the CSV file (required)
  - `-i`, `--images`: the file name, not a path, of BASE\_IMAGE in SOURCE\_DIR (required)
  - `-s`, `--source`: SOURCE\_DIR (default: `data` in the repo)
  - `-d`, `--dest`: DEST\_DIR, created if needed (default: `images` in the repo)
  - `-n`, `--dry-run`: list the copies without actually copying them
  - `-?`, `--help`: show help (quote `'-?'` in zsh); `--version`: show the version
  - BASE\_IMAGE keeps its name, and each highlight image is copied as `ccct-{id}.png`
  - If any source file is missing, nothing is copied

<pre><span style="color: green; user-select: none;">% </span>python3 ./src/copy.py -c ./data/ccct.csv -i ccct.png \
    -s ./data/images/v2/ -d ./images/v2/</pre>

<pre><span style="color: green; user-select: none;">% </span>python3 ./src/copy.py --help
usage: copy.py [-?] [--version] -c CSV -i FILENAME [-s FROM_DIR] [-d TO_DIR]
               [-n]

Copy base image and an image for each row of CSV from source directory to
destination directory.

options:
  -?, --help             show this help message and exit
  --version              show program's version number and exit
  -c, --csv CSV          path to the CSV file
  -i, --images FILENAME  name of the base image file in source directory
  -s, --source FROM_DIR  directory of source images (default: data)
  -d, --dest TO_DIR      destination directory (default: images)
  -n, --dry-run          list the copies without making them</pre>

- Commit and push DEST\_DIR so that images appear at IMAGES\_URI
- Use `ccct.py` to generate HTML image map from CSV using images at IMAGES_URI.
  - `-c`, `--csv`: the CSV file (required)
  - `-i`, `--images`: the file name, not a path, of BASE\_IMAGE (required)
  - `-u`, `--uri`: IMAGES\_URI, the web address of the folder holding the copied images (required)
  - `-o`, `--output`: the HTML file to write (default: STDOUT)
  - `-?`, `--help`: show help (quote `'-?'` in zsh); `--version`: show the version
  - The HTML contains the image map, the image, and the script that highlights areas, preloads images, and resizes the areas &mdash; the script preload code *requires* that IDs in the CSV are a single character
  - The `file` column is ignored

<pre><span style="color: green; user-select: none;">% </span>python3 ./src/ccct.py -c ./data/ccct.csv -i ccct.png \
    -u https://dcpetty.dev/ccct/images/v2/ -o ./ccct.html</pre>

<pre><span style="color: green; user-select: none;">% </span>python3 ./src/ccct.py --help
usage: ccct.py [-?] [--version] -c CSV -i FILENAME -u URI [-o OUTPUT]

Write the HTML image map for the areas in a CSV file.

options:
  -?, --help             show this help message and exit
  --version              show program's version number and exit
  -c, --csv CSV          path to the CSV file
  -i, --images FILENAME  file name of the base image
  -u, --uri URI          URI of the directory of images
  -o, --output OUTPUT    HTML file to write (default: STDOUT)</pre>

## Version 0.7

CCSAE is now the [Coastal Climate Change Toolkit](https://coastal-climate.mit.edu/) (CCCT). It started as a copy of the [CCSAE](https://dcpetty.dev/ccsae/) repository. The changes from version 0.6 are:

- **Name:** CCSAE is now CCCT in file names, the image map, the image ID and the image `alt` text
- **Repository:** moved from [`ccsae`](https://github.com/dcpetty/ccsae) to [`ccct`](https://github.com/dcpetty/ccct), published at [dcpetty.dev/ccct](https://dcpetty.dev/ccct/); the v1 files are not carried over
- **Links:** the 15 explainers now point to `coastal-climate.mit.edu` instead of Google Sites, and area `k` (lower left) links to this project
- **New tabs:** every link opens in a new tab or window
- **Images:** same artwork, renamed from `fseicdace*.png` to `ccct*.png`; the blank area is now `k` instead of `p`
- **IDs:** each ID matches its source image, `a.png`–`p.png`
- **Tab order:** set only by the order of the rows in `data/ccct.csv`: `a b d e f c h j g i m l n o p k`
- **CSV:** new `file` column naming each area's source image
- **Copying images:** `src/copy.py` reads the CSV instead of keeping its own list of files
- **Python:** *completely* rewrote `copy.py` and `ccct.py` to facilitate build process with command-line options
- **Documentation:** added documentation as front matter to this [README](https://dcpetty.dev/ccct/).
- **WordPress:** a centered, responsive `<iframe>` snippet is included below

## Code

The generated `<div>` suitable for embedding in a [Google site](https://sites.google.com/) can be found in raw form [here](https://raw.githubusercontent.com/dcpetty/ccct/refs/heads/main/ccct.html) and is shown below:

```html
<!-- https://dcpetty.dev/ccct/ v0.7 -->
<div>
<map name="ccct-map">
  <area shape="rect" coords="135,010,510,060"
    href="https://coastal-climate.mit.edu/explainers/increasing-co2"
    alt="Increasing CO2 in the atmosphere" target="_blank" rel="noopener"
    onmouseover="show('a')" onmouseout="reset()" onfocus="show('a')" onblur="reset()" />
  <area shape="rect" coords="325,105,375,190"
    href="https://coastal-climate.mit.edu/explainers/warmer-air-greenhouse-effect"
    alt="Warmer air and the greenhouse effect" target="_blank" rel="noopener"
    onmouseover="show('b')" onmouseout="reset()" onfocus="show('b')" onblur="reset()" />
  <area shape="rect" coords="185,205,240,295"
    href="https://coastal-climate.mit.edu/explainers/warmer-ocean"
    alt="Warmer ocean water" target="_blank" rel="noopener"
    onmouseover="show('d')" onmouseout="reset()" onfocus="show('d')" onblur="reset()" />
  <area shape="rect" coords="325,235,375,320"
    href="https://coastal-climate.mit.edu/explainers/more-water-vapor"
    alt="More water vapor in the air" target="_blank" rel="noopener"
    onmouseover="show('e')" onmouseout="reset()" onfocus="show('e')" onblur="reset()" />
  <area shape="rect" coords="445,235,495,340"
    href="https://coastal-climate.mit.edu/explainers/melting-glaciers"
    alt="Melting glaciers and ice sheets" target="_blank" rel="noopener"
    onmouseover="show('f')" onmouseout="reset()" onfocus="show('f')" onblur="reset()" />
  <area shape="rect" coords="035,410,185,460"
    href="https://coastal-climate.mit.edu/explainers/ocean-acidification"
    alt="Ocean acidification" target="_blank" rel="noopener"
    onmouseover="show('c')" onmouseout="reset()" onfocus="show('c')" onblur="reset()" />
  <area shape="rect" coords="325,400,375,510"
    href="https://coastal-climate.mit.edu/explainers/more-clouds"
    alt="More clouds and turbulence" target="_blank" rel="noopener"
    onmouseover="show('h')" onmouseout="reset()" onfocus="show('h')" onblur="reset()" />
  <area shape="rect" coords="445,445,495,560"
    href="https://coastal-climate.mit.edu/explainers/water-density"
    alt="Changes in water density" target="_blank" rel="noopener"
    onmouseover="show('j')" onmouseout="reset()" onfocus="show('j')" onblur="reset()" />
  <area shape="rect" coords="530,370,580,475"
    href="https://coastal-climate.mit.edu/explainers/water-salinity"
    alt="Regional changes in water salinity" target="_blank" rel="noopener"
    onmouseover="show('g')" onmouseout="reset()" onfocus="show('g')" onblur="reset()" />
  <area shape="rect" coords="145,510,290,555"
    href="https://coastal-climate.mit.edu/explainers/sea-level"
    alt="Rising sea level" target="_blank" rel="noopener"
    onmouseover="show('i')" onmouseout="reset()" onfocus="show('i')" onblur="reset()" />
  <area shape="rect" coords="270,565,435,610"
    href="https://coastal-climate.mit.edu/explainers/extreme-weather"
    alt="Extreme and changing weather" target="_blank" rel="noopener"
    onmouseover="show('m')" onmouseout="reset()" onfocus="show('m')" onblur="reset()" />
  <area shape="rect" coords="080,625,240,675"
    href="https://coastal-climate.mit.edu/explainers/poor-water-quality"
    alt="Harmful algal blooms (HABs)" target="_blank" rel="noopener"
    onmouseover="show('l')" onmouseout="reset()" onfocus="show('l')" onblur="reset()" />
  <area shape="rect" coords="450,625,620,670"
    href="https://coastal-climate.mit.edu/explainers/ocean-circulation"
    alt="Changes to Atlantic Ocean circulation" target="_blank" rel="noopener"
    onmouseover="show('n')" onmouseout="reset()" onfocus="show('n')" onblur="reset()" />
  <area shape="rect" coords="050,750,315,795"
    href="https://coastal-climate.mit.edu/explainers/effects-on-marine-life"
    alt="Harm to marine life" target="_blank" rel="noopener"
    onmouseover="show('o')" onmouseout="reset()" onfocus="show('o')" onblur="reset()" />
  <area shape="rect" coords="365,785,630,830"
    href="https://coastal-climate.mit.edu/explainers/effects-on-human-life"
    alt="Harm to human and terrestrial life" target="_blank" rel="noopener"
    onmouseover="show('p')" onmouseout="reset()" onfocus="show('p')" onblur="reset()" />
  <area shape="rect" coords="010,800,210,840"
    href="https://dcpetty.dev/ccct/"
    alt="Source repository for code and images" target="_blank" rel="noopener"
    onmouseover="show('k')" onmouseout="reset()" onfocus="show('k')" onblur="reset()" />
</map>
<img id="ccct" usemap="#ccct-map" alt="Coastal Climate Change Toolkit"
  style="display: block; margin: auto; max-width: 100%; height: auto; background-color: lightcoral;"
  src="https://dcpetty.dev/ccct/images/v2/ccct.png" />
<script>
  const uri = `https://dcpetty.dev/ccct/images/v2/ccct`, ext = `.png`;
  const img = document.querySelector(`img#ccct`);
  // console.log(img);
  function show(id) { img.src = `${uri}-${id}${ext}`; }
  function reset() { img.src = `${uri}${ext}`; }

  // Preload the hover images.
  [...`abdefchjgimlnopk`].forEach(id => { new Image().src = `${uri}-${id}${ext}`; });

  // Scale the area coords to match the displayed size of the image.
  const areas = document.querySelectorAll(`map[name="ccct-map"] area`);
  const original = Array.from(areas, a => a.coords.split(`,`).map(Number));
  function rescale() {
    if (!img.clientWidth || !img.naturalWidth) return;  // not yet shown
    const scale = img.clientWidth / img.naturalWidth;
    areas.forEach((a, i) =>
      a.coords = original[i].map(n => Math.round(n * scale)).join(`,`));
  }
  new ResizeObserver(rescale).observe(img);
  img.addEventListener(`load`, rescale);
</script>
</div>
```

To embed in [WordPress](https://wordpress.com/), use a **Custom HTML** block:

```html
<iframe loading="lazy" src="https://dcpetty.dev/ccct/ccct.html" title="CCCT map" scrolling="no"
  style="display: block; margin: 0 auto; border: 0; width: 100%; max-width: 666px; height: auto; aspect-ratio: 650 / 842;">
</iframe>
```

<hr>

<div style="display: flex; flex-direction: row; justify-content: space-around; margin: 0 10%;">
<a href="https://dcpetty.github.io/ccct/">&#128279; permalink</a> 
<a href="https://github.com/dcpetty/ccct">&#128230; repository</a> 
<!-- 
PERMALINK: https://dcpetty.github.io/mit-app-inventor/REPO/
REPOSITORY: https://github.com/dcpetty/mit-app-inventor/tree/main/REPO
MIT APP INVENTOR: https://code.appinventor.mit.edu/?repo=https://raw.githubusercontent.com/dcpetty/mit-app-inventor/refs/heads/main/REPO/REPO.aia
-->
</div>
