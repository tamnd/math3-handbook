---
title: Notes
---

## History

In 1971 Bernstein, Gelfand and Gelfand studied the modules of a semisimple Lie algebra that a vector of highest weight generates [@bernstein1971]. In 1976 they defined the category of modules that is now called $\mathcal{O}$ [@bernstein1976]. In 1974 Kac linked the affine algebras with the Macdonald identities and Dedekind's $\eta$-function [@kac1974]; Chapters 7 and 8 return to this. In 1984 Kac and Peterson found a contravariant hermitian form on $\mathfrak{g}(A)$, for symmetrizable $A$, that is positive definite on all root spaces. From it they deduced such a form on each integrable $L(\Lambda)$ [@kacpeterson1984b]. @sec:ihwm-unitary takes the same two steps. In another paper of 1984 they related the characters of integrable highest weight modules of affine algebras to theta functions and modular forms [@kacpeterson1984].

## Where it goes

Chapter 7 proves the character formula of $L(\Lambda)$ for $\Lambda \in P_+$, and it explains the numbers $1, 1, 2, 3, 5, 7$ of @sec:ihwm-examples. Chapter 8 draws the identities of Macdonald and Jacobi from it. Chapter 9 builds the Virasoro algebra on the modules $L(\Lambda)$ of positive level. Chapter 10 turns their characters into functions. Chapter 11 builds $L(\Lambda_0)$ by vertex operators.

In Mathlib [@mathlib2026], `IsSl2Triple h e f` says that $h$, $e$, $f$ satisfy the relations of $\mathfrak{sl}_2$, and `IsSl2Triple.HasPrimitiveVectorWith` describes a vector killed by $e$ (@exr:ihwm-lean-primitive). Mathlib has no Verma modules and no category $\mathcal{O}$.

## Other books

[@kac1990, Chapter 3] is about integrable representations and the Weyl group. Its Chapter 9 is about highest weight modules, and its Chapters 10 and 11 are about the integrable ones: the character formula, the weights and the unitarity. [@carter2005, Chapters 19 and 20] is about representations of symmetrizable and of affine Kac-Moody algebras. For a semisimple algebra the same objects are in A9: the Verma modules of @def:hwm-verma and the characters of @def:wchf-formal-character.

## Talk about it

1. The proof of @thm:ihwm-integrable needs no invariant form, but @thm:ihwm-complete-reducibility and @thm:ihwm-unitary do. Which step of each proof uses the form?
2. The adjoint module of an affine algebra is integrable, but it is not a direct sum of modules $L(\mu)$: it has the centre as a submodule with no complement. Which hypothesis of @thm:ihwm-complete-reducibility fails?
3. Explain to a friend why $L(\Lambda_0)$ has infinite dimension, while each copy $\mathfrak{s}_i$ of $\mathfrak{sl}_2$ acts on it as on a sum of modules of finite dimension.
4. Small project: use the program `examples/A20/hwmodule` to extend the string $1, 2, 5, 10$ of $L(\Lambda_0)$ for $A_2^{(1)}$, and compare it with the numbers of pairs of partitions.
