---
title: Notes
---

## History

Frobenius computed the characters of the symmetric groups in 1900, with one character for each partition [@frobenius1900]. He gave their values as coefficients of the product of power sums with the difference product of the variables. @exr:symr-frobenius-formula writes this as a signed sum of the characters $\xi^\alpha$. Young started his series of papers on substitutional analysis in 1900 [@young1901]. There he put the numbers $1, \dots, n$ into the diagram of a partition and formed sums over the permutations of the rows and signed sums over the permutations of the columns. This is the idea of @exr:symr-column-sums. James developed the representations of $S_n$ from tabloids and the permutation modules $M^\lambda$ in his lecture notes of 1978, over any field [@james1978]. This chapter follows the same objects over $\mathbb{C}$, with the Mackey formula in place of his submodule theorem.

## Where it goes

Chapter 9 builds inside $M^\lambda$ a module with the character $\chi^\lambda$, finds a basis indexed by the paths to $\lambda$ in Young's lattice, and proves $\chi^\lambda(1) = f^\lambda$. It also counts the multiplicities $m_{\lambda\mu}$ of @prop:symr-triangular and gives a formula for $f^\lambda$ and a rule for the values of $\chi^\lambda$. Chapter 10 counts the permutations with square $1$ by the characters $\chi^\lambda$.

In Mathlib [@mathlib2026], the cycle type of a permutation is `Equiv.Perm.cycleType`, and `Equiv.Perm.partition` makes it a `Nat.Partition`. The theorem `Equiv.Perm.isConj_iff_cycleType_eq` is A3, @thm:alt-conjugacy, which @exr:symr-lean-inverse uses. Young diagrams are `YoungDiagram`, and the conjugate is `YoungDiagram.transpose`. The modules $M^\lambda$, the dominance order on partitions and the characters $\chi^\lambda$ are not yet in Mathlib.

## Other books

[@sagan2001, Chapter 2] builds Young subgroups, tabloids and the modules $M^\lambda$, and proves the lemma on rows and columns for the dominance order. It then goes on to the Specht modules, Young's natural representation, the branching rule and Young's rule. [@james1978] works over any field and studies the modular case. [@fultonharris1991, Lecture 4] constructs the representations of $S_n$ from Young symmetrizers and proves the formula of Frobenius.
