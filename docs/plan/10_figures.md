# Figures

This file decides how Math 3.0 makes its figures: what a figure program is, the scene model, the Go library `figlib` for plane and space figures, the Python package `math3fig` for the figures that need Matplotlib or a 3D renderer, the backends (TikZ for the PDF, SVG for the EPUB and the website, PNG for covers), how math labels are set in the fonts of the book, the style guide, the cache, the checks, the tests, the languages, and an example figure for A1. It follows D11 of [00_README.md](00_README.md). How `mhb` runs the engines and stores the outputs is in the design of the toolchain in tamnd/math3-agent, sections 10 and 11; the `::: figure` block is in [content-format.md](../content-format.md), section 5. [17_execution.md](17_execution.md), E1, replaces the Go part of this file: the figures are Python programs.

## 1. A figure is a program

Each figure is a small program with a name, in `figs/<code>/` of math3-handbook:

- a **Go figure** is a function that builds a scene with `figlib`: one file `figs/A1/linear_map_grid.go` registers the name `a1-linear-map-grid`;
- a **Python figure** is a script that uses `math3fig`: `figs/A1/eigen_ellipse.py` is the figure `a1-eigen-ellipse`.

The name is the volume code in lower case, a hyphen, and the file name with `_` turned into `-`. So `mhb` knows every figure name from the file tree, without compiling Go or running Python, and F001 (a `fig=` that names no program) and F002 (a program that no text uses) are checks on names. A Go file must register exactly the name of its file; `mhb figs --check` reads the Go files with `go/parser` and finds each `figlib.Register` call with a constant name. Helpers shared by the figures of a volume live in files whose names start with `_` (`figs/A1/_grids.go`, `figs/A1/_plots.py`); they register nothing. Data files live in `figs/<code>/data/`.

The text uses a figure by its name, with a label and a caption (07):

```markdown
::: figure fig:linear-map-grid {fig=a1-linear-map-grid width=1.0}
The matrix $A$ sends the square grid to a grid of parallelograms. The unit square goes to the parallelogram spanned by $A\mathbf{e}_1$ and $A\mathbf{e}_2$, whose area is $\det A = 3$.
:::
```

**Go is the default.** Diagrams, constructions in the plane, vectors and grids, graphs and trees, commutative diagrams, number lines, Venn diagrams and line drawings in space are Go figures: one scene gives TikZ for the PDF, where TeX sets the labels in the fonts of the book, and SVG for the EPUB and the site, where `mhb` sets the same labels from the same fonts. **Python is used where it gives a better image** (D11): Matplotlib for plots of data and statistics (histograms, scatter plots, fitted curves, heat maps), a 3D renderer for shaded surfaces, and Manim only for optional animations on the website (section 16). A writer who is not sure starts in Go; a pull request that adds a Python figure says in one line why Go would give a worse image.

**The data comes from computation.** A figure computes what it shows: the image of a grid is computed from the matrix in the program, and a histogram from a sample drawn in the program with a fixed seed. A Go figure may import a package of `examples/<code>/`, so the figure and the listing in the text run the same code. A number in a caption that comes from a figure is printed by the program into its manifest (section 11) and checked against the caption.

## 2. Where the parts live

| Part | Repository | Path |
| --- | --- | --- |
| Figure programs, helpers, data | math3-handbook | `figs/<code>/` |
| Text in figures, per language | math3-handbook | `i18n/<lang>/figs.yaml` (English defaults are in the programs) |
| Go figure library | math3-agent | `figlib/`, `figlib/plane`, `figlib/space`, `figlib/graph`, `figlib/cd`, `figlib/la` |
| Scene renderers (TikZ, SVG, PNG) | math3-agent | `internal/figs/render` |
| Math layout for SVG labels | math3-agent | `internal/mathbox` |
| Python figure package | math3-agent | `python/src/math3fig/`, with `pyproject.toml` and `uv.lock` |
| Fonts | math3-agent | `fonts/`, embedded in `mhb` |

`figlib` imports only the Go standard library, so that the helper program `figrun` builds offline from the copy of `figlib` embedded in `mhb` (toolchain design, section 10.1). The renderers are inside `mhb`, not in `figlib`: a figure program produces a scene, and `mhb` turns scenes into files. So a change of a renderer is a change of `mhb` only, and one release of math3-agent fixes both.

## 3. The scene model

A Go figure builds a **scene**: a list of layers of items in print coordinates. `figrun` writes the scene as canonical JSON (sorted keys, numbers rounded to 0.01 pt), which is the input of the renderers and the key of the render cache.

