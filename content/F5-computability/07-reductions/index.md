---
title: "Reductions and Rice's theorem"
---

Chapter 6 proved that one problem, the halting set $K$, is undecidable. This chapter carries that result to other problems by one method. To show that a problem $B$ is undecidable, compute from each question about $K$ a question about $B$ with the same answer. A decider for $B$ would then decide $K$. Such a map is a reduction, and @fig:rice-opening draws the reductions of the chapter. They reach questions about programs, a puzzle with dominoes, equations between words, and the logic of F2.

::: figure fig:rice-opening {fig=f5-rice-opening width=1.0}
The reductions of the chapter. Each arrow from a problem to another is a computable map that turns questions of the first into questions of the second with the same answer, so undecidability flows along the arrows. Everything starts from the halting set $K$ of Chapter 6. The dashed boxes are stated without proof.
:::

Section 1 defines many-one reductions. Section 2 applies them to questions about programs, and Section 3 proves Rice's theorem, which settles every question about the function a program computes at once. Sections 4 and 5 leave programs: the Post correspondence problem, words in semigroups and tilings of the plane all hide Turing machines. Section 6 proves Church's theorem, that validity in first-order logic is undecidable, and Section 7 looks at undecidable problems of ordinary mathematics. The Go package `examples/F5/reduce` builds and checks the reductions of Sections 4 and 5.

## Goals

After this chapter you can:

- define many-one and one-one reductions and use them to transfer decidability and undecidability;
- prove that totality and equivalence of programs are undecidable;
- state and prove Rice's theorem, and tell index sets from properties of programs;
- solve small instances of the Post correspondence problem, and build the instance of a Turing machine;
- prove that the word problem for semigroups is undecidable;
- write the run of a Turing machine as a first-order sentence and prove Church's theorem.

## Prerequisites

From Chapter 6 you need the halting set $K$ (@def:halt-halting-set, @thm:halt-halting), the s-m-n theorem (@thm:halt-smn) and the universal function $\Phi$ (@thm:halt-universal). From Chapter 2 you need Turing machines, their configurations $u\,q\,v$ (@def:turm-configuration) and one-way machines (@thm:turm-one-way). From F2 you need first-order sentences and validity, and the statement of Church's theorem (@thm:henk-church).
