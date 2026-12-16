---
title: How math3-lean is built, linked to the book and checked
---

The volumes of this series state their definitions and theorems in Markdown, and a separate Lean project proves them. That project is math3-lean. Chapter 10 looked at large projects from the outside. This chapter looks at one from the inside. It shows the layout of the files, the tie of each Lean declaration to a label of the book, the programs that check the ties, and the pin to one version of Lean and Mathlib. @fig:m3l-opening shows the idea.

::: figure fig:m3l-opening {fig=f4-m3l-opening width=1.0}
Three ties between the handbook and math3-lean. On the left, labels of A1 Linear Algebra as they occur in the Markdown. On the right, the Lean declarations that carry the same labels. The program `bookexport` collects the ties in `book.json`, and the file `EDITION` of the handbook pins the commit of math3-lean that the book uses. All names come from that commit.
:::

Section 11.1 shows the layout of the libraries. Section 11.2 defines a tie and the attribute `book` that makes it. Section 11.3 gives the checks that run on each change. Section 11.4 explains the pin of the toolchain and what a new version of Mathlib breaks. Section 11.5 follows a statement and an exercise from the book to Lean and back.

## Goals

After this chapter you can:

- find the Lean declaration of a statement of the book, with its file, lines and status;
- read `lakefile.toml`, `volumes.json` and an entry of `book.json`;
- tie a declaration to a label, and say what `checkaxioms` and `checkimports` reject;
- explain a toolchain pin, and fix a file after Mathlib renames a lemma;
- write an exercise stub and its solution in the form of math3-lean.

## Prerequisites

You need Chapters 1 to 5 of this book: `sorry` and `#print axioms` (@def:ide-sorry), the standard axioms (@def:tac-standard-axioms), namespaces and the import graph of Mathlib (@def:mlib-import-graph). Chapter 10 helps, but the chapter does not use it. To run the exercises in Lean, you need a checkout of math3-lean and about 5 GB of disk for the Mathlib cache.
