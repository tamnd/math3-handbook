---
title: The layout of math3-lean
---

The repository `tamnd/math3-lean` is one Lake package with the name `Math3` [@math3lean2026]. This chapter uses the commit that this edition of the book pins: tag v0.2.8, with Lean and Mathlib v4.36.0. At that commit the package has 1398 declarations tied to the book.

## Libraries

A Lake package splits its files into libraries. The file `lakefile.toml` lists them. Here is its start, with the library of A1 and the library of the exercises.

```toml
name = "Math3"
version = "0.2.0"
defaultTargets = ["Math3Core", "F1", "A1", "A2", "N1", "N2", "D1", "P1", "S1", "S11", "S23"]

[leanOptions]
autoImplicit = false
relaxedAutoImplicit = false

[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "v4.36.0"

[[lean_lib]]
name = "A1"
roots = ["Math3.A1"]
globs = ["Math3.A1.*"]

[[lean_lib]]
name = "Exercises"
roots = ["Math3.Exercises"]
globs = ["Math3.Exercises.*"]
```

The layout follows a few rules.

- Each volume with Lean is one library, with the code of the volume as its name. Its files are in `Math3/<code>/`, one file for each chapter, as `Math3/A1/Ch06LinearMaps.lean`. Its declarations are in the namespace `Math3.<code>`, as `Math3.A1.Orthogonal`.
- The library `Math3Core` holds what two or more volumes need, and nothing of the mathematics of one volume. At the pin it holds the attribute `book` of Section 11.2. Core imports only Lean and Mathlib.
- The library `Exercises` holds the exercises of the book in Lean, each with a stub that holds `sorry`. The library `Solutions` holds a proof for each of them. No other library imports these two.
- The library `Math3Test` holds the tests, and three programs (`bookexport`, `checkaxioms` and `checkimports`) do the checks of Section 11.3.

The option `autoImplicit = false` makes Lean reject a variable that the file does not declare. The Lean listings of this book run with the same option.

## The graph of volumes

A volume may import only the volumes that it needs. The file `volumes.json` says which these are. Each volume names its prerequisites in the field `requires`, as in the roadmap of the series.

```json
{ "code": "A2", "title": "Advanced Linear Algebra", "level": "undergraduate", "year": 1, "requires": ["A1", "N1"] },
{ "code": "P1", "title": "Probability", "level": "undergraduate", "year": 1, "requires": ["N1", "D1"] },
```

A file of P1 may import modules of N1 and D1, and of F1, which N1 and D1 require. It may not import modules of A1. @fig:m3l-libraries draws the graph at the pin. It is the import graph of Section 5.3, at the level of volumes in place of files.

::: figure fig:m3l-libraries {fig=f4-m3l-libraries width=1.0}
The libraries of math3-lean at the pin. An arrow goes from a volume to each volume that it requires in `volumes.json`. Each volume imports Core, and Core imports only Lean and Mathlib. Exercises imports the volumes, and Solutions imports Exercises. The dashed box is this volume: its entry in `volumes.json` will require F1 and A1, but at the pin it has no library yet.
:::

This volume, F4, has no library at the pin. Its definitions are about Lean itself, and they carry reasons in place of ties (Section 11.5).

::: check chk:m3l-layout
1. In which file and in which namespace do you expect the Lean form of a theorem of Chapter 3 of N1?
2. May a file of N2 import a module of F1? Use @fig:m3l-libraries.
3. Why does no main library import `Exercises`?
:::