```go
package figlib

type Pt float64                       // a length in points (1/72 inch)
type Vec struct{ X, Y Pt }            // print coordinates, y up, origin at the lower left of the frame

type Scene struct {
    Name   string
    W, H   Pt                         // the frame; nothing may be drawn outside it
    Layers [NumLayers][]Item          // drawn in order
    Alt    Text                       // the text alternative, required
    Notes  map[string]string          // numbers the program reports for captions (section 11)
}

const (
    Back   = iota                     // grids, axes, faint context
    Fill                              // regions and shaded faces
    Main                              // curves, vectors, edges
    Over                              // points, highlights
    Labels                            // text and math
    NumLayers
)

type Item interface{ Bounds() Rect }

type Path struct {
    Segs   []Seg                      // MoveTo, LineTo, CubicTo, Close
    Stroke *Stroke                    // nil: no stroke
    Fill   *Paint                     // nil: no fill
    Rule   FillRule                   // NonZero or EvenOdd
    Clip   *Path                      // optional clip region
}
type Seg struct{ Op SegOp; P [3]Vec }

type Stroke struct {
    Width Pt
    Paint Paint
    Dash  Dash                        // Solid, Dashed, Dotted: fixed patterns of the style guide
    Cap   Cap
    Join  Join
}

type Paint struct {
    Color Color                       // a palette color, never a free value
    Tint  uint8                       // 0 is the color, 100 is white
    Alpha uint8                       // 100 is opaque
}

type Mark struct{ At Vec; Shape Shape; Size Pt; Paint Paint; Hollow bool } // a point: dot, circle, square, cross

type Label struct {
    At     Vec                        // the anchor point
    Anchor Anchor                     // where the label sits: N, NE, E, ..., Center
    Gap    Pt                         // distance from the anchor point
    Math   string                     // TeX math in the command table of mathtex, as "A\mathbf{e}_1"
    Text   Text                       // or words, through the string table
    Size   Pt                         // 9 by default
    Paint  Paint
    Halo   bool                       // a white outline behind the label over busy backgrounds
}

type Text struct {
    ID      string                    // "a1-linear-map-grid.area": the key in figs.yaml
    English string                    // the English text, which is also the default
    Args    map[string]string         // ICU placeholders, as {n}
}

type Raster struct {                  // a shaded 3D surface drawn as an image under vector lines
    At   Rect
    PNG  string                       // the cache key of the image
}
```

An arrow is not an item of its own: `figlib` turns it into a `Path` for the shaft and a filled `Path` for the head, computed in Go with the head shape of the style guide. So TikZ and SVG draw the same head, and there is no difference between the arrow tips of TikZ and of a browser.

**Colors are types.** `Color` is an enumeration of the palette of section 10 (`Ink`, `Grey`, `Light`, `Accent`, `Series1` to `Series5`, `Highlight`, `White`). A figure cannot write a free hexadecimal value, so the palette check is done by the compiler, and `Accent` takes the color of the shelf of the volume at render time.

**Canvases map units to points.** A figure draws in its own units through a canvas: `plane.Canvas` with an affine map from a window of the plane (`[-1, 4] × [-1, 4]`) to a rectangle of the frame, the same scale on both axes unless the figure asks otherwise; `space.Canvas` with a camera (section 6). The canvas clips to its window and records the scale, so that the style sizes stay in points whatever the units.

## 4. Writing a Go figure

```go
// figs/A1/planes_meet.go
package a1

import "github.com/tamnd/math3-agent/figlib"

func init() {
    figlib.Register("a1-planes-meet", PlanesMeet,
        figlib.Width(figlib.Full), figlib.Height(2.4*figlib.Inch),
        figlib.Alt("alt", "Three planes in space that meet in one point."))
}

func PlanesMeet(f *figlib.Figure) { /* build the scene with the libraries below */ }
```

`figlib.Main()`, called by the generated `main.go` of `figrun`, answers `-list` with the registered names and their files, and `-scene NAME -lang TAG -strings FILE` with the scene JSON. A figure function gets a `*figlib.Figure` that knows its size, the language and the string table; it has no access to files except through `f.Data("eigs.csv")`, which reads `figs/<code>/data/eigs.csv` and adds it to the hash. A figure function must be deterministic: random numbers come from `f.Rand()`, seeded from the figure name; map iteration order must not reach the output (the determinism test of section 14 finds it).

## 5. The plane library

`figlib/plane` and its neighbours give the forms of the first year and beyond. Each function draws on a `plane.Canvas` with the styles of section 10 and returns the items, so a figure can change one style.

