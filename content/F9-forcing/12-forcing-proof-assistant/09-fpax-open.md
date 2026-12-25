---
title: What is still to do
---

Which theorems of this volume has a machine checked? @fig:fpax-status answers for nine of them, as we found it on 25 December 2026.

::: figure fig:fpax-status {fig=f9-fpax-status width=0.95}
Nine theorems and three systems. A full dot is a proof with a publication. An open circle is a claim by the author of a public repository, which we did not check. A dash says that we found no proof.
:::

::: example ex:fpax-count (Counting the chapters)
Five of the nine rows have a full dot. They belong to four chapters. In Chapter 3 it is the way to the axiom of choice by $\mathbf{L}$, in Isabelle/ZF [@paulson2003], in the two parts of Section 12.7 that the program does not join. In Chapters 5 and 6 it is the forcing theorem or its Boolean form, a model without CH, and the independence of CH [@han2020; @gunther2024]. In Chapter 11 it is Borel determinacy, in Lean 4 [@manthe2026]. For the other four rows we found nothing published: GCH in $\mathbf{L}$, Easton's theorem, a model of Martin's axiom, and Scott's theorem on measurable cardinals. We searched the web and the list of the Archive of Formal Proofs. A search can miss something, so a dash does not say that no proof exists.
:::

## Claims for Lean 4

Lean 3 is no longer developed, and its successor Lean 4 has another syntax. So the proof of Han and van Doorn had to be moved. Several public repositories say that they have done it. We name one [@klatzco2026]. Its author claims that the port took about a week with the help of an AI program. A larger repository [@xiang2026] claims more: the class $\mathbf{L}$ inside a countable model with CH, the forcing theorem, the preservation of cardinals, and the forcings of Prikry and Lévy. It names GCH in $\mathbf{L}$ and iterations with finite support as work for the future. We have read the statements of these repositories on 25 December 2026, and we have not compiled them. Mathlib itself has no forcing, no class $\mathbf{L}$ and no Δ-system lemma on this date.

To check such a claim you do not read the proofs. You ask four questions. Does the file compile? Which axioms does the last theorem use? Do the definitions of ZFC and CH say what they should? Is there a hypothesis in the last line that is the theorem itself?

## What is it good for?

Nobody doubted Cohen's theorem before 2020. So what did we get?

- *Exact lists.* The 22 instances of Section 12.7 came from a program that did not accept "and so on".
- *Better statements.* A definition that is wrong for the empty set is found on the same day.
- *A second look at the methods.* Boolean values are used less in papers today than countable models. For a type checker they were the shorter road.
- *Trust in long proofs.* In this field arguments with iterated forcing can fill a hundred pages. A checked library would be of most use there, and there we found the least.

A type checker does not say which theorem is interesting, and it does not explain a proof. That is still the work of people who read and write.

If you want to work on this, take a small part first. The product of two posets (Section 7.5) and the preservation of the ccc by an iteration with finite support (Chapter 9) are good candidates. Both need little logic and much care with names.

## Where the values lead

A $\mathbb{B}$-name is a set that varies over $\mathbb{B}$. For $\mathbb{B} = \operatorname{RO}(X)$ it varies over the space $X$: on each open set we know some of its elements. A set that varies over the open sets of a space is a *sheaf*. Volume F10 takes the sheaves as its objects and does logic with them. There, Cohen's theorem appears a third time, and the values do not have to form a Boolean algebra.

::: check chk:fpax-open
1. A repository contains a theorem `cohen (h : ¬ Prf ZFC CH) : ¬ Prf ZFC CH`, and it compiles. What did it prove?
2. Which theorem of this volume, with a dash in all three columns, would you try first? Name two things that must be written before it.
:::
