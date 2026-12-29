# ccct

Files for generating [HTML](./ccct.html) to go with [*Coastal Climate Change Toolkit*](https://sites.google.com/view/coastal-climate-science) (CCSAE) [explainers](https://sites.google.com/view/coastal-climate-science/explainers).

## Version 0.7

The process of developing this `<div>` is as follows:

- Start with the [CCSAE](https://dcpetty.dev/ccsae/) repository.

## Code

The generated `<div>` suitable for embedding in a [Google site](https://sites.google.com/) can be found in raw form [here](https://raw.githubusercontent.com/dcpetty/ccct/refs/heads/main/ccct.html) [ADD NOTE ABOUT <IFRAME IN WP] and is shown below:

```html
<!-- https://dcpetty.dev/ccct/ v0.7 -->
<div>
<map name="ccct-map">
  <area shape="rect" coords="135,010,510,060"
    href="https://coastal-climate.mit.edu/explainers/increasing-co2"
    alt="Increasing CO2 in the atmosphere"
    onmouseover="light('a')" onmouseout="dark()" onfocus="light('a')" onblur="dark()" />
  <area shape="rect" coords="325,105,375,190"
    href="https://coastal-climate.mit.edu/explainers/warmer-air-greenhouse-effect"
    alt="Warmer air and the greenhouse effect"
    onmouseover="light('b')" onmouseout="dark()" onfocus="light('b')" onblur="dark()" />
  <area shape="rect" coords="035,410,185,460"
    href="https://coastal-climate.mit.edu/explainers/ocean-acidification"
    alt="Ocean acidification"
    onmouseover="light('c')" onmouseout="dark()" onfocus="light('c')" onblur="dark()" />
  <area shape="rect" coords="185,205,240,295"
    href="https://coastal-climate.mit.edu/explainers/warmer-ocean"
    alt="Warmer ocean water"
    onmouseover="light('d')" onmouseout="dark()" onfocus="light('d')" onblur="dark()" />
  <area shape="rect" coords="325,235,375,320"
    href="https://coastal-climate.mit.edu/explainers/more-water-vapor"
    alt="More water vapor in the air"
    onmouseover="light('e')" onmouseout="dark()" onfocus="light('e')" onblur="dark()" />
  <area shape="rect" coords="445,235,495,340"
    href="https://coastal-climate.mit.edu/explainers/melting-glaciers"
    alt="Melting glaciers and ice sheets"
    onmouseover="light('f')" onmouseout="dark()" onfocus="light('f')" onblur="dark()" />
  <area shape="rect" coords="530,370,580,475"
    href="https://coastal-climate.mit.edu/explainers/water-salinity"
    alt="Regional changes in water salinity"
    onmouseover="light('g')" onmouseout="dark()" onfocus="light('g')" onblur="dark()" />
  <area shape="rect" coords="325,400,375,510"
    href="https://coastal-climate.mit.edu/explainers/more-clouds"
    alt="More clouds and turbulence"
    onmouseover="light('h')" onmouseout="dark()" onfocus="light('h')" onblur="dark()" />
  <area shape="rect" coords="145,510,290,555"
    href="https://coastal-climate.mit.edu/explainers/sea-level"
    alt="Rising sea level"
    onmouseover="light('i')" onmouseout="dark()" onfocus="light('i')" onblur="dark()" />
  <area shape="rect" coords="445,445,495,560"
    href="https://coastal-climate.mit.edu/explainers/water-density"
    alt="Changes in water density"
    onmouseover="light('j')" onmouseout="dark()" onfocus="light('j')" onblur="dark()" />
  <area shape="rect" coords="080,625,240,675"
    href="https://coastal-climate.mit.edu/explainers/poor-water-quality"
    alt="Harmful algal blooms (HABs)"
    onmouseover="light('k')" onmouseout="dark()" onfocus="light('k')" onblur="dark()" />
  <area shape="rect" coords="270,565,435,610"
    href="https://coastal-climate.mit.edu/explainers/extreme-weather"
    alt="Extreme and changing weather"
    onmouseover="light('l')" onmouseout="dark()" onfocus="light('l')" onblur="dark()" />
  <area shape="rect" coords="450,625,620,670"
    href="https://coastal-climate.mit.edu/explainers/ocean-circulation"
    alt="Changes to Atlantic Ocean circulation"
    onmouseover="light('m')" onmouseout="dark()" onfocus="light('m')" onblur="dark()" />
  <area shape="rect" coords="050,750,315,795"
    href="https://coastal-climate.mit.edu/explainers/effects-on-marine-life"
    alt="Harm to marine life"
    onmouseover="light('n')" onmouseout="dark()" onfocus="light('n')" onblur="dark()" />
  <area shape="rect" coords="365,785,630,830"
    href="https://coastal-climate.mit.edu/explainers/effects-on-human-life"
    alt="Harm to human and terrestrial life"
    onmouseover="light('o')" onmouseout="dark()" onfocus="light('o')" onblur="dark()" />
  <area shape="rect" coords="010,800,210,840"
    href="https://dcpetty.dev/ccct/"
    alt="Source repository for code and images"
    onmouseover="light('p')" onmouseout="dark()" onfocus="light('p')" onblur="dark()" />
</map>
<img id="ccct" usemap="#ccct-map" alt="Coastal Climate Change Toolkit"
  style="display: block; margin: auto; max-width: 100%; height: auto; background-color: lightcoral;"
  src="https://dcpetty.dev/ccct/images/v2/ccct.png" />
<script>
  const uri = `https://dcpetty.dev/ccct/images/v2/ccct`, ext = `.png`;
  const img = document.querySelector(`img#ccct`);
  // console.log(img);
  function light(id) { img.src = `${uri}-${id}${ext}`; }
  function dark() { img.src = `${uri}${ext}`; }

  // Preload the hover images.
  [...`abcdefghijklmnop`].forEach(id => { new Image().src = `${uri}-${id}${ext}`; });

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

<hr>

[&#128279; permalink](https://dcpetty.github.io/ccct/) and [&#128297; repository](https://github.com/dcpetty/ccct/) for this page.