| Group | Functions | Notes |
| --- | --- | --- |
| Points and constructions | `Point`, `Segment`, `Line` (clipped to the window), `Ray`, `Circle`, `Arc`, `Angle` (with the mark of a right angle), `Polygon`, `Perp`, `Midpoint`, `Intersect` | Geometry in `float64`; intersections computed, never placed by hand |
| Vectors | `Vector(from, to)`, `Basis(e1, e2)`, `Sum(u, v)` (the parallelogram rule), `Project(u, onto)` with its right angle | Heads computed in Go |
| Axes and grids | `Axes` with ticks at nice numbers (1, 2 or 5 times a power of 10, the method of Heckbert in *Graphics Gems*, 1990), `Grid`, `IntGrid` (lattice points) | Tick labels in math |
| Linear maps | `la.M2`, `MapGrid(A, window, step)` (the image of the grid lines), `MapSquare(A)` (the image of the unit square), `EigenLines(A)` (real eigen-directions when they exist), `MapCircle(A)` (the image of the unit circle, an ellipse) | Computed from the matrix |
| Plots | `Plot(f, a, b)` with adaptive sampling, `Param(x, y, t0, t1)`, `Polar(r, t0, t1)`, `Implicit(F, window)` | Section 5.1 |
| Fields | `VectorField(F, step)` (arrows scaled to the largest), `Streamlines(F, seeds)` with fourth-order Runge-Kutta and a spacing rule, `SlopeField(f)` for differential equations | Streamlines stop at the window and at a minimum distance to other lines |
| Level sets | `Contours(F, window, levels)` by marching squares, with the saddle cells decided by the value at the cell center; `Shade(F, levels)` for regions between levels | Lines joined into paths, not left as segments |
| Regions | `Region(expr)` for sets built from shapes with union, intersection and difference; `Between(f, g, a, b)`; `Under(f, a, b)` for integrals | Section 5.2 |
| Number lines | `NumberLine(a, b)`, `Interval(a, b, open, closed)`, `Points` | Open ends as hollow circles |
| Venn | `Venn2`, `Venn3` with a region expression for the shaded part | Built on `Region` |
| Graphs and trees | `graph.Tree` (Reingold and Tilford, 1981, in the linear time form of Buchheim, Jünger and Leipert, 2002), `graph.Layered` (Sugiyama, Tagawa and Toda, 1981, for directed acyclic graphs and Hasse diagrams), `graph.Force` (Fruchterman and Reingold, 1991, with the figure seed), `graph.Circle`, `graph.Grid`, and explicit positions | Edge labels, loops, multiple edges, directed and weighted edges |
| Commutative diagrams | `cd.Diagram` on an integer grid like `tikz-cd`: objects, arrows with labels on either side, arrow kinds (map, mono with a hook, epi with two heads, iso, dashed for "there exists", equality), bent arrows, a mark for a pullback corner | Drawn as plain paths and labels, so SVG and TikZ agree |
| Matrices and tables as pictures | `MatrixGrid` (entries in cells, with pivots and row operations marked), `Bars`, `Dots` for small data | For row reduction and small examples; large data goes to Python |

### 5.1 Adaptive sampling

`Plot` starts with 64 equal steps and splits a step in two while the turn between its two halves is more than 2 degrees at print size or the distance from the midpoint to the chord is more than 0.1 pt, down to a step of 1/4096 of the interval. A step where the function is not finite, or jumps by more than the height of the window between close samples, breaks the path, so that a pole is not drawn as a vertical line. The result is clipped to the window, and runs of nearly collinear points are merged into one segment. So a plot of $\sin(1/x)$ or $\tan x$ is correct without hand tuning, and a figure does not hold thousands of points where a few are enough.

### 5.2 Regions without polygon algebra

A region expression (`plane.Union(a, b)`, `Inter`, `Minus`) is compiled into nested clips and an even-odd fill: an intersection is a fill clipped by each part; a difference clips with the frame plus the removed shape under the even-odd rule. TikZ (`\clip` in a scope) and SVG (`clipPath`) both support this directly, so `figlib` needs no polygon boolean library and curved boundaries stay exact.

## 6. The space library

`figlib/space` draws line figures and shaded figures of space as vector output.

