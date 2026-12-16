---
title: Notes
---

## History

The tools of this chapter are young. Lake, the build system and package manager of Lean 4, is part of the Lean 4 distribution. The version manager `elan` is, by its own description, a fork of `rustup`, the tool that does the same work for Rust [@elan2026]. Rust has the same pair of files as Lean: one that pins the compiler, and a lock file that pins each package. Lean added a date to the attribute `deprecated` in 2024, and Mathlib now asks for the date on each deprecation and deletes old aliases after six months [@mathlibstyle2026]. The monthly releases of Lean and the tags of Mathlib with the same names make the pin of a project one line in each of two files [@leanreleases2026].

Ties between a text and Lean declarations came before math3-lean. The command `\lean` of `leanblueprint` names, for a node of a blueprint, the Lean declarations that prove it, and the tool colours the node when they are proved [@massot2021]. Chapter 10 used such blueprints. math3-lean turns the direction around: the label lives in Lean, the attribute checks it, and the text names only the label [@math3lean2026].

## Where it goes

Each volume of the series that gets a library is tied in the way of Section 11.5, so the counts of @fig:m3l-coverage grow with each release of math3-lean. This volume will get its library too. Mathlib itself runs the same kind of checks on each pull request, on a much larger scale [@mathlib2026].

## Other books

The README of math3-lean explains the layout, the build, the exercises and the checks in short form, and its CONTRIBUTING file gives the rules for a new chapter and a new volume [@math3lean2026]. The style guide of Mathlib gives the rules for names, deprecations and pull requests that math3-lean follows [@mathlibstyle2026].
