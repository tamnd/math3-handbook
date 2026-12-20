---
title: "Degrees and the priority method of Friedberg and Muchnik"
---

Chapter 10 compared sets by reductions with an oracle. This chapter groups the sets that reduce to each other into degrees and studies their order. Post asked in 1944 whether every undecidable c.e. set is as hard as $K$. Friedberg and Muchnik answered no, by a new method of proof.

::: figure fig:tdeg-opening {fig=f5-tdeg-opening width=0.9}
The c.e. Turing degrees. $\mathbf{0}$, the degree of the decidable sets, is at the bottom, and $\mathbf{0}'$, the degree of $K$, is at the top. The degrees $\mathbf{a}$ and $\mathbf{b}$ of the sets $A$ and $B$ of Friedberg and Muchnik lie strictly between them, and neither is below the other.
:::

The first four sections use many-one reductions. Creative sets are the c.e. sets as hard as $K$, and Post's simple sets are not creative. The last three sections use Turing reductions and build sets by stages. The Go package is `examples/F5/priority`.

## Goals

After this chapter you can:

- define m-degrees and Turing degrees, with their order, join and jump;
- prove that $K$ and the theorems of a consistent theory that contains $\mathsf{Q}$ are creative;
- prove Myhill's theorems: creative sets are $1$-complete, and $1$-equivalent sets are computably isomorphic;
- build a simple set and show that it is not creative;
- build two incomparable degrees below $\mathbf{0}'$ by finite extensions;
- follow a priority construction with finite injury, and prove the theorem of Friedberg and Muchnik.

## Prerequisites

From F1: Cantor's theorem (@thm:cantor-power-set). From F2: back and forth (@thm:dfn-cantor). From Chapters 6 to 8: the s-m-n theorem (@thm:halt-smn), reductions (@def:rice-many-one), c.e. sets (@def:cenum-ce) and the recursion theorem with parameters (@prop:cenum-parameters). From Chapters 9 and 10: Rosser's comparison (@prop:ginc-rosser), oracles (@def:ahier-oracle), the use principle (@prop:ahier-use) and the jump (@thm:ahier-jump).