- **Objects.** Points, segments, vectors, planes (as a parallelogram patch), polyhedra, parametric curves $t \mapsto \gamma(t)$, parametric surfaces $(u, v) \mapsto \sigma(u, v)$ as quad meshes with a chosen grid, surfaces of revolution, graphs of $z = f(x, y)$, and axes with ticks.
- **Camera.** Orthographic by default, given by azimuth and elevation, because parallel lines stay parallel and lengths along an axis compare; perspective on request, with the distance in the call. The camera fits the projected bounds into the frame.
- **Shading.** Flat shading of each face: an ambient term plus a Lambert term from one light above and behind the viewer, mapped onto tints of one palette color, so a surface is one hue in many steps. Back faces get a separate tint so the inside of an open surface reads.
- **Depth.** Faces are sorted by the depth of their centers (the painter's method). Meshes from `figlib` are fine grids, where this is enough; for surfaces that cut through each other the scene is first split by a BSP tree, which cuts faces along the planes of others, so that the sort is exact.
- **Hidden lines.** Grid lines on a surface, curves on it, and contour lines are drawn as vector paths, not as face edges. Their visibility is computed against a depth buffer of the faces, rasterized at 2048 pixels on the long side: each path is sampled every 0.5 pt and each sample is visible when it is nearer than the buffer at its pixel, with a small offset. Runs of visible samples become paths; runs of hidden samples are dropped or drawn dotted, by the style of the figure.
- **Silhouettes and contours.** The silhouette is the set of mesh edges between a face toward the camera and a face away from it, joined into paths. Level curves $f = c$ on a surface come from marching triangles on the mesh.
- **Size limit.** TikZ with many thousands of filled faces makes large PDFs and slow Tectonic runs. Above 4,000 faces `figlib` renders the shaded faces to a `Raster` item (PNG at 300 dots per inch of print size, rasterized in Go) and keeps the lines, points and labels as vectors on top. This is the same scheme as for Python 3D figures (section 8.3).

## 7. Backends

### 7.1 TikZ for the PDF

The TikZ renderer writes each scene as one `tikzpicture` of exact size, with colors defined once (`\definecolor{mhbaccent}{HTML}{1D4ED8}`), every path as `\path[draw=..., line width=0.8pt, fill=...] (12.30pt,4.50pt) -- ...;`, raster items as `\includegraphics`, and every label as a `node` whose text is the TeX of `mathtex.WriteTeX` with the macros of the notation registry expanded, or the translated words. The figures of one chapter in one language go into one standalone file, one figure per page, with the same font setup as the book (`fontspec` and `unicode-math` with the files of `fonts/`). Tectonic compiles it into one PDF per chapter, cached by the hash of its TikZ (toolchain design, section 11), and the book includes page $n$ with `\includegraphics[page=n]`. Math 3.0 needs neither `pdfseparate` nor `pdftocairo`, because SVG comes from the scene.

### 7.2 SVG for the EPUB and the website

The SVG renderer writes each scene as one SVG 1.1 file with a `viewBox` in points, `width` and `height` in points, `role="img"`, a `<title>` with the alt text in the language of the build, and paths with coordinates rounded to 0.01 pt. The y axis is flipped once in a top group. A raster item is an `<image>` with the PNG inlined as base64 when small, else as a file next to the SVG. Each SVG of the site and the EPUB is a file used with `<img>`, so it is cached by the browser and its size counts once.

**Labels.** The question is how the TeX math of a label is drawn in SVG, where there is no TeX. Decision: **`mhb` sets the math itself, with a small math layout engine in Go, and writes the glyphs as outline paths from the OpenType math font of the book.**

- `internal/mathbox` lays out a `mathtex` tree in the manner of TeX's math rules (Appendix G of *The TeXbook*), with the constants and the glyph variants of the OpenType MATH table of Libertinus Math (the table that XeTeX and LuaTeX also use): the shifts of subscripts and superscripts, the gaps and rules of fractions, radicals with their extenders, accents placed by the top accent attachment, and large delimiters from the size variants and the assembly parts. The text style and script styles follow TeX's four styles. The command table is the same as for the PDF, so a label that TeX accepts is a label that `mathbox` accepts.
- Glyph outlines come from the font files with `golang.org/x/image/font/sfnt`. Each glyph used in a figure is one `<path>` in `<defs>`, and each use is `<use>` with a translation and a scale, so a label costs little.
- Words in labels are set with the text font of the language, with the kerning that `sfnt` reads. Vietnamese letters are precomposed characters in NFC (S008), and Chinese and Japanese labels need no shaping, so a simple left to right setting is enough for the languages of [languages.md](../languages.md). A language that needs shaping (Arabic, Devanagari) will need a shaping engine; none is planned.
- **Fallback.** For a label that `mathbox` cannot set (a construct outside its subset, or a glyph missing from all fonts), the renderer writes an SVG `<text>` with Unicode math letters (𝑥, 𝐯, ℝ) and a font list, and reports F008. A release has no F008.
- **Agreement with the PDF.** The test of section 14 sets each label of the test figures with `mathbox` and with Tectonic, and compares the widths and heights; a difference of more than 5 percent fails. The positions of labels in a scene come from the `mathbox` boxes, so the two outputs place a label the same way.

The reason for this choice over the other options: drawing SVG from the TikZ PDF (with `pdftocairo`) needs poppler on every server and gives SVG files with font subsets and no structure; MathML inside SVG through `foreignObject` is not rendered by many EPUB reading systems; a label as plain `<text>` with a web font does not look like the PDF and depends on the fonts of the reader. Outline glyphs look the same everywhere and need nothing at reading time.

### 7.3 PNG for covers and previews

The PNG renderer rasterizes a scene with `golang.org/x/image/vector` (paths, fills with tints and alpha) and `image/draw`, with the labels as glyph outlines from `mathbox`. It serves the covers (section 9), the raster layer of large 3D figures (section 6), and preview images of the site (`og:image` for a volume page). It draws at a given resolution with antialiasing; output is deterministic because the rasterizer is pure Go.

## 8. Python figures

### 8.1 The package math3fig

`math3fig` lives in `python/src/math3fig/` of math3-agent and is installed by `uv` from the lock (toolchain design, section 10.2). It gives:

```python
from math3fig import figure, t, plots, surfaces

@figure(size=("full", 2.4), alt=t("alt", "The unit circle and its image under A, an ellipse with axes along the eigenvectors."))
def draw(fig):
    ax = plots.axes(fig, equal=True, xlim=(-3, 3), ylim=(-3, 3))
    ...
    ax.annotate_math(r"A\mathbf{v}_1", xy=(2.1, 2.1), anchor="NE")
    ax.text_label(t("image", "image of the circle"), xy=(0.5, -2.4))
    fig.note("lambda1", f"{lam1:.0f}")     # a number for the caption check
```

The figure name comes from the file name, as in Go. `math3fig.main()` takes `--out DIR --lang TAG --strings FILE --macros FILE` from `mhb`. `t(id, english)` looks up `id` (prefixed with the figure name) in `i18n/<lang>/figs.yaml`. `--macros` is a JSON file of the macros of the notation registry, which `math3fig` expands before Matplotlib sees a label, because Matplotlib does not know `\R` or `\rank`.

### 8.2 Plots with Matplotlib

`math3fig.plots` sets the rc parameters of the book once: the palette and series colors of section 10, the line widths, 9 pt labels and 8 pt ticks, no top and right spines, no frame around legends. The output is PDF and SVG at the size of the figure.

**Fonts.** The aim is the fonts of the book in every figure. Matplotlib has three routes:

1. **mathtext with a custom font set** (the default): Matplotlib sets math itself, with `mathtext.fontset: custom` and the roman, italic and bold of Libertinus Serif. PDF output uses `pdf.fonttype: 42` (TrueType outlines embedded, text selectable); SVG uses `svg.fonttype: path` (glyph outlines, no font needed). The math is close to TeX but not the same: mathtext supports a subset of TeX math and its spacing differs slightly.
2. **The pgf backend**: Matplotlib writes PGF code, so the PDF labels would be set by TeX itself. But to measure text, Matplotlib talks to a running `xelatex` or `lualatex` process, and Tectonic offers no such interactive engine, so this route needs a TeX distribution on every figure host. It is tested once in v0.2.0; it becomes the default only if it works with Tectonic or with a pinned small TeX installation on the servers.
3. **`text.usetex`** needs `latex` and `dvipng` or `dvips`: the same objection.

So the default is mathtext, and `math3fig` restricts labels to commands that both mathtext and `mathtex` accept: `mhb` parses each label that the manifest lists with `mathtex` (F005), so a label outside the command table of the book is a fault even if Matplotlib could draw it.

**Determinism.** `math3fig` sets `svg.hashsalt` to the figure name, removes dates from PDF and SVG metadata (`metadata={"Date": None, "CreationDate": None}`), and sets `SOURCE_DATE_EPOCH`. The test of section 14 runs each Python test figure twice and compares bytes.

### 8.3 Shaded surfaces

`math3fig.surfaces` draws shaded surfaces with PyVista (on VTK), off screen, with the light and the tints of section 6, as a PNG at 300 dots per inch of print size, without any text. It also projects the anchor points of the labels and the lines that must stay sharp (axes, curves on the surface, silhouettes) with the same camera, and writes them into the manifest. `mhb` then makes the figure as a scene: the PNG as a `Raster` item, the lines and labels as vector items on top. So the labels of a 3D figure are set like all other labels, by TeX in the PDF and by `mathbox` in SVG. Off-screen rendering on servers without a display depends on the VTK wheel; v0.2.0 tests it on server3. If it fails there, Matplotlib 3D (`mplot3d`) is the fallback for simple surfaces, and `figlib/space` stays the default for line figures in space.

### 8.4 The manifest

Each Python figure writes, next to its PDF and SVG, `manifest.json`: the name, the size, the alt text id, the text and math of each label with its box in points, the notes for captions, and the versions of Python, Matplotlib and PyVista. `mhb` reads it for F005 to F008 and for the caption check of section 11, so Python figures get the same checks as Go figures.

### 8.5 The environment

`pyproject.toml` pins the Python version of `EDITION` (`python: "3.13"`) and the dependencies; `uv.lock` pins every package with its hashes; the lock check (toolchain design, section 10.3) refuses any package without wheels for that Python on Linux x86_64, Linux aarch64 and macOS arm64. Manim is in an optional dependency group `anim`, installed only where animations are rendered; the lock check covers it too, because its system libraries can block an upgrade of Python. A change of the Python version or of a dependency is a pull request in math3-agent with the lock check and the redrawn test figures.

## 9. Covers

`internal/cover` builds the cover of each volume and language as a scene: the background, the series title "Math 3.0", the volume code and title, the author, the version, and a grid of squares, one per chapter, in tints of the shelf accent. The same scene gives `cover.png` (1600 by 2400 pixels) for the EPUB and the site, and TikZ for the cover page of the PDF. The cover text comes from `strings.yaml` and `volume.yaml` in the language of the build, set with the sans face of that language; there is no text in a template.

## 10. Style guide

**Sizes.** The page is 7 by 10 inches with a text block of about 5.2 inches (toolchain design, section 6). Figure widths are `Full` (the text block), `Wide` (0.8 of it), `Half` (for two figures side by side) and `Margin` (1.5 inches, for small figures in the margin of the PDF; full width in the EPUB). The height is at most 3.6 inches, so a figure and its caption leave room for text on the page. The `width` attribute of the `::: figure` block (07) scales the printed size and must be one of these widths.

**Line widths.**

| Element | Width | Style |
| --- | --- | --- |
| Main curve, main object | 1.2 pt | accent |
| Vector | 0.8 pt | ink or accent, head 4 pt long |
| Secondary curve, image under a map | 0.8 pt | a series color |
| Axis | 0.5 pt | ink, ticks 2.5 pt |
| Construction line | 0.4 pt | grey |
| Grid | 0.4 pt | light |
| Hidden line in space | 0.5 pt | grey, dotted |
| Control and helper lines | 0.5 pt | grey, dashed |

**Labels.** Math labels at 9 pt in the math font of the book, words at 9 pt in the text font, tick labels at 8 pt, nothing below 7 pt at print size. Labels sit next to what they name, not in a legend: a legend is used only when direct labels would overlap. Symbols in labels are those of the text ([writing.md](../writing.md), section 7, and F005): a vector is $\mathbf{v}$ in the S volumes, A1, N1 and N2, where the text writes it so ([writing.md](../writing.md), section 7).

**Palette.** One palette for all volumes, checked for contrast and for color blind readers:

| Name | Hex | Use |
| --- | --- | --- |
| Ink | `#1F2328` | text, axes, points |
| Grey | `#6B7280` | constructions, secondary text |
| Light | `#C9CED6` | grids, faint context |
| Series 1 to 5 | `#1D4ED8`, `#B45309`, `#0D9488`, `#7C3AED`, `#BE123C` | several curves or data series, in this order |
| Accent | by shelf, below | the main object of a figure |

The accent of each shelf, each with a contrast of at least 5:1 on white (WCAG formula):

| Shelf | F | A | N | G | T | D | P | C | X |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Accent | `#4338CA` | `#1D4ED8` | `#0F766E` | `#15803D` | `#B45309` | `#BE123C` | `#7C3AED` | `#0E7490` | `#374151` |

The accent of A equals Series 1, and some other accents equal series colors. So **a figure uses either the accent (with ink, grey and light) or the series colors, not both**; `figlib` enforces this when it builds a scene. Fills are tints of a color (20 to 85 percent white), never a new color.

**Color is never the only carrier of meaning** ([writing.md](../writing.md), section 8). Two series in one figure differ also by dash pattern, marker or direct label. A test of the palette (section 14) simulates protanopia, deuteranopia and tritanopia (the model of Machado, Oliveira and Fernandes, 2009) and checks that neighbouring series colors stay apart, and that each series pair differs in lightness enough to read in grey.

**One idea per figure.** A figure shows one idea, the one its caption says. A second idea is a second figure or a second panel with its own small heading. No decoration: no 3D for data that is 2D, no shadows, no gradients except the shading of surfaces.

## 11. Checks

The checks of [quality.md](../quality.md), section 1, and three added by this file:

| Code | Check | Level |
| --- | --- | --- |
| F001 | Each `fig=` names a figure program (from the file names) | fault |
| F002 | Each figure program is used in the text | warning |
| F003 | The cache has the outputs for the current hash of each figure, in each language built | fault in a release |
| F004 | Figures for each 1000 words of the chapter against the target of the volume plan | warning |
| F005 | Math in figure labels parses with the command table and uses only symbols of the notation registry | warning |
| F006 | Each label lies inside the frame | warning |
| F007 | No two labels overlap; no label covers more than 20 percent of its box with a main curve or vector | warning |
| F008 | The figure has alt text in the language; no label needed the SVG fallback | fault |

F005 to F008 run on the scene of a Go figure and on the manifest of a Python figure, with the label boxes from `mathbox` (Go) or from Matplotlib (Python). F007 measures the overlap of a label with paths by sampling the paths inside the label box, so that a label on a light grid passes and a label on a curve does not. F006 and F007 run for each language, because a translated word can be longer than the English one.

**Caption numbers.** A figure can report numbers with `f.Note("det", "3")` (Go) or `fig.note(...)` (Python). A caption may refer to them as `{{det}}` in a comment line of the figure block, and the check compares the number in the caption with the note, so that a caption and its figure agree after the program changes.

**The count of figures.** F004 counts the figures of a chapter, opening figure included, against its words. The default target is one figure for each 1000 words; the plan of a volume may set another target (a volume of logic has fewer pictures than a volume of geometry). With chapters of 20 to 40 pages, a chapter has about 12 to 25 figures, and the first year about 1,400.

## 12. Cache

09, section 11, defines the cache kinds. For figures:

1. **Scenes** (`scene`): the key is the Go files of the volume package, its data folder, the version of `figlib`, the language and the strings of that language used by the figure. Scenes are cheap to make: `figrun` makes all scenes of a volume in seconds.
2. **Python outputs** (`figpy`): the key is the script, the shared helpers of the volume, the data folder, the language and its strings, the version of math3-agent and the hash of `uv.lock`.
3. **Renders** (`render`): the key is the canonical JSON of the scene and the hashes of the font files. A change of a helper that leaves a scene the same draws nothing.
4. **Chapter PDFs** (`figpdf`): the key is the TikZ of all figures of the chapter in order, the fonts and the Tectonic version.

A figure whose text has no words (only math labels) has one scene for all languages; the language is in the key only when the figure uses strings. Only `mhb figs --write` and `mhb release` write the shared cache, so a build never trusts a cache it did not create.

## 13. Languages

Figures are shared by all languages: the program, the data and the math labels are the same ([languages.md](../languages.md), section 5). Only words change:

- A Go figure writes words as `figlib.T("image", "image of the circle")`, a Python figure as `t("image", "image of the circle")`. The id is prefixed with the figure name. The English text in the program is the source and the default.
- `i18n/<lang>/figs.yaml` holds the translations by id. A missing id in a language that is being released is I003; in a draft build the English text is shown and the figure is marked.
- `mhb i18n status` lists, for each figure with words, the ids whose English text changed since the translation (the hash of the English text is stored with each entry of `figs.yaml`, as `source_hash` for files).
- Words in figures are few by rule ([languages.md](../languages.md), section 9): a label that can be a symbol is a symbol.
- The fonts of labels with words follow `i18n/languages.yaml`: Vietnamese words in the text face of `vi`, Chinese and Japanese words in the CJK face of the language (Noto Serif CJK SC or JP, [languages.md](../languages.md), section 2). Math labels use the math font in every language. TikZ gets the same fonts through `fontspec` and `xeCJK`; SVG gets them as outlines.
- A figure with words is rendered once per language; the chapter PDF of figures exists once per language that has such figures.

## 14. Tests

1. **Golden SVG.** Each function of the libraries of sections 5 and 6 has a test figure in `figlib/testdata/`; the test renders its scene to SVG and TikZ and compares with `*.golden.svg` and `*.golden.tex`. `go test ./... -update` rewrites them; a pull request that changes a golden file includes a PNG of the old and new versions (from the PNG renderer) in its description, so a reviewer sees the change.
2. **Geometry tests.** Unit tests for the algorithms: tree layout (no overlap, parents centered over children), layered layout (no edge crossing for a known planar case), marching squares (closed contours of a circle function), streamlines (stay on the flow of a rotation), hidden lines (a known cube), adaptive sampling (the number of points for $\sin$ and for $\tan$ near a pole).
3. **mathbox against TeX.** With the build tag `tectonic`: each label of the test figures is set by Tectonic and by `mathbox`, and the box sizes must agree within 5 percent.
4. **Determinism.** Each test figure is drawn twice and with `--jobs 1` and `--jobs 16`; the bytes must agree. The same holds for the Python test figures, with the build tag `python`.
5. **Palette.** The color-blindness and grey tests of section 10, and the rule that the accent and the series do not mix.
6. **Checks.** The test volume Z0 (toolchain design, section 15) has figures with one fault each (a label outside the frame, two overlapping labels, missing alt text, a label with an unknown command, an unused program), and the test compares the diagnostics with a golden list.

## 15. The website

The site uses the same SVG files as the EPUB: each figure is a file under the volume (`/A1/fig/a1-linear-map-grid.svg`), used with `<img>` with `width` and `height` set, `loading="lazy"`, and the alt text. The SVG has a white background rectangle, so it reads on a dark page as a card. A Python figure appears on the site through its SVG; a shaded 3D figure through its SVG with the embedded raster and vector labels. For a translated page the SVG of that language is used when the figure has words.

## 16. Animations, later

Animations are not part of v1.0.0. When they come, they are for the website only and never carry content that the static figure and the text lack: the PDF and the EPUB stay complete. Two routes are kept open:

- **Scene sequences** from `figlib`: a figure function with a parameter $t$ gives a scene for each frame; the site plays the frames as SVG with a small script, with the static figure as the first frame and a control to pause. This fits a linear map that moves from the identity to $A$, or a vector field with a moving point.
- **Manim** (the optional group `anim` of `math3fig`) for longer pieces, rendered on a server to WebM and MP4 with a poster image, and played with `<video>` with controls, no autoplay.

A decision on animations comes after the release of A1, from what readers of the site ask for.

## 17. Example: a linear map acting on the grid of the plane

The first figure of the chapter on linear maps of A1. The idea: a matrix sends the grid lines of the plane to grid lines, and the unit square to the parallelogram spanned by the columns, with area $\det A$. Two panels: the plane before, the plane after, and an arrow between them with the label $A$.

```go
// figs/A1/linear_map_grid.go
package a1

import (
    "github.com/tamnd/math3-agent/figlib"
    "github.com/tamnd/math3-agent/figlib/la"
    "github.com/tamnd/math3-agent/figlib/plane"
)

func init() {
    figlib.Register("a1-linear-map-grid", LinearMapGrid,
        figlib.Width(figlib.Full), figlib.Height(2.2*figlib.Inch),
        figlib.Alt("alt", "Left: the square grid of the plane, the vectors e1 and e2, and the unit square. "+
            "Right: the image of the grid under A, a grid of parallelograms, with A e1, A e2 and the image of the unit square."))
}

func LinearMapGrid(f *figlib.Figure) {
    A := la.M2(2, 1,
               1, 2)                       // columns (2, 1) and (1, 2); det A = 3
    win := plane.Window(-1.5, 3.5, -1.5, 3.5)

    left, right := f.Panels2(win, figlib.Gap(0.6*figlib.Inch)) // same scale in both panels

    for _, c := range []*plane.Canvas{left, right} {
        c.Axes(plane.NoTicks)                // the coordinate axes, ink, 0.5 pt
    }

    // Before: the square grid, the unit square, e1 and e2.
    left.Grid(1, plane.Style{Layer: figlib.Back, Color: figlib.Light})
    left.Polygon(la.UnitSquare(), plane.Style{Fill: figlib.Tint(figlib.Accent, 80)})
    e1 := left.Vector(la.V(0, 0), la.V(1, 0), plane.Style{Color: figlib.Ink})
    e2 := left.Vector(la.V(0, 0), la.V(0, 1), plane.Style{Color: figlib.Ink})
    left.LabelMath(e1.Tip(), figlib.S, `\mathbf{e}_1`)
    left.LabelMath(e2.Tip(), figlib.W, `\mathbf{e}_2`)

    // After: the same grid lines mapped by A, faint original grid behind them.
    right.Grid(1, plane.Style{Layer: figlib.Back, Color: figlib.Light})
    right.MapGrid(A, 1, plane.Style{Color: figlib.Accent, Width: 0.6})
    sq := right.Polygon(A.Apply(la.UnitSquare()), plane.Style{Fill: figlib.Tint(figlib.Accent, 70)})
    a1 := right.Vector(la.V(0, 0), A.Col(0), plane.Style{Color: figlib.Ink})
    a2 := right.Vector(la.V(0, 0), A.Col(1), plane.Style{Color: figlib.Ink})
    right.LabelMath(a1.Tip(), figlib.E, `A\mathbf{e}_1`)
    right.LabelMath(a2.Tip(), figlib.N, `A\mathbf{e}_2`)
    right.LabelText(sq.Center(), figlib.Center,
        figlib.T("area", "area {d}", "d", f.Num(A.Det())))   // "area 3"; words through figs.yaml

    f.ArrowBetween(left, right, `A`)        // a short arrow in the gap, labelled with the math A
    f.Note("det", f.Num(A.Det()))           // the caption says det A = 3; the check compares
}
```

What the renderers make of it: a TikZ picture with about 60 paths, where TeX sets $\mathbf{e}_1$, $A\mathbf{e}_1$ and $A$ in Libertinus Math; an SVG with the same paths and the same labels as outline glyphs; in Vietnamese only the word label changes ("diện tích 3" from `i18n/vi/figs.yaml`), and the scene of the other parts is the same. The checks see: the name matches the file; the math labels use `\mathbf` as the notation of A1 does; no label leaves the frame; the label $A\mathbf{e}_1$ at the tip of $(2, 1)$ sits east of it, clear of the grid lines of the image, which F007 confirms; the alt text exists; the note `det` equals the number in the caption.

## 18. Order of the work

The figure system is built in the milestones of 15_first_milestones.md.

1. **v0.2.0.** The scene model; `plane` with points, lines, vectors, axes, grids, polygons, labels and linear maps; the TikZ and SVG renderers; `mathbox` with scripts, fractions, fonts and accents; `figrun`; the cache; F001 to F008; the example of section 17. `math3fig` with Matplotlib plots, the manifest, the lock check; the test of the pgf route; the test of off-screen PyVista on server3.
2. **v0.3.0.** Plots with adaptive sampling, level sets, vector fields, regions, number lines; graphs and trees; commutative diagrams; the PNG renderer and the covers; the figures of the sample chapter of A1.
3. **v0.4.0 and after.** The space library with shading and hidden lines, as N2 and A2 need it; the PyVista route for shaded surfaces; translated figure text with the first language; animations after A1 is on the site, if readers ask for them.
