---
title: The layout and the naming conventions of Mathlib
---

The proofs of Chapters 1 to 4 used lemmas such as `Nat.succ_le_iff`, `mul_comm` and `Finset.sum_range_succ`, and they began with `import Mathlib`. This chapter is about the library behind these names. Mathlib holds more than 270 000 theorems in 8712 files, and no person knows all of it. But it has an order: a few top folders, an import graph that tells which file can use which, and rules for names that let you guess the name of a lemma from its statement. @fig:mlib-opening shows the top folders and their sizes.

::: figure fig:mlib-opening {fig=f4-mlib-opening width=1.0}
The top folders of Mathlib at the pin of this book, with areas in proportion to the number of files. Algebra and category theory are the largest. The folder of linear algebra, which holds most of A1, is coloured. The 15 smallest folders, from `FieldTheory` down, share one rectangle. A long name is cut in two lines.
:::

Section 5.1 says what Mathlib is, how large it is, how it grew, and how a change gets into it. Section 5.2 is a tour of the folders, with a map from the chapters of A1 to the folders that hold their content. Section 5.3 reads the imports of one file and the import graph of the library, with a Go program that computes the depth of each file. Section 5.4 explains namespaces and dot notation, which make the long names short. Section 5.5 gives the naming conventions, and Section 5.6 gives the rules of style that keep the library uniform.

## Goals

After this chapter you can:

- say what Mathlib is, give its size at the pin, and describe the path of a change from a branch to the master branch;
- name the main folders of Mathlib, and find the module that declares a given name;
- read the header of a Mathlib file, and explain what an import costs;
- use namespaces, `open`, sections and `variable`, and read dot notation such as `h.trans h'`;
- guess the name of a lemma from its statement, and write a statement from a name;
- read the output of the linters, and replace a deprecated name.

## Prerequisites

You need Chapters 1 to 4 of this book: a Lean file, the infoview, tactic proofs, and structures and classes. Section 5.3 uses directed graphs (@def:kcon-directed-graph) and the idea of a path in them. The examples come from F1 and from A1, mostly the rank-nullity theorem of linear maps (@thm:rank-nullity-maps).
