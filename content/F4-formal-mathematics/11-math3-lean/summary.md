---
title: Summary
---

- math3-lean is one Lake package with a library for each volume, a library `Math3Core`, and the libraries `Exercises` and `Solutions`. The file `volumes.json` gives the graph of volumes, and a file may import only the volumes that its volume requires, directly or through others.
- A book tie (@def:m3l-tie) joins a label of the handbook to a declaration in the namespace `Math3` with the attribute `@[book "label"]`. The attribute checks the form `kind:slug`. The text names only the label, so a rename in Lean changes nothing in the text.
- `bookexport` writes each tie to `book.json`, with the name, file, lines, statement, axioms, kind and status. The status is `sorry`, `axiom`, `proved`, `stated` or `defined`.
- `checkaxioms` accepts a declaration of a main library exactly when `#print axioms` lists only the three standard axioms (@prop:m3l-axioms-check, what checkaxioms accepts). Only unlabelled stubs of `Exercises` may use `sorry`. `checkimports` checks the imports against `volumes.json`, and a golden test checks `bookexport`.
- `scripts/ci.sh` runs all checks in order on each pull request. The main libraries build with `--wfail`, so a warning, also a deprecation, stops the build.
- A toolchain pin (@def:m3l-toolchain-pin) fixes Lean and each package. In math3-lean it is `lean-toolchain`, the tag in `lakefile.toml` and `lake-manifest.json`. `EDITION` pins the commit of math3-lean for the handbook.
- Lean and Mathlib release each month. A bump is its own pull request, and most breaks come from renamed lemmas: a deprecated alias first, an unknown name after six months. The fix is the new name.
- An exercise with `lean=true` is a statement of type `Prop` in `Exercises` with a stub, and a proof in `Solutions`, all joined by one label.
