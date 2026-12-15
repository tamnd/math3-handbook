---
title: Lean 4, the editor and the infoview
---

In F1 you wrote short proofs in Lean, most of them in a web page. This book asks for more: proofs of a hundred lines, files that import each other, and a library of a quarter of a million theorems. For that work you need Lean on your own computer, an editor that talks to it, and the skill to read what Lean says back. @fig:ide-opening shows the place where all of this book happens: the source of a proof on the left, and on the right the state of the proof at the cursor.

::: figure fig:ide-opening {fig=f4-ide-opening width=1.0}
The editor and the infoview. The left pane holds a Lean file with a proof that the sum of two even numbers is even. The cursor is at the end of line 7. The right pane, the infoview, shows what is left to prove at that point: the variables, the two hypotheses and the target after the turnstile.
:::

This chapter is about tools, not about new mathematics. It installs Lean 4 and Mathlib, and opens a first file. Then it reads the infoview line by line, and reads the four error messages that you will see most often. Last, it makes a project of your own and shows where to look when you are stuck. The proofs in the chapter are easy on purpose, so that you can give all your attention to what the tools show.

Read the chapter with Lean open beside it. Type each listing, move the cursor through it, and compare the infoview with the text. Each listing of the book was checked on one fixed version of Lean and Mathlib. @sec:ide-project says which version, and why the version matters.

## Goals

After this chapter you can:

- say what a proof assistant is, and what Lean, Lake, elan and Mathlib each do;
- install Lean 4 and Mathlib, and open a file in VS Code or in the web editor;
- write a Lean file with `import`, `#check`, `#eval`, `#print`, `example`, `theorem`, comments and docstrings, and type its symbols with abbreviations;
- read a goal in the infoview: the variables, the hypotheses, the turnstile and the target, before and after each tactic;
- read a type mismatch, an unknown identifier, a failed tactic and an unsolved goal, and fix each one;
- use `sorry` to leave a part of a proof for later, and find each `sorry` with `#print axioms`;
- make a Lake project that depends on a fixed version of Mathlib;
- find a lemma in the documentation, read its source, and ask a question with a minimal working example.

## Prerequisites

You need F1, Chapter 12, and @sec:paper-to-lean most of all: the tactics `intro`, `exact`, `rw`, `rcases`, `use`, `constructor` and `ring`, and the meaning of a [[tactic]] (@def:tactic). The examples use even numbers, sums and induction from F1, Chapters 3 and 7. This chapter does not use A1.

You need a computer on which you can install programs, and about 7 GB of free disk space for Mathlib. If you cannot install programs, the web editor of @sec:ide-install runs all the listings of this chapter except those of @sec:ide-project.
